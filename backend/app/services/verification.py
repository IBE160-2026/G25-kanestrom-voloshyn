"""Email verification (FR-1, AD-19): single-use links valid 24 h, and the first verification email.

Takes `conn` and never commits (AD-18). Tokens are stored only as SHA-256 hashes and are never
logged; neither are email addresses.
"""

import hashlib
import logging
import secrets
from datetime import timedelta
from uuid import UUID

from psycopg import AsyncConnection
from psycopg_pool import AsyncConnectionPool

from app import mailer
from app.config import Settings
from app.db import profiles, verifications
from app.errors import AppError

logger = logging.getLogger(__name__)

TOKEN_BYTES = 32
VALID_FOR = timedelta(hours=24)
# Automatic emails on sign-in (FR-1, resendable until verified) without nagging: at least a week
# apart, at most three in all (decided by Cristoffer, 2026-11-16). Every link counts, resends too, so
# three resends also end the automatic ones; Resend has its own limit (RESEND_GAP, RESEND_PER_DAY).
REMINDER_GAP = timedelta(days=7)
MAX_AUTOMATIC_EMAILS = 3
# Longer input can't be a token; it is refused without hashing.
_MAX_TOKEN_LENGTH = 256


def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


async def issue(conn: AsyncConnection, account_id: UUID) -> str:
    """Issue a new link token for the Account and invalidate every older unused one.

    Returns the token; only its hash is stored. Story 7.3's resend reuses this.
    """
    await verifications.invalidate_unused(conn, account_id)
    token = secrets.token_urlsafe(TOKEN_BYTES)
    await verifications.insert(conn, account_id, hash_token(token), VALID_FOR)
    return token


async def issue_first(conn: AsyncConnection, account_id: UUID, has_email_identity: bool) -> str | None:
    """Issue the token for an automatic verification email on sign-in, or None when none is due.

    Due only when the Account has an email identity, its email isn't verified, fewer than
    MAX_AUTOMATIC_EMAILS links have been sent, and none within REMINDER_GAP. So the first sign-in
    sends the first email, and a later sign-in sends a reminder at most once a week, three emails
    in all. A link whose email failed to send is deleted, so the next sign-in tries again. The
    profile row is locked, so concurrent calls issue at most one token.
    """
    if not has_email_identity:
        return None
    found, verified_at = await profiles.lock_email_verified_at(conn, account_id)
    if not found or verified_at is not None:
        return None
    sent, recent = await verifications.sent_history(conn, account_id, REMINDER_GAP)
    if sent >= MAX_AUTOMATIC_EMAILS or recent:
        return None
    return await issue(conn, account_id)


# Settings › Resend verification email: at most one link a minute and five a day, so the button
# can't fill someone else's inbox from an unverified Account (decided by Cristoffer, 2026-11-30).
RESEND_GAP = timedelta(minutes=1)
RESEND_PER_DAY = 5


class ResendTooSoon(AppError):
    def __init__(self) -> None:
        super().__init__(429, "too_many_attempts", "Too many verification emails; wait and try again")


class AlreadyVerified(AppError):
    def __init__(self) -> None:
        super().__init__(409, "already_verified", "The email is already verified")


class NoPassword(AppError):
    def __init__(self) -> None:
        super().__init__(409, "no_password", "The Account has no email identity")


async def resend(conn: AsyncConnection, account_id: UUID, has_email_identity: bool) -> tuple[str, list[UUID]]:
    """Issue a new link for Settings › Resend verification email (FR-1, FR-27): a fresh 24 h token that
    invalidates every older one. `no_password` without an email identity; `already_verified` once the
    email is verified (a Google takeover counts); `429 too_many_attempts` within a minute of the last
    link or after five in a day. The profile row is locked, so concurrent resends leave one valid link
    and can't both pass the limit.

    Returns the token and the ids of the links it replaced: pass them to `send_verification_email`
    as `restore`, so a failed send makes the older link live again instead of leaving none.
    """
    if not has_email_identity:
        raise NoPassword()
    found, verified_at = await profiles.lock_email_verified_at(conn, account_id)
    if not found or verified_at is not None:
        raise AlreadyVerified()
    in_gap, in_day = await verifications.issued_within(conn, account_id, RESEND_GAP, timedelta(days=1))
    if in_gap or in_day >= RESEND_PER_DAY:
        raise ResendTooSoon()
    replaced = await verifications.invalidate_unused(conn, account_id)
    token = secrets.token_urlsafe(TOKEN_BYTES)
    await verifications.insert(conn, account_id, hash_token(token), VALID_FOR)
    return token, replaced


async def verify(conn: AsyncConnection, token: str | None) -> bool:
    """Use a link token: mark it used and set `email_verified_at` in the caller's transaction.

    True also for an already used token whose Account is verified (second click, mail scanner).
    False for a missing, malformed, unknown, replaced, or expired token, or a used one of an
    unverified Account.
    """
    if not token or len(token) > _MAX_TOKEN_LENGTH:
        return False
    token_hash = hash_token(token)
    account_id = await verifications.consume(conn, token_hash)
    if account_id is None:
        return await verifications.used_and_verified(conn, token_hash)
    await profiles.mark_email_verified(conn, account_id)
    return True


def verify_link(settings: Settings, token: str) -> str:
    # token_urlsafe output needs no further encoding.
    return f"{settings.app_public_url.rstrip('/')}/api/auth/verify?token={token}"


async def send_verification_email(
    settings: Settings,
    pool: AsyncConnectionPool,
    to: str,
    first_name: str | None,
    language: str | None,
    token: str,
    restore: list[UUID] | None = None,
) -> None:
    """Email the verification link. Runs after the commit (AD-18); a failure is logged, never raised.

    After a failed send the link is deleted in its own short transaction, so it doesn't count as
    sent and the next `after-sign-in` issues and sends a fresh one. For a resend, `restore` names the
    links it replaced; they become live again, so the student keeps a working link.
    """
    subject, body = mailer.verification_email(language, first_name, verify_link(settings, token))
    try:
        await mailer.send(settings, to, subject, body)
        return
    except Exception as exc:  # noqa: BLE001 -- a send failure must never change the response
        # Only the exception type: SMTP errors can echo the recipient address.
        logger.warning("Verification email could not be sent: %s", type(exc).__name__)
    try:
        async with pool.connection() as conn:
            async with conn.transaction():
                await verifications.delete_unsent(conn, hash_token(token))
                if restore:
                    await verifications.restore_replaced(conn, restore)
    except Exception as exc:  # noqa: BLE001
        # The link then counts as sent; the next reminder comes after REMINDER_GAP.
        logger.warning("Unsent verification link could not be removed: %s", type(exc).__name__)
