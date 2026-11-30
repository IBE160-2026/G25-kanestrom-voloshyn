---
title: 'Story 7.5: Complete the bilingual interface (FR-29)'
type: 'feature'
created: '2026-11-30'
status: 'done'
baseline_commit: '2db3f963be6e856a5d8f74925195de176b48c8d7'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/_bmad-output/implementation-artifacts/epic-7-context.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Every V1 surface is built, but nothing checks that the whole app is bilingual. No test covers plural forms beyond one key, untranslated Norwegian, hard-coded text, or that every API error code has a translation. `nb.json` has not been compared with the signed wording in EXPERIENCE.md since Epics 4–7 added strings, so FR-29 cannot be called done.

**Approach:** Add automated checks that fail on any gap. Audit `nb.json` and the backend's Norwegian auth emails against EXPERIENCE.md › Strings by surface, and fix whatever doesn't match. Record the outcome in the sign-off file.

## Boundaries & Constraints

**Always:** Norwegian follows the glossary and decisions D1–D6 (including the spaced ellipsis "Leser …"). Interface text lives only in `frontend/src/i18n/` (AD-26). Generated content stays in the material's language. Tests use the real catalogues, never a mocked `react-i18next`.

**Never:** No new features and no layout or behaviour changes. Never change the English wording. Never add a new user-facing string without both reviewers' approval in this spec. Never edit a `status: final` doc without approval recorded here.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Plural pair | a key `x_one` exists | `x_other` exists in both catalogues, and the reverse | test fails naming the key |
| Count without plural | a value uses `{{count}}` | the key is a `_one`/`_other` pair, or is on an explicit allowlist | test fails naming the key |
| Untranslated | an `nb` value equals the `en` value | allowed only for the allowlist (e.g. "Quiz", footer credit, "EN \| NO", brand names) | test fails naming the key |
| Error code | a code the backend raises (AppError, `error_response`, HTTP mapping) | `errors.<code>` exists in both, or the code is on an allowlist of codes the SPA handles without showing text (e.g. `google_takeover`, `flashcard_set_ended`, `review_in_progress`) | test fails naming the code |
| Hard-coded text | a `.jsx` file (not a test) with a JSX text node or a literal `aria-label`/`placeholder`/`title`/`alt` | none found | test fails naming file and line |

## Decisions (Cristoffer, 2026-11-30)

1. `chat_busy` and `link_failed` keep the generic error text. Both go on the error-code allowlist, and no new strings are added.
2. Every Norwegian string the app already shows that is still pending approval is approved now. That covers password show/hide, Caps Lock and "Gjenta passordet"; "Slipp filene her"; the Utseende/theme texts; the sign-in method line; "E-postadressen er bekreftet"; "Send bilder" and the single-image phone batch text; and the 7.3a, 7.3b and 7.4 texts marked pending. Add them to EXPERIENCE.md and the sign-off file, so FR-29 closes with no exceptions.
3. EXPERIENCE.md wins: fix `nb.json` and `mailer.py` to match it. Where EXPERIENCE.md breaks a D1–D6 decision (e.g. "Analyserer…" without the space under D5), fix EXPERIENCE.md instead.
4. Keep the spec whole despite its size (about 1,870 tokens): the checks only pass once the audit is done.

</frozen-after-approval>

## Code Map

- `frontend/src/i18n/catalogues.test.jsx` -- already checks key parity, `_meta.status`, and one plural key; extend it with the plural-pair, `{{count}}`, and untranslated checks. Skip `_meta`, as `keys()` already does.
- `frontend/src/i18n/errors.js` -- `errorText` falls back to `errors.generic` for an unknown code; do not change it.
- `frontend/src/i18n/en.json`, `nb.json` -- about 540 lines each; `errors.*` holds the API codes.
- `backend/app/errors.py` -- `AppError`, `error_response`, `_HTTP_CODES` (L41).
- Backend codes are raised with literals in `AppError(...)`, `error_response(...)` and subclasses' `super().__init__(status, "code", …)`. The dynamic ones are `api/flashcards.py:122`, `api/phone.py:126` (`refusal.code`) and `services/review.py:94` (`INSUFFICIENT_MATERIAL`). An AST scan finds 35 literal codes. Missing from `errors.*` today: `chat_busy`, `flashcard_set_ended`, `google_takeover`, `link_failed`, `review_in_progress`. The SPA handles three of them without text: `client.js:8`, `FlashcardSession.jsx:108`, `ReviewStart.jsx:62`.
- `backend/app/mailer.py` -- the Norwegian verification and reset emails (L32, L60); audit them against EXPERIENCE.md's email rows.
- `_bmad-output/planning-artifacts/ux-designs/ux-AI-StudyBuddy-2026-10-13/EXPERIENCE.md` -- Strings by surface (from L117), Norwegian in the last column. `(proposed)` appears only in the L876 history note; leave it.
- `.../norwegian-strings-signoff.md` -- add a 7.5 audit line to the sign-off record.
- An audit helper exists in the scratchpad (`nbaudit.py`). It is noisy (about 420 of 713 fragments flagged, mostly counts, emails and arrows). Use it as a starting list, not as a test.

## Tasks & Acceptance

**Execution:**
- [x] `frontend/src/i18n/catalogues.test.jsx` -- add the plural-pair, `{{count}}`-without-plural, and untranslated-NB checks with small named allowlists -- matrix rows 1–3.
- [x] `backend/tests/test_error_catalogue.py` (new) -- AST-scan `backend/app` for literal codes, add `_HTTP_CODES` values and the known dynamic ones, and assert each is in `errors` of both `frontend/src/i18n/*.json` or on a commented allowlist -- matrix row 4. The backend owns the codes, so the check lives there.
- [x] `frontend/src/i18n/hardcoded.test.jsx` (new) -- read every non-test `src/**/*.jsx` and fail on literal JSX text or literal `aria-label`/`placeholder`/`title`/`alt` -- matrix row 5.
- [x] `frontend/src/i18n/nb.json` (+ `en.json` only for new approved keys), `backend/app/mailer.py` -- fix every mismatch with the signed Norwegian, following Decisions 1 and 3.
- [ ] EXPERIENCE.md, `norwegian-strings-signoff.md` -- record the approvals from Decision 2 and the 7.5 audit date, and append to the UX `.memlog.md`.

**Acceptance Criteria:**
- Given the interface in Norwegian, when the student walks through UJ-1 to UJ-5, Settings, deletion, error, limit and generation states, then every visible string is Norwegian and uses the glossary terms.
- Given this story is done, when `nb.json` is compared with EXPERIENCE.md, then every Norwegian string matches the signed wording.

## Implementation Notes

- Checks: `catalogues.test.jsx` (plural pairs, `{{count}}` without plural, untranslated NB, stale allowlist entries); `hardcoded.test.jsx` (scans the component sources through Vite's raw `import.meta.glob`, skips code between JSX expressions); `backend/tests/test_error_catalogue.py` (AST scan of 35 codes plus `_HTTP_CODES`).
- Allowlists: `chat_busy` and `link_failed` (Decision 1); `google_takeover`, `flashcard_set_ended` and `review_in_progress`, which are handled without text. Untranslated-on-purpose keys include brand names, "Quiz" (D6), "Send", "Start", "Cyan", EN/NO, the footer credit, and `flashcards.session.spaceKey` ("Space").
- Mismatch found: the read-only refusal said "This project is read-only." where EXPERIENCE.md has archived/deleted variants. `ProjectReadOnly` now sends `params.state` ("archived" or "deleted"), including on the chat stream's error event. `errorText` maps `params.state` to the i18next `context`, and `errors.project_read_only_archived` / `_deleted` were added (EN and NB from EXPERIENCE.md). The plain key stays as the fallback.
- D5: the 16 rotating progress status lines now use the spaced ellipsis, in both `nb.json` and EXPERIENCE.md.
- Decision 2: 18 Strings-by-surface rows were added for the strings the app showed but EXPERIENCE.md lacked, tagged as approved by Cristoffer on 2026-11-30. The sign-off file has a Story 7.5 row (Cristoffer ticked; Ihor still to tick) and an audit record line.
- Audit leftovers (no change): "Mistake Review, already starting" is not shown because the app follows the round already being made (Story 3.4 design). "Flashcards, set ready (until Story 4.2)" is superseded. The batch name lives in `services/materials.py` and matches.

## Spec Change Log

## Review Triage Log

| # | Source | Finding | Verdict | Evidence | Route |
|---|--------|---------|---------|----------|-------|
| 1 | BH, EC | A purged Project mid-stream (`project is None`) got "deleted, restore it" | medium | `chat.py` `_save` built `ProjectReadOnly(None)`, which defaulted to the deleted state | patch: `not_found` when the row is gone; `ProjectReadOnly` now requires the row |
| 2 | BH, EC, VG | The error-code scan missed `JobFailed(CONST)`, `{"code": X}` stream events, `code=` keywords and the `http_error` fallback; the docstring overclaimed | medium | single-arg and constant-name calls were skipped; the spec asked for the dynamic codes | patch: resolve module constants, read `JobFailed`, dicts and keywords; add a scanner self-test. No new untranslated code turned up |
| 3 | BH, EC, VG | The hard-coded-text scan missed text beside `{expr}`, text with `( ) &`, and braced attribute literals; line numbers drifted | medium | checked the regexes against the cited examples | patch: brace-aware runs, a narrower code filter, `attr={'…'}`, comments blanked to newlines; self-test extended; zero hits on real sources |
| 4 | VG, BH | `useChat` forwarding stream `params` was untested | medium | fakeApi sent `{code}` only | patch: fake stream takes params, plus a ProjectChat test for the deleted wording |
| 5 | BH | The allowlist staleness test only read `en.json` | low | direct correction | patch: both catalogues |
| 6 | EC | `{{ count }}` spacing and `_zero/_few/_many` suffixes escaped the plural checks | low | direct regex correction | patch |
| 7 | BH | `epic-7-context.md` still called the pending strings unapproved | low | the same change approved them | patch: sentence updated |
| 8 | BH | The Read-only row kept a bare `[ASSUMPTION: copy]`; the fallback text wasn't marked as such | low | doc only | patch |
| 9 | BH | The tests sent `rename_topic` twice to read `params` | low | the extra request was redundant | patch: assert on the same response |
| 10 | BH, EC | `errorText` maps `params.state` to context for every code | low | only `project_read_only` sends `state` today; documented in `errors.js` | reject: no caller is harmed, and scoping adds a branch |
| 11 | BH | Arrays (progress `lines`) are skipped by the untranslated check | false | `keys()` recurses into arrays (`Object.entries`), so `progress.lines.0` etc. are compared item by item |  reject |
| 12 | BH | Decision 2 is only partly carried out (single-image batch text, 7.3a/b/7.4) | false | the reverse audit finds every `nb.json` value in Strings by surface; the 7.3/7.4 texts are the Settings rows added | reject |
| 13 | BH, VG | The `mailer.py` audit left no trace | false | the audit compared the mailer strings and found no mismatch, so no code change; recorded in the sign-off record line | reject |
| 14 | BH | New strings have one signature (Ihor's 7.5 tick missing) | low | process, not code; Decision 2 records Cristoffer's approval | reject: surfaced to the user as an open item for Ihor |
| 15 | BH | Other attributes (`label=`, `aria-placeholder`) and plain `.js` modules aren't scanned | low | no `.js` module renders text; `label` props carry `t()` values | reject |

## Verification

**Commands:**
- `cd backend; uv run pytest` -- expected: all green with `LLM_MODE=mock` against local Supabase
- `cd frontend; npm test; npm run lint` -- expected: all green (run from PowerShell)

**Manual checks:**
- Switch to NO in the running app and click through every screen; no English text appears outside the student's own material.
