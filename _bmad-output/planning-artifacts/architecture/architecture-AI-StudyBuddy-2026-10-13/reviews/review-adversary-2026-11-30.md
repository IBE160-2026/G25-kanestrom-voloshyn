---
type: review
lens: adversary (incompatible-units construction)
target: ARCHITECTURE-SPINE.md, passages marked "amended 2026-11-30" (AD-16 Files; AD-19 Profiles, Verification, Google, Password reset; AD-28 Styling)
date: 2026-11-30
reviewer: Claude (adversarial review subagent)
---

# Adversarial review: spine amendments of 2026-11-30

## Verdict

**Approve with tightening.** Each amendment fixes a real gap, and the code on `fix/open-items` mostly does the right thing. But in five places the right behaviour is written only in code docstrings or in `.memlog.md`, not in the spine. Two units can each follow every AD word for word and still clash. Two of these holes are security-relevant (F1, F2). Close them with the wording below before the next story touches identity or Storage. None of the fixes changes behaviour that has already been built. They write down what the code already does, so they need Cristoffer's or Ihor's approval as spine amendments, not code changes.

Severity: **High** means a unit that follows the spine reopens a security or data-loss hole. **Medium** means units clash on shape or ownership. **Low** means wording.

---

## F1 (High): the Google manual-link guard has no fixed place relative to the takeover

**Where:** AD-19 › Google, the amended bullet: "A hand-made link with a different email is removed before the takeover check; one with the same email still means takeover."

**Two compliant units that clash:**

- **Unit A (`user_auth`, AD-2 step 4).** On *any* request where the Account has a Google identity and `email_verified_at IS NULL` and `google_takeover_at IS NULL`, it runs the takeover. AD-19 says "enforced by `user_auth`" and "on any request".
- **Unit B (Settings › Link Google).** It implements the "backend re-checks after linking" in the endpoint the SPA calls after `linkIdentity` returns, for example `POST /api/auth/after-sign-in` or a `/api/me/identities/check`. There it compares emails and unlinks a mismatched identity. That obeys "removed before the takeover check" in the sense of "before we decide to take over".

**The clash:** `user_auth` runs before every route handler. While the Project is open, the SPA polls `/api/projects/{id}/jobs` every 2 s (AD-20). So the first request after `linkIdentity` is usually a poll, and it reaches step 4 first. The takeover then fires on a Google identity whose email *differs* from the Account's. It sets a random password, ends every session and **sets `email_verified_at`**. Someone who pre-registered a victim's address with a password and then hand-linked their own Google account now holds a "verified" Account under the victim's email, signed in through Google. The guard exists to stop exactly that.

The code avoids this because `_remove_manual_links` runs inside `user_auth`, behind `_needs_takeover`. But the spine does not say so, and a second implementer would not know.

**Secondary clash:** concurrent requests (poll + page load) both reach the guard and both call unlink with the student's token. The second call fails with a 404. If that failure surfaces as `auth_unavailable` or a 500 rather than `email_not_verified`, the SPA signs out or shows the generic error.

**Also:** AD-18 forbids only "Supabase **admin** call(s)" inside an open write transaction. The new unlink uses the student's own token, so it is not an admin call, and a unit could legally run it inside the request transaction.

**Proposed wording** (replace the amended sentence in AD-19 › Google):

> - **Manual-link guard, inside `user_auth`.** When `user_auth` step 4 finds the takeover condition true, it first compares each Google identity's email with the Account's email (case-insensitive). Every Google identity whose email differs is unlinked with the caller's own token through `supabase_auth.py`. The request then answers `409 email_not_verified`, with no takeover and no profile write. An unlink that answers 404 (already gone) counts as success. Only when every Google identity has the Account's email does the takeover run. No other module decides on manual links. The SPA's after-link call is only a fast path into the same `user_auth` step (amended 2026-11-30, approved by Cristoffer).

And in AD-18 › No external side effect:

> No `supabase_auth.py` call (admin or user-token) and no SMTP send …

---

## F2 (High): the Storage sweep breaks AD-2's closed list and rests on an unstated invariant

**Where:** AD-16 › Files, the amended sentence: "the hourly purge task (AD-20) also runs `projects.sweep_orphaned_storage`, which deletes every `{account_id}/{project_id}/` folder whose Project row is gone".

**Hole 2a: AD-2 scoping forbids the sweep.** AD-2 says: "There is no unscoped lookup by id." Its "System-context exceptions" is described as **a closed list** of four entries: purge, startup sweep and job runner, phone-batch cleanup, and token-hash lookups. The Storage sweep looks up `projects` by id across every Account, and it is not on that list. Take a reviewer unit that enforces AD-2, for example a test asserting that every repository function takes `account_id`. It must reject `repo.existing_ids(conn, project_ids)`. A sweep unit that follows AD-16 must have it.

**Hole 2b: "row is gone" assumes an ordering the spine never states.** The sweep is safe only if **a Project's row is committed before any object is stored under its prefix**. Today that holds: the Project is created in its own request, and the upload stores under an existing Project. That invariant is written in a code docstring, not in the spine. Now take a compliant future unit, such as "create the Project from the first upload" (FR-4's natural reading), the phone link on a just-created Project, or a seed or import path. It inserts the Project and stores the original in one request transaction (AD-18: "commits … at the end"). The sweep's own connection does not see the uncommitted row. Between the `list_folders` call and the `existing_ids` call it decides the folder is orphaned and deletes the original. After commit, the Material row points at nothing, and the processing job fails as `processing_failed` with no visible cause.

**Hole 2c: wrong cross-reference and a contradiction with AD-19.** The hourly purge task is defined in **AD-22**, not AD-20. Also, AD-19 › Account deletion step 2 deletes `{account_id}/` *before* the admin delete-user call. That breaks AD-16's own "deleted only after the matching DB change commits". An upload that is storing during deletion leaves files that only the sweep catches. The code works around this by calling `delete_prefix` a second time after `delete_user`. The spine should say that this ordering is deliberate and that the sweep is the backstop.

**Hole 2d: Storage deletion has many owners and no closed list.** Storage is now deleted from `materials` (removal, terminal outcome, rollback), `phone` (stale batch cleanup), `projects` (purge, sweep) and `identity`/`account` (Account deletion). AD-8 gives a closed list for DB row deletion but none for Storage. A sixth unit, for example a "clear rejected originals" job, could add another deleter with its own rules.

**Proposed wording** (replace the amended AD-16 sentence):

> Storage objects are deleted only after the matching DB change commits, and only by: Material removal and terminal outcome (AD-5, AD-23), upload rollback (AD-5), stale phone-batch cleanup (AD-24), Project purge (AD-22), Account deletion (AD-19), and the orphan sweep below. **A Project's row is committed before any object is stored under `{account_id}/{project_id}/`**, so no request may create a Project and store under it in one transaction. Because a failed Storage delete is logged and swallowed, the hourly purge task (AD-22) also runs `projects.sweep_orphaned_storage`. It lists the bucket's `{account_id}/{project_id}/` folders, then deletes each folder whose Project id has no committed `projects` row (amended 2026-11-30).

Add to AD-2 › System-context exceptions:

> - the orphaned-Storage sweep (AD-16), which reads only `projects.id`

And in AD-19 › Account deletion, after the list:

> The Storage prefix is deleted again after the delete-user call. The early delete only shrinks the work, and the AD-16 sweep is the backstop for files stored by a request that was still running.

---

## F3 (High/Medium): the resend limit contradicts AD-12 and shares an unstated row budget with automatic emails

**Where:** AD-19 › Verification: "at most one a minute and five a day per Account (`429 too_many_attempts`, counted under the profile lock; amended 2026-11-30)".

**Hole 3a: AD-12 says "No other daily limit exists".** AGENTS.md also says "only `services/usage` touches quota counters". Consider two units:

- **Unit A** reads "five a day" as a daily quota. To keep AD-12 true it adds `usage_counters.kind = 'verification_email'`, with `usage_day` in `QUOTA_TIMEZONE` and `reserve`/`release` through `services/usage`.
- **Unit B** (the built one) counts `email_verifications` rows over a rolling 24 h.

Both are defensible. They disagree on the reset moment (Oslo midnight vs rolling), on the owner (`usage` vs `verification`), and on whether a failed send gives the unit back (`release` vs a deleted row). The spine names neither. The counting source is only in `.memlog.md`.

**Hole 3b: shared budget with automatic emails.** The spine says only that sign-up "sends the first verification email". The built `issue_first` also sends weekly reminders, up to three automatic emails, and counts the **same** `email_verifications` rows. Consider:

- **Unit A** (automatic): "stop after 3 rows".
- **Unit B** (resend): "1/min, 5/day over rows".

As a result:

1. A student who signs up and taps Resend within 60 s gets `429`, because the sign-up email counts as "the last link". The UX copy must expect that, and EXPERIENCE.md does not say so.
2. Three resends end automatic reminders for good.
3. Unit A could just as well have counted only its own rows. Then the "five a day" ceiling would not hold, because sign-in reminders would add on top of it.

The spine has to pick one.

**Hole 3c: `email_verifications` mutations are not on AD-8's closed lists.** The built code invalidates older tokens (mutable column), **deletes** a row whose send failed, and **restores** replaced links after a failed resend. AD-8's "only mutable columns" table and "Row deletion happens only through" list do not include `email_verifications`. Once the rate limit is counted from these rows, every delete or restore changes the limit. One unit that deletes failed-send rows (so failures don't count) and another that marks them `failed_at` (so they do count) produce different limits.

**Hole 3d:** `too_many_attempts`, plus `already_verified`, `no_password` and `google_takeover` from the same flows, are missing from the Consistency Conventions error-code list, which the SPA's i18n catalogue is built from (AD-26).

**Proposed wording** (AD-19 › Verification, replace the amended sentence):

> - Resend issues a new token and invalidates older ones. **Every verification email, automatic or resent, is one `email_verifications` row.** The rows are counted under the profile row lock (`FOR UPDATE`), over a rolling window and not a quota day:
>   - **Automatic emails:** the first on sign-up, then at most one reminder a week on sign-in. None is sent once the Account has 3 rows.
>   - **Resend:** refused with `429 too_many_attempts` when any row is younger than 1 minute, or when 5 rows are younger than 24 h.
>
>   A row whose send failed is deleted, so it never counts, and links it replaced are restored. This limit is not a `usage_counters` quota (AD-12) (amended 2026-11-30).

AD-12, last bullet:

> No other daily limit exists, apart from AD-19's verification-email limit, which is counted from `email_verifications` rows and never touches `usage_counters`. Topic detection and naming are unmetered.

AD-8: add `email_verifications | used_at, invalidated_at` (or the built column names) to the mutable-columns table. Add "a verification row whose email failed to send (AD-19)" to the row-deletion list.

Conventions › API shape: add `too_many_attempts`, `already_verified`, `no_password` and `google_takeover` to the code list.

---

## F4 (Medium): `email_verified_at` has four writers and no single owner or write rule

**Where:** AD-19 › Password reset (amended): "When the caller's session came from the emailed link (JWT `amr` method `otp`), it also sets `email_verified_at`". Combined with Verification, Google takeover, and "A Google-created Account is marked verified on its first sign-in".

**The writers the spine now allows:**

| Proof | Spine location | Built in |
| --- | --- | --- |
| verify link | AD-19 › Verification | `services/verification.verify` |
| Google takeover | AD-19 › Google | `app/auth.py` (`user_auth`) |
| Google-created first sign-in | AD-19 › Google | `app/auth.py` / `profiles.finish_google_takeover` |
| reset-link session (`amr` otp) | AD-19 › Password reset | `api/auth.py` calls `profiles.mark_email_verified` **directly from the API layer** |

**Clashes between compliant units:**

- **Overwrite semantics.** One writer does `SET email_verified_at = now()`, and another does `coalesce(email_verified_at, now())`. A later password reset then moves the verification time forward. Anything that reads the timestamp, such as Settings or an audit, sees different values depending on which path ran last. AD-8 allows it ("`profiles` | all columns").
- **Layering.** The design-paradigm table says the API layer holds "No business rules". The reset route deciding "otp session ⇒ verified" is a business rule in `api/`. A unit that follows the table would move it into a service, and another would copy the route's pattern.
- **What "`amr` method `otp`" means.** One unit tests `amr[0].method == "otp"` (the method of the *latest* authentication). Another tests "any `amr` entry is `otp`". With a session that has been refreshed or stepped up, the two answer differently. The spine also does not say who parses `amr`. AD-2 says "No other code parses tokens" except the two auth dependencies, so a route that decodes the JWT itself breaks AD-2.

**Proposed wording** (AD-19, new bullet after Verification):

> - **One writer of `email_verified_at`.** Only `identity.mark_email_verified(conn, account_id)` sets it, with `coalesce(email_verified_at, now())`, so the first proof's time is kept. The proofs form a closed list: a used verification token; a Google takeover; the first sign-in of a Google-created Account; and `POST /api/auth/after-password-reset` called from a session whose `amr` contains `otp`. `user_auth` exposes the session's `amr` methods on the current user, and no route decodes the JWT. A password session never verifies (amended 2026-11-30).

---

## F5 (Medium): `ui_prefs` has no closed key list, merge rule, or pre-sign-in behaviour

**Where:** AD-19 › Profiles: "`ui_prefs jsonb` (panel and sidebar collapse state, and the `theme` and `accent` choice)". AD-28 › Styling: "the choice lives in `profiles.ui_prefs` (`theme`, `accent`)".

**Clashes between compliant units:**

- **Replace vs merge.** Unit A (Sidebar) sends `PATCH /api/me/prefs {"sidebar_collapsed": true}`. Unit B (Appearance) sends `{"theme": "light"}`. If the endpoint *replaces* `ui_prefs`, each save wipes the other's choice. The built `merge_ui_prefs` merges top-level keys and goes one level deeper for `files_collapsed`, but the spine states neither.
- **Key names and values.** The spine names `theme` and `accent` but not their values. `default | light | dark` and `default | blue | violet | cyan` live in DESIGN.md prose and `.memlog.md`. The collapse keys (`sidebar_collapsed`, `files_collapsed{project_id: bool}`) are named nowhere. A unit that writes `accent: "indigo"` or `theme: "system"` is spine-compliant. The built SPA reads it as `default`, and the built API refuses it with 422. So the two compliant ends disagree.
- **Stale per-Project keys.** `files_collapsed` is keyed by Project id. A purge (AD-22) or the new orphan sweep (AD-16) leaves those keys in `ui_prefs` forever, with a soft cap of 20 per PATCH but no cap on the stored object. This is harmless now, but nothing owns the cleanup.
- **Before sign-in and on sign-out.** AD-26 gives language a pre-sign-in rule. Theme has none. The built `src/theme/` caches the choice in `localStorage` so a reload paints it before `/api/me` returns, and signed-out pages use Default. Now take a compliant unit, such as the login page or the public phone page `/u/:token`. It may read that cache, so the previous user's theme shows on a shared computer. Or it may ignore the cache, and the screen flashes on reload. The spine allows both.
- **Token source.** AD-28 › Tokens says `tokens.css` holds properties "copied from DESIGN.md's **frontmatter** tokens". The theme and accent values are in DESIGN.md *prose* (Themes bullet, approved 2026-11-30), and `tokens.css` itself says "pending a DESIGN.md amendment". A token-sync unit that regenerates `tokens.css` from the frontmatter alone drops every theme block.

**Proposed wording** (AD-19 › Profiles, replace the `ui_prefs` bullet):

> - `ui_prefs jsonb`, a closed set of keys, each optional: `sidebar_collapsed: bool`; `files_collapsed: {project_id: bool}`; `theme: "default" | "light" | "dark"`; `accent: "default" | "blue" | "violet" | "cyan"`. `PATCH /api/me/prefs` **merges** the keys it is sent (`files_collapsed` one level deeper) and refuses unknown keys or values with 422. A missing key means its default. Readers treat an unknown stored value as the default (amended 2026-11-30).

AD-28 › Styling, replace the amended sentence:

> - **Styling.** One CSS Module per component. No Tailwind and no component library.
> - **Themes.** Three themes (Default, the dark palette of DESIGN.md; Light; Dark, near-black) and four accents (Default, Blue, Violet, Cyan), with values from DESIGN.md › Themes. Only `src/theme/` sets `data-theme` and `data-accent` on `<html>`, and `tokens.css` overrides colour tokens per value. A signed-in page uses `profiles.ui_prefs`, and `src/theme/` may cache it in `localStorage` for first paint. Signed-out pages, including `/u/:token`, always use Default + Default, and sign-out clears the cache (amended 2026-11-30, built 2026-11-20).

AD-28 › Tokens: "…copied from DESIGN.md's frontmatter tokens and its Themes section."

---

## F6 (Low): wording

- AD-28 Styling: "The Default (dark) theme by default; Light and Dark themes…" can be read as Default being the same as Dark. The F5 wording fixes this.
- AD-16 amendment: "(AD-20)" should be "(AD-22)" (part of F2).
- The frontmatter `updated: 2026-11-30` lost its quotes. Every other date in the frontmatter is quoted (`created: '2026-10-13'`). Keep it consistent, because YAML parsers read the unquoted form as a date object.
- Outside the amendments but exposed by them: the Design Paradigm service list names `identity`, but the built code also has `services/verification.py`, `password_reset.py`, `account.py` and `questions.py`. F3 and F4 name `identity` as the owner. Either fold those modules under `identity` in the spine or list them and their allowed calls.

---

## Checked and found compatible

- **Sweep vs. Project purge:** both delete the same prefix after the row is gone. Deleting twice is idempotent, so there is no conflict.
- **Sweep vs. an in-flight upload into an existing Project:** the row is committed, so the sweep skips it. If a purge or Account deletion lands mid-upload, the upload's `require_active … FOR UPDATE` fails, its rollback deletes the object, and the sweep backstops that.
- **Sweep vs. phone staging:** staging lives under the Project prefix, and the Project row exists while the batch is live.
- **Reset-link verification vs. takeover:** after a reset verifies the email, the takeover condition (`email_verified_at IS NULL`) is false. A later Google sign-in is accepted as automatic linking, which is the intended verified path, and the reset already ended any attacker sessions.
- **Theme vs. AD-1/AD-22:** prefs go through `/api/me/prefs`, which is on the bookkeeping allowlist, so archived or deleted Projects don't block it.
