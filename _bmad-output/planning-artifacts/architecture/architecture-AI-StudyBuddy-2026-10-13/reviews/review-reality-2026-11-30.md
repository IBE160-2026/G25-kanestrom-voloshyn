# Reality-check review: spine amendments of 2026-11-30

- **Target:** `ARCHITECTURE-SPINE.md`, only the passages marked "amended 2026-11-30": AD-16 Files (line 402), AD-19 Verification (457), Google (463), Password reset (468), and the AD-28 Styling bullet (630).
- **Lens:** Was each committed decision checked against reality (the code on `fix/open-items`, the tests, and the current Supabase Auth source and docs), or only asserted?
- **Date:** 2026-11-30

## Verdict

**Accept with small wording fixes.** All five amendments describe code that exists, is wired in, and has integration tests against local Supabase. The two GoTrue claims hold when checked against the current `supabase/auth` source:

- A session opened with `verifyOtp({token_hash, type:'recovery'})` carries the JWT `amr` method `otp`.
- GoTrue has no admin route that deletes an identity.

The findings are about wording, missing preconditions, and comments that the amendment made out of date. None of them overturns a decision.

## Findings

### F1 (medium): AD-19 Google, line 463. The first sentence overstates what gets removed

The spine says: "a link made without verification is removed with the student's own token … (`email_not_verified`)". The next sentence says the opposite for one case: "one with the same email still means takeover".

The code (`backend/app/auth.py` `_authenticate`, `_mismatching`, `_remove_manual_links`) removes a Google identity only when its email differs from the Account's or is missing. A same-email link made on an unverified Account is **not** removed. It triggers the takeover, which sets a random password and ends every session.

Read literally, the first sentence promises that the student keeps their password, and the code does not do that for a same-email link.

- **Fix:** Rephrase the bullet as: "A Google identity linked by hand to an unverified Account whose email differs (or is missing) is removed with the student's own token … `409 email_not_verified`; a same-email one means takeover."
- Also state that the check runs in `user_auth` on every request, not only after `POST /api/me/google-link`. "Re-checks after linking" suggests a check tied to the link endpoint.

### F2 (medium): AD-19 Google, line 463. An unstated precondition: manual linking must be enabled on the Cloud project

`DELETE /user/identities/{id}`, which `supabase_auth.unlink_identity` calls, sits behind `requireAuthentication` **and** `requireManualLinkingEnabled` in GoTrue's router (`internal/api/api.go`). GoTrue also refuses to unlink a user's last identity. For an Account with email and Google there are two identities, so that limit is satisfied.

Locally, `supabase/config.toml:186` sets `enable_manual_linking = true`. `config.toml` does not reach Supabase Cloud on `db push`, so the Cloud project needs the same setting turned on in the dashboard. `linkIdentity` needs it too.

If the setting is off, the guard gets a 4xx, raises `503 auth_unavailable` on every request, and never removes anything. The Account is locked out until the link is removed by hand. The spine says nothing about this.

- **Fix:** Add a short clause: "requires manual linking enabled on the Supabase project (`enable_manual_linking`)". Alternatively, put it on the deploy checklist next to the AD-16 Cloud notes.

### F3 (low): AD-19 Password reset, line 468. The `otp` claim is confirmed, but only for the flow the SPA uses

Confirmed:

- In `supabase/auth` `internal/api/verify.go`, `POST /verify` always issues the session with `models.OTP`. This is the call `verifyOtp({ token_hash, type: 'recovery' })` makes (`frontend/src/auth/index.js:226`).
- `backend/tests/test_password_reset.py` (around lines 343–375) exercises this end to end against local GoTrue, and covers both the `otp` and the password-session cases.

The decision is valid **only** for that flow:

- In the GET `/verify` PKCE branch, the method comes from `ParseAuthenticationMethod(params.Type)`, which gives `recovery`, not `otp`.
- The Supabase JWT-fields docs list `recovery`, `magiclink`, `otp`, and others as separate `amr` methods.

If the reset link ever changes to GoTrue's `action_link`, or to a PKCE redirect, the check silently stops verifying the email. Nothing fails, so nobody would notice. Separately, `otp` is also the method for magic-link and email-OTP sign-ins. The app uses neither today, but the claim "the session came from the emailed link" really means "the session came from some emailed OTP".

- **Fix:** Name the flow in the spine: "(JWT `amr` method `otp`, which GoTrue sets for `POST /verify` with the recovery `token_hash`; a PKCE or `action_link` flow would give `recovery`)". Optionally, accept both `otp` and `recovery` in `after_password_reset`.

### F4 (low): AD-19 Verification, line 457. The amendment left a code comment out of date, and the count is broader than "resends"

- `backend/app/services/verification.py:26` still says "Story 7.3's resend is not limited." The amendment and `RESEND_GAP` / `RESEND_PER_DAY` on lines 70–71 contradict it. Update the comment.
- `verifications.issued_within` counts **every** `email_verifications` row of the Account in the window. That includes the first sign-up email and the automatic sign-in reminders. So "five a day" caps all verification links, not only Settings resends. After a sign-up on the same day, a student gets at most four resends.
  - The test `test_resend_allows_one_link_a_minute_and_five_a_day` signs up directly through GoTrue, skipping `after-sign-in`, so it never sends the first email and doesn't show this.
  - The spine wording ("Resend … at most one a minute and five a day") reads as resend-only. Either reword it to "at most five verification links a day, the sign-up email included", or accept the gap knowingly.
- Confirmed:
  - The limit check runs under `profiles.lock_email_verified_at` (`SELECT … FOR UPDATE`), as the spine claims.
  - A failed send deletes its row (`delete_unsent`), so it doesn't count.
  - The error is `429 too_many_attempts`.

### F5 (low): AD-28 Styling, line 630. Accurate, with one unstated detail and a stale source comment

- Confirmed:
  - `frontend/src/theme/index.js` sets `data-theme` / `data-accent` on `<html>`.
  - The themes are `default | light | dark` and the accents are `default | blue | violet | cyan`.
  - `tokens.css` has the matching override blocks.
  - `PATCH /api/me/prefs` validates `theme` and `accent` with `Literal` types (`backend/app/api/me.py:70-71`).
  - DESIGN.md §Themes, line 592, now documents the palettes (approved 2026-11-30).
- Not stated: the choice is also cached in `localStorage` (`studybuddy.theme`) so the first paint of a signed-in page uses it, and signed-out pages always use Default. This is fine as a per-viewer convenience. "The choice lives in `profiles.ui_prefs`" stays true, because the cache is not the source of truth.
- Out of date: the header comment of `frontend/src/styles/tokens.css` (lines 3–6) still says the Light, Dark, and accent palettes "are not in DESIGN.md yet … pending a DESIGN.md amendment". DESIGN.md now has them. Also, AD-28 Tokens says tokens are copied from "DESIGN.md's frontmatter tokens", but the theme values live in DESIGN.md prose (§Themes), not in the frontmatter. Either update the AD-28 Tokens bullet to "frontmatter tokens plus the §Themes overrides", or move the values into the frontmatter.

### F6 (info): AD-16 Files, line 402. Confirmed as written

- `projects.purge_expired_forever` runs `purge_expired` and then `sweep_orphaned_storage` each round. `PURGE_INTERVAL_SECONDS = 3600`. It is started in `main.py:156`, which is in-process (AD-20). Each step has its own try/except, so a failed purge still runs the sweep.
- The sweep deletes a `{account_id}/{project_id}/` folder only when no `projects` row exists, in any state (`existing_ids`). Soft-deleted Projects keep their files, which matches the 30-day restore.
- `list_folders` pages through results, so it isn't capped at the default list limit.
- Test: `backend/tests/test_purge.py::test_the_sweep_deletes_files_left_by_a_failed_storage_delete_and_keeps_the_rest`.
- Race check: the docstring says "a Project's row exists before anything is stored under it". This holds for real Projects, because creation is its own request. An upload naming a non-existent or foreign `project_id` does `storage.put` before `require_active`. The sweep could then delete that file mid-request, but the request is about to fail and roll back anyway, so no harm results.
- Cost note: each run lists every account folder in the bucket. That is fine at V1 scale, but it is not stated anywhere.

### F7 (info): the memlog entry differs from the code

The `.memlog.md` entry for the AD-19 link guard says the link is removed "(PUT/DELETE on the user's identity)". The code uses only `DELETE /auth/v1/user/identities/{id}`. The memlog is append-only, so record this in the next entry rather than editing the old one.

## External claims checked

| Claim | Status | Source |
|---|---|---|
| Recovery-link session has `amr` method `otp` | **Confirmed** for `POST /verify` (the `verifyOtp` with `token_hash` flow the SPA uses); the PKCE GET flow gives `recovery` | `github.com/supabase/auth` `internal/api/verify.go` (master); supabase.com/docs/guides/auth/jwt-fields |
| GoTrue has no admin call to unlink an identity | **Confirmed.** The `/admin` routes cover users, factors, passkeys, SSO, OAuth clients, and custom providers, but no identities. The only route is user-scoped `DELETE /user/identities/{identity_id}`, behind `requireManualLinkingEnabled`. (A direct `DELETE FROM auth.identities` over the backend's Postgres connection would be possible but is unsupported. The spine's choice is sound.) | `supabase/auth` `internal/api/api.go` (master); supabase.com/docs/reference/javascript/auth-unlinkidentity |

## Suggested edits (not applied)

1. Line 463: reword per F1, and add the manual-linking precondition per F2.
2. Line 468: name the `POST /verify` / `token_hash` flow per F3.
3. Line 457: say whether the sign-up email counts toward the five a day (F4).
4. Code comments: `verification.py:26` and the `tokens.css` header (F4, F5).
