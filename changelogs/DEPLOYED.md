# Deployment ledger

**What this file is for.** A changelog records what a release *contains*. Nothing
recorded whether it had *shipped* — so the only signal a later reader had was
each changelog's closing line, which was written *before* the deploy and never
revisited.

**That gap cost eight reports.** From 07-23-26 to 07-31-26 every nightly auto-run
opened with "deploy v3.13.1 → v3.17.x" as its top priority, and the deploy
checklist grew from 7 items to 13. On 07-31-26 Mason confirmed **every one of
those releases had shipped on the day it was written.** Each run read the same
"folds into the pending deploy" line, believed it, and wrote it forward. Nobody
was wrong at any single step; the state simply had nowhere to live.

**So: update the table when you deploy.** One line. It is the only place that
knows.

---

## Status

Dates are the commit that introduced each release's changelog, recovered from
`git log --diff-filter=A`. Mason confirmed 07-31-26 that deploys follow pushes
same-day, so commit date == deploy date **for everything up to v3.18.0**. The
v3.13.x dates come from v3.13.2/v3.13.3's own explicit `**Deployed:**` markers,
which predate this file and are more specific than their commit dates.

> **⚠️ That equivalence broke at v3.18.1 (noted 08-02-26).** It was committed
> 08-01 and deployed 08-02 — the first release where the two dates differ. The
> 08-02 nightly review had already been caught by this from the other side: it
> ran `git log --diff-filter=A`, got 08-01, and concluded v3.18.1 was live,
> while the row below said *not deployed* in as many words.
>
> **So do not re-derive deploy dates from commit dates, in either direction.**
> `--diff-filter=A` dates a commit. This table answers "is it live". They were
> the same number for eighteen releases and that made the shortcut look safe;
> it was a coincidence, not a rule.

| Release | Deployed | Commit | Notes |
|---|---|---|---|
| v3.13.0 | 07-15-26 | `7e35a15` | Officer transition checklist, `roles_json` XSS fix |
| v3.13.1 | 07-15-26 | `6440535` | Login-pipeline regression tests |
| v3.13.2 | 07-15-26 | `6440535` | Credential re-auth recovered, snapshot hardening |
| v3.13.3 | 07-15-26 | `6440535` | Passkey vote confirmation, vote-page reliability |
| v3.14.0 | 07-17-26 | `6440535` | Voting batch — auto-close parity, WebSocket push, vote receipts, turnout panel. Migration `0007` |
| v3.14.1 | 07-18-26 | `35ab66a` | 🔴 public `/media/` exposure fixed; mobile broken-seal fix |
| v3.14.2 | 07-19-26 | `1468ab9` | Filename sanitisation, RFC 5987 Content-Disposition |
| v3.15.0 | 07-19-26 | `1468ab9` | Mobile UI pass, pip-audit fix |
| v3.15.1 | 07-19-26 | `8198001` | |
| v3.15.2 | 07-19-26 | `72c01e4` | Scheduler fix |
| v3.15.3 | 07-20-26 | `bf3c7c0` | 502 geolocation error fixed |
| v3.15.4 | 07-22-26 | `c8628ac` | 07-22 auth security sweep findings A–C |
| v3.15.5 | 07-22-26 | `c8628ac` | |
| v3.15.6 | 07-23-26 | `58c9d58` | Page-visits filter; three 500-on-use admin-v2 search boxes fixed |
| v3.15.7 | 07-23-26 | `faf4e70` | Admin-v2 security mobile pass |
| v3.15.8 | 07-24-26 | `9c7c9d1` | `manage.py preflight` |
| v3.15.9 | 07-24-26 | `9c7c9d1` | CSP nonce fixes on 6 templates; chapter-stats Chart.js vendored |
| v3.15.10 | 07-24-26 | `9c7c9d1` | Supply-chain check fixes, integrity manifest auto-discovery |
| v3.16.0 | 07-24-26 | `9c7c9d1` | Admin full-coverage pass — 82 models registered |
| v3.16.1 | 07-24-26 | `9c7c9d1` | Admin feature-area sections |
| v3.16.2 | 07-25-26 | `6a1909f` | **Admin confidentiality boundary** — the standing rule in CLAUDE.md |
| v3.16.3 | 07-28-26 | `c95bfa6` | Kai search gating; template URL-name test |
| v3.17.0 | 07-29-26 | `619eaae` | |
| v3.17.1 | 07-29-26 | `619eaae` | |
| v3.17.2 | 07-29-26 | `619eaae` | |
| v3.17.3 | 07-29-26 | `cc5afea` | N+1 sweep; revived the year-dead event sign-up views |
| v3.17.4 | 07-29-26 | `b2ffd17` | `Attendance.date` fix + migration `0010`; changelog cache fix |
| v3.17.5 | 07-30-26 | `c608f82` | 07-30 auto-run fixes — cache-key bounding, geo exports, two ceilings |
| v3.17.6 | 07-30-26 | `95dd8f8` | URL hyphen rename follow-through; `nginx.conf` changed |
| v3.17.7 | 07-31-26 | `abe7367` | 07-31 auto-run fixes — 🔴 Kai bulk-export redaction, home-page join reuse, geo-guarded query-param exports |
| v3.18.0 | 07-31-26 | `eb9f72e` | 🔴 Kai recusal + stand-ins, appeals (bylaws § b.i), case aging, assignment, per-year case numbers. **Migration `0011` includes a data backfill.** |
| v3.18.1 | 08-02-26 | `0b9dcd1` | 🔴 08-01 auto-run fixes — Kai search oracle, activity-feed identity redaction (4 renderers), print-view header, exec-board bypass, CI migration gate. **Migration `0012`.** Committed 08-01, deployed 08-02 — the one release so far whose commit date and deploy date differ. |
| v3.18.2 | 08-02-26 | `eeebfae` | 🔴 08-02 auto-run fixes — `ActivityLog` was the eleventh Kai surface (submitter + accused named to every officer/chair); `is_admin` no longer grants Kai access, `KaiBreakGlassGrant` + `manage.py kai_break_glass` replace it; batched recusal lookup, folded aggregate, truncation notice, bounded case-number retry. **Migration `0013`.** ⚠️ **Run `manage.py check` after deploying — `src.W001` fires if nobody can open Kai.** *Shipped without `migrate` being run; the admin dashboard 500'd on the missing `KaiBreakGlassGrant` table until it was. See v3.18.3's `src.W002`.* |
| v3.18.3 | 08-02-26 | `41067c9` | Backlog session — query-budget suite, party-safe surface test (which immediately caught the v3.18.1 oracle reproduced inside `kai_audit.py`), full-suite re-baseline, four calendar N+1s, 51-query security-alerts N+1, `src.W002` for an out-of-date schema, two stale traversal tests, four dead files deleted. **No migration.** |
| v3.18.4 | 08-04-26 | `ad245ed` | 🔴 08-03 auto-run fixes — the `/activity-logs/?user=` author filter was a Kai disclosure the redaction could not cover; v3.18.3's second axis only fired when both identity flags were held; shared case resolution (`rows_for_cases_q`); CSV export bounded; Kai flags memoised per request; calendar upcoming-events bounded. **No migration.** *Shipped with its 15 tests never having been executed; they were run 08-04-26 alongside v3.18.5's and are green (47 in `test_kai_audit_log`, 25 in `test_kai_party_safe_surfaces`).* |
| v3.18.5 | 08-04-26 | `d804b6d` | 🔴 08-04 auto-run fixes — `redact_kai_logs` redacted three fields and the page rendered four: `ip_address` was printed and exported unredacted on Kai rows and left searchable, reconstructing the disclosure v3.18.4 closed one column over. Plus a negated JSON key transform silently dropping rows, and two export-CSV nits. **No migration.** ✅ **Both Kai audit suites executed 08-04-26 — 47 + 25 = 72 green on sqlite**, which also clears v3.18.4's 15. *Not yet checked: the negative control (do the new tests actually fail against the pre-fix tree?) and a Postgres run of the JSON-negation test. See `v3.18.5.md` → Tests.* |
| v3.18.6 | 08-04-26 | `0f2bf73` | N+1 fixes on two dashboards found by prod dev mode — `/admin-v2/two-factor/` (130 → 3: `user_has_device` walked every OTP device class per member, `two_factor_requirement` was an unjoined reverse OneToOne) and `/service-hours/dashboard/` (88 → 4: four per-member aggregates collapsed into four grouped ones). **No migration.** ⚠️ **Two new `test_query_budgets.py` classes ship WITHOUT a `BUDGET` constant — measure and fill them in.** |
| v3.18.7 | 08-07-26 | `97e2100` | *Pushed 08-06-26, deployed 08-07-26 with the five-release batch.* 08-06 auto-run fixes, all in the middleware chain — `SystemLockdown` read uncached on **every** request incl. anonymous; the `IPBlacklist` gate skipped `/admin/` and `/contact/submit/`; session-hijack detection blind half of every cycle (baseline rewritten every 300 s, compared every 600 s); performance monitoring reporting zeros three different ways. Plus `SiteSetting` caching. **No migration.** ⚠️ **Caches a security control — after deploying, activate lockdown and confirm it engages on the very next request, not five minutes later.** 48/49 tests green on the first run; the one failure was a defect in a new test, since fixed. |
| v3.19.0 | 08-07-26 | `97e2100` | *Pushed 08-06-26, deployed 08-07-26 with the five-release batch.* Private legislation drafts on My Work. **Migration `0014` — includes a data backfill; read the changelog's deploy notes.** |
| v3.19.1 | 08-07-26 | `97e2100`, `2d64116` | *Pushed 08-06-26, deployed 08-07-26 with the five-release batch.* Foreword document staged ahead of the chapter vote, four per-document C&B feature flags, and explicit document ordering (`GoverningDocument` had **no `Meta.ordering` at all** — order was whatever the DB returned). **Migration `0015`.** ⚠️ **Deploy order matters: `migrate` → `seed_feature_flags` → `seed_cnb_documents`.** The Foreword stays invisible until `cnb_foreword` is toggled on — it is unpassed governance, and it fails closed via `FeatureFlag.DISABLED_BY_DEFAULT`. `2d64116` also swept five multi-line `{# … #}` comments (which render) and added `src/test_template_comments.py` to stop a fourth occurrence. |
| v3.18.8 | 08-07-26 | `f260539` | *Pushed 08-06-26, deployed 08-07-26. **Row added 08-07-26** — this release was committed and pushed with its changelog still reading "Committed & pushed: not yet", and had no row here at all until the 08-07 auto-run caught it. See the note below.* **Every audit trail was recording the Cloudflare edge, not the visitor** — found from a prod activity-log export where all 22 distinct IPs were Cloudflare and a credential-stuffing burst shared an address pool with six members' logins. Five surfaces parsed X-Forwarded-For inline and took the rightmost entry; that rule is safe behind nginx alone and inverts behind Cloudflare. All consolidated onto `get_client_ip` + `src/test_client_ip_single_source.py`. Also removed the duplicate logout `ActivityLog` row. **No migration.** ⚠️ **Tests never executed.** |
| v3.19.2 | 08-07-26 | `bdda0e1` | *Pushed 08-06-26, deployed 08-07-26. **Row added 08-07-26** — same omission as v3.18.8.* Release Login Lockout button on the user security page, plus the bug it exposed: Parliament locks out through **two systems with nine cache keys**, and the admin's Clear button hand-listed six under a comment reading "all three systems". The three it missed were the whole `account_*` family — **the username lockout an ordinary member hits by mistyping his password** — so clearing reported success and left him locked out. Fixed by `clear_lockouts_for()`. **No migration.** ⚠️ **Tests never executed.** |
| v3.19.3 | 08-07-26 | `b98ce12` | 08-07 auto-run fixes. 🟠 **Draft attachments were readable by any authenticated member** — the row was author-scoped, the file was served by `/media/` (`@login_required`, no owner check) under a name the v3.14.2 slugifier derived from the title. New `serve_legislation_draft_document` + uuid storage names + publish now COPIES out of the private directory. 🟠 Opt-in `CLOUDFLARE_VERIFY_ORIGIN` — `CF-Connecting-IP` was trusted unconditionally, and v3.18.8 put the blocklist, both rate limiters, the honeypot ban, the geo gate and every audit row behind it. 🟠 `PerformanceMiddleware` re-serialised a 500-entry list through Redis on **every** request (~19 KB, 2 round trips) — now sampled, with exact counters. Plus the `LegislationDraft` admin note, `clear_lockouts_for(match=…)`, and these two ledger rows. **Migration `0016`.** ⚠️ **Defaults OFF for the Cloudflare check — read `v3.19.3.md` before enabling.** |
| v3.19.4 | 08-08-26 † | `0bcf510` | *Committed & pushed 08-08-26.* 08-08 auto-run fixes, all 🟡 and four of five in `performance.py`. `perf_sampled_count` was written on every stored sample and **read by nothing**, while `stored_samples` used a saturating `len()` — the same defect v3.19.3 had just fixed for `total_requests`, sixty lines below the fix; now `sampled_requests` (exact) and `stored_samples` (occupancy) are separate. `memory_report`'s "buffer near capacity" check could never be false (a full ring buffer is the steady state) — replaced with a byte measurement. Three wrong accuracy claims corrected and `requests_last_hour` → `samples_last_hour`; the admin-v2 dashboard, the only human-facing reader, finally says its averages are sampled. `FORGED_CF_HEADER` throttled per socket peer — unthrottled it could roll a `RotatingFileHandler` shared with every other security event. Draft attachments now have exactly one lifetime: a `post_delete` receiver, and publish unlinks the redundant private original `on_commit`. **No migration.** ⚠️ **31 new tests, none executed — sixth consecutive batch.** |
| v3.19.5 | 08-09-26 † | `b7c80be` | *Committed & pushed 08-09-26. **Row corrected 08-09-26**, minutes after the commit — the fourth release running whose ledger lines went in stale. See the note below.* 08-09 auto-run fixes. 🟠 **The v3.19.3 draft-file fix left the old route open, and two reports recorded it as closed.** `serve_legislation_draft_document` was built and both templates repointed, but `media/<path:path>` was never touched — so any authenticated member could still fetch any draft at `/media/legislation_drafts/<name>`, and the uuid that v3.19.3 calls *"explicitly NOT the access control"* was the access control. Pre-`0016` drafts had only a slug of the bill's title. Fixed with `PRIVATE_MEDIA_PREFIXES`, checked on the **resolved** path. 🟡 "Exactly one lifetime" did not cover **replace or clear** — the two things a member does from the edit form; `LegislationDraftForm` now unlinks the file it replaces. 🟡 The buffer threshold could not fire (512 KB vs a full buffer) **and the 13,693-byte measurement it came from was taken on identical entries, which `pickle` memoises** — real cost is 22–33 KB; now a per-entry budget beside the measurement. 🟡 The suppressed `FORGED_CF_HEADER` count expired unread whenever a burst stopped. **No migration.** ⚠️ **20 new tests, none executed — seventh consecutive batch.** |
| v3.19.6 | 08-11-26 † | `aef4f73` | *Committed & pushed 08-11-26 01:03. **Row corrected 08-11-26** — the FIFTH release running whose ledger lines went in stale, and this time inside the very commit that committed them. `src.W003` has now been deferred through five instances; build it.* 08-10 auto-run fixes. 🔴 **`/media/` served EIGHT more upload directories under a narrower promise than its own** — Kai allegation attachments, slating GPA screenshots and application files, excuse documents (doctors' notes), service-hours proof and bug screenshots, all readable by any authenticated member at a `slugify()` name, and all exempt from 2FA and lockdown. v3.19.5 built the right mechanism (`PRIVATE_MEDIA_PREFIXES`) and put ONE entry in it, calling drafts *"the first such thing in this codebase"*; it was the ninth, because nothing had enumerated the population. Fixed with 8 ownership-aware views, a schema-walking classification test that fails the build on an unclassified `upload_to`, and uuid names for the four confidential directories. Also caught: a view that checked access then `redirect()`ed to `/media/`. 🟡 The buffer budget was a TOTAL that three places called per-entry — fourth release on that condition, and the test guarding it asserted the inverse. 🟡 The forged-header tally still died with a burst that ends; now flushed on the write side at powers of ten. **Migration `0017` (AlterField only).** ✅ **TESTS RUN — 1,240 across all 58 modules**, first time in eight batches; 12 pre-existing failures, all reproduced on pristine `b7c80be`, incl. one v3.19.5 test that has never passed. |

| v3.19.7 | 08-13-26 † | `de0aeea` | *Committed & pushed 08-13-26. **Row corrected 08-13-26** — the SIXTH release running whose ledger lines went in stale, and the first one `src.W003` caught after the fact: the check built IN this release reported this release, on the 08-13 auto-run's `manage.py check`. That is the guard working and nobody running it — see v3.19.8, which puts it in `preflight`.* 08-11 auto-run fixes. 🟠 **Every private upload was served `inline` with a content type guessed from its filename, and four of the eight writers validated nothing** — `gpa_screenshot` trusted the uploader's own multipart `content_type` header, the three custom-field `file_value` writers checked nothing at all. A `.html` stored in `slating/gpa_screenshots/` came back as `text/html` on this origin, to the committee reviewing it. Fixed in three layers: an inline allowlist (PDF + raster images; **not** `image/svg+xml`), a storage-level refusal that no writer can bypass, and `validate_uploaded_file` at the four sites. Found on the way: **`validate_mime_type` had never rejected anything** — its `raise` was inside a `try` whose `except Exception` logged it — and `BLOCKED_EXTENSIONS` named `.php`/`.jsp`/`.exe` but not `.html`/`.svg`. 🟡 The two monitoring-liveness tests **could not pass** since v3.19.3 made storage 1-in-20 probabilistic. 🟡 The lockout-release negative control asserted `!= 302` and then `in (302, …)`; endpoint verified safe, test rewritten to assert the effect. 🟡 The suite's failure count **depended on partitioning** (8 vs 12) — the cache was never cleared between tests; new `TEST_RUNNER`. 🟡 The four `5x src_featureflag` N+1s fixed via `FeatureFlag.resolve_many`, plus two uncached `.get()`s in `view/api.py` that an `ACCEPTED_REPEATS` entry had misdescribed as cold-cache artefacts. 💡 **`src.W003` BUILT — the ledger check, after five instances and four deferrals.** A `manage.py check` that reconciles each changelog's `**Committed & pushed:**` line and its row here against `git log --diff-filter=A`. ⚠️ **It says NOTHING about deployment** — per this file's own 08-02-26 amendment, `--diff-filter=A` dates a commit and cannot know whether a release shipped, so the Deployed column stays yours by hand. Both of its first two runs found bugs in itself (68 pre-ledger releases reported as defects; two corrected changelogs reported because their correction notes quote the words *"not yet"*), and its third run found the real thing: `v3.19.6.md` still read *not yet* inside the commit that committed it. **No migration.** ✅ **1,270 tests, 0 failures, under two partitionings that agree.** |

| v3.19.8 | 08-13-26 † | `3111b22` | *Committed & pushed 08-13-26. **Row corrected 08-15-26** — the SEVENTH release running whose ledger lines went in stale, and the second `src.W003` caught after the fact. The check is not failing; the moment is. See v3.19.9, which puts the check in the pre-push hook — the last trigger before a commit leaves the machine.* 08-13 auto-run fixes, all in code v3.19.7 wrote two days earlier. 🔴 **`validate_mime_type` began rejecting every Word and Excel document in the chapter.** v3.19.7 correctly fixed a `raise` trapped inside its own `except Exception` — and nothing asked what a check that had never rejected anything would start saying no to. The MIME map was dead code since 2025: `.xlsx` failed on a 2 KB sniff window too small to identify any OOXML file (8 KB suffices), `.docx` because libmagic reports it as `octet-stream` at every window. All 17 upload paths, including doctors' notes and legislation. Fixed by writing the enumeration FIRST (`test_upload_type_fixtures.py` walks `ALLOWED_FILE_TYPES` and fails the build on an extension with no real sample), widening the window, and validating zip-backed formats **structurally** — open the container, read what it declares — rather than admitting `application/zip`, which would have made the check meaningless. The new test caught a truncation bug in its own fix on the first run. 🟠 **The v3.19.7 test runner cleared every cache alias, and in production that alias is the session store** — `manage.py test` on the server would have signed out the chapter. Settings now force LocMem under test; the runner refuses to start against anything else. 🟡 The inline allowlist protected six private directories and not the ten public ones — seventh instance of "a rule stated correctly, then something left outside the helper", and the first where the thing left outside was the LARGER surface. Now shared via `src/utils/content_disposition.py`. 🟡 **`src.W003` works and nothing ran it**; now gated by `manage.py preflight`, verified by negative control. **No migration.** ✅ **1,313 tests, 0 failures, two partitionings agree.** ⚠️ **Unresolved and recorded:** a failure in `test_hardcoded_urls` surfaced under `--parallel` as `TypeError: cannot pickle 'traceback' object` with no test name, and a minimal reproduction did not reproduce it — re-run serially before trusting a parallel run that dies that way. |
| v3.19.9 | 08-15-26 † | `ee295da` | *Committed 08-15-26. **Row filled in 08-15-26, minutes after the commit and before the push** — the first time this line has been corrected at the right moment rather than days later, because the new pre-push hook stopped the push and said so. That is the whole point of moving the check to push time.* 08-15 auto-run fixes, reviewing v3.19.8. 🟠 **Four ordinary malformed Office files were HTTP 500, not "rejected".** v3.19.8's structural zip check caught `(BadZipFile, OSError, EOFError)` around the `ZipFile()` constructor and left `archive.open()`/`read()` — the second half of the same operation — outside it; an unsupported compression method, an encrypted entry, a corrupt member (`BadZipFile`, the *same type the handler names*) and an encrypted ODF `mimetype` all escaped uncaught, on all 17 upload paths, reachable by any member. Fixed by splitting detection into a function containing no verdict, so the catch can be as broad as a stdlib parser deserves. 🟠 **`tblib` was missing, so `--parallel` could not report ANY failure** — it aborted the whole run with `TypeError: cannot pickle 'traceback' object` and no results at all. Closes v3.19.8 §5; also corrects that report's claim that CI runs in parallel (it does not). 🟡 **The v3.19.7 cache isolation was absent in SPAWNED workers, i.e. on macOS** — installed in the launching process, and Django re-bootstraps spawn workers with the module-level `setup_test_environment`, never the runner's override. Measured `True` under fork, `ABSENT` under spawn. 🟡 **The pre-push hook has never been installed** — `.git/hooks/` holds only samples; the guard that would have caught `test_url_smoke` red 07-30→08-02, v3.19.6's 12 pre-existing failures and seven stale ledger lines has never run. Now also gates the release-integrity checks (an `--amend` at push time vs a follow-up commit at deploy time), with a test that fails when it is missing or stale. **No migration** (but `pip install -r requirements.txt` — `tblib` is new). Plus two carried housekeeping items: `test_hardcoded_urls`'s OOXML part-name literals replaced by a rule (`_is_ooxml_part_name`, both literals removed so the rule is not masked by a list), and `preflight`'s check partition stated once — the latter flagged on a `CheckMessage.__eq__` mechanism that **turned out not to exist**, recorded as such. ✅ **1,339 tests, 0 failures, two partitionings agree; 7 new tests verified failing against the pre-fix tree.** |
| v3.19.10 | 08-20-26 | `6c7a44a` | 08-17 auto-run fixes. 🟠 **CI's Security Check job had been failing since 07-29-26** — nineteen days, ~12 pushes: `bandit -r src/ -ll` exited 1 on 12 MEDIUM findings (all benign, all now carrying justified inline `# nosec`), bisected against `git archive` of ten release commits. Nothing swallowed the signal; GitHub showed a red ❌ on every push and nobody downstream read it. **v3.19.9's new pre-push hook does not run bandit or pip-audit**, so the one gate that was red is the one the new gate does not cover. 🟠 **7 CVEs in 2 pinned deps** — `sqlparse` 0.5.5 → 0.6.0 (4, all unreachable: transitive, never imported here) and `cryptography` 48.0.1 → 50.0.0 (3, of which **PYSEC-2026-3553 IS reachable** — WebAuthn attestation carries a client-supplied `x5c` chain into a certificate path routine with an exponential blowup). Bump drags pyOpenSSL 26.2.0 → 26.4.0; suite verified green on the new versions *before* the pins moved. 🟡 **Every query budget was exactly 3 too high** — the first request in each `TestCase` pays `SystemLockdown.get_instance()`'s `get_or_create`, three queries production never spends, and the artefact sat one under `STALENESS_SLACK = 4` so the suite's own staleness check could not see it. All six re-measured; the two v3.18.6 dashboards finally have measured ceilings. 🟡 **The pre-push hook did not run the gate that was red** — both scans added, with flags pinned to `ci.yml` by a test, and a skip that is loud in BOTH directions (a check that cannot run must not report like one that failed, nor like one that passed); all four branches exercised with injected tools. 🟡 **`SystemLockdown.get_instance()` was a write on the read path** — `get_or_create` under middleware that runs on every request; now a read, with the absence cached via a sentinel because the naive fix would have traded INSERT-once for an uncached SELECT forever. **No migration; `pip install -r requirements.txt` IS required, and `make hooks` on every developer machine.** ✅ 1,349 tests, 0 failures under two partitionings; bandit exit 0 and pip-audit clean for the first time since July. |
| v3.21.7 | 08-21-26 ‡ | `af2d0fb` | 08-21 auto-run fixes, reviewing v3.21.5 and v3.21.6 — both findings are in code less than a day old and both are the same shape. 🟠 **`get_client_ip` returned attacker-chosen strings verbatim into ten `inet` columns.** v3.21.6 fixed the sentinel reaching `ActivityLog` at the point of storage, correctly, and built the right helper — then pointed it at **one writer out of ten**. Its enumeration test walks `apps.get_models()` and asserts `field.clean('unknown', …)` raises, which is a property of `django.db.models.GenericIPAddressField`: true in every Django project ever written, and therefore **incapable of going red**. ⚠️ **A WALK THAT CANNOT FAIL IS NOT AN ENUMERATION** — ask what would have to be true for it to fail, and if the answer is "Django would have to change", it is measuring the framework. The population that mattered was the **writers**, not the columns. Measured: `CF-Connecting-IP: '; DROP--` came straight back out under the **shipped default** posture (`BEHIND_CLOUDFLARE=True`, `CLOUDFLARE_VERIFY_ORIGIN=False`) and landed in `HoneypotAccess.ip_address` (inet, NOT NULL) and `IPBlacklist.ip_address`, plus four cache keys. Fixed at the single source v3.18.8 consolidated everything onto. Also: the `HoneypotAccess` INSERT was **the only unwrapped DB call** in a function unauthenticated scanners reach *by design*, and it sat **above** the ban — so anything that made it fail returned a distinguishing 500 *and* let the client keep going. **Recording the hit is the optional half.** 🟠 **v3.21.5's quiz anonymity threshold counted `PledgeTaskCompletion` rows**, and `education_toggle_completion` does `get_or_create` — so a chair marking two pledges `waived` unlocked the breakdown for a quiz **one person sat** (reproduced: `submissions = 3 | withheld = False`, every question `answered=1`, the score band printing one mark three times). ⚠️ **A THRESHOLD PROTECTS THE POPULATION IT COUNTS** — the gate read one table and every number on the page came from two others. Each statistic now gated on its own population; educators deliberately unaffected. **Second pass, at Mason's request** (the first left this as a decision): 🟠 **the schema could not say "no address", so every writer invented one.** `HoneypotAccess`, `LoginLockout` and `QuarantinedAccount` were `inet NOT NULL`, so the source fix could not finish — `None` into a NOT NULL column is an `IntegrityError`, **the same failure with a different exception class, and moving a failure is not fixing it.** **Migration `0020`** makes all three nullable, chosen over a second reserved sentinel (RFC 5737 `192.0.2.0`) because these tables are read **during incidents** by people who have not read the comment explaining the convention, and a sentinel that looks like an address gets read as one. **A sentinel is a label; stored in a typed column it has stopped being a sentinel and started being wrong data.** 🟡 **Widening a column is one line; the readers pay for it** — three took the value straight into another NOT NULL column, incl. the honeypot bulk-blacklist (would have raised **partway through**) and lockout→whitelist, which is what an admin clicks when a member is locked out and where the error fires **before** `clear_lockouts_for`, leaving him locked out behind a 500. 🟡 **`IPBlacklist` promised CIDR support it has never had** — `help_text` said "IP address or CIDR range", every consumer matches by exact equality, so a range has never blocked one request while reading as coverage. Corrected + `validators`; ⚠️ the column **deliberately stays a `CharField`**, because converting is `USING ip_address::inet` and hard-fails mid-deploy on any uncastable row — `manage.py preflight` now counts CIDR and junk rows separately, convert once it reports zero. ⚠️ **No PostgreSQL in the review sandbox**, so every `inet`-rejection claim is inferred from v3.21.6's real CI traceback on the identical column type and is marked as inferred throughout. **Migration `0020` — widening only, verified forward → back → forward.** ✅ 1,601 tests, 0 failures, 3 skipped under two partitionings; bandit 0 MEDIUM+; `check`, `makemigrations --check` and pip-audit clean; 19 of 30 new tests verified failing against `d7f925f`. |
| v3.21.6 | 08-21-26 ‡ | `40e9416` | 🔴 **CI run #401 failed with 50 errors and 0 failures, and all fifty were one bug:** `psycopg2.errors.InvalidTextRepresentation: invalid input syntax for type inet: "unknown"`. `signals.log_successful_login` coerces a missing IP to `'unknown'` — **correct** for `LoginHistory.ip_address`, an `EncryptedCharField` with `null=False` (v3.15.2 records that a `None` there crashed geo lookup and dropped login tracking) — and then passes the same variable to `ActivityLog.log_activity`, whose column is a `GenericIPAddressField`, i.e. `inet`. Every test that logs a pledge in hit it, because `force_login` builds a request with empty `META`. **Live since 05-28-26.** ⚠️ **SQLite has no `inet` type**, so it stored the string without complaint: the local suite, the pre-push hook and eight release notes were all honestly green while the column held a non-address. **A backend difference is not a portability detail; it is a type check you only run in one place.** In production it fails *quietly* — the call is inside a `try/except`, so a pledge login does not 500, the officer-review row is simply never written. Fixed with `ip_or_none()` (Django's own `validate_ipv46_address`, so it cannot drift from the column) applied **inside `log_activity`**, the only writer, rather than at the one call site that hit it. ⚠️ **The new tests fail on sqlite too, deliberately** — they assert the stored value, not that the insert didn't raise, which is what moves a Postgres-only failure onto a laptop; verified by removing the normalisation. Enumeration walks `apps.get_models()` and asserts all **ten** inet columns reject the sentinel. Also 🟡 **`src.W003` printed twenty-five false claims in that same CI log** ("v3.18.5 says `d804b6d`, git says `566aae6`", all the way down) because `actions/checkout@v4` fetches depth 1 and `--diff-filter=A` then attributes every file to the one fetched commit; it warned rather than failed, which is worse — it seeded the log with plausible wrong answers. Now silent on a shallow clone: **a check that cannot run must not report like a check that failed**, the rule `pre-push.sh` already states twice about itself. ⚠️ **Residual, named:** the 50 tests aborted at `force_login` on Postgres, so their *bodies* never ran there — a second body-level difference would be revealed, not fixed, by this release. **No migration.** ✅ 1,571 tests, 0 failures under two partitionings and two environments; bandit 0 MEDIUM+. **The claim to check is CI run #402, not this table.** |
| v3.21.5 | 08-20-26 ‡ | `c208080` | 🔴 **The Django CI workflow has never passed — 0 successes in the 400 runs GitHub retains, `is:failure` returns all 400.** Eight release notes here open with a green tick; every one is honest, and the suite was green **on one laptop**. Reproduced by running `f241f45` twice: Mason's environment 0 failures, CI's environment **18**. Fifteen are admin-v2 dashboard tests that read `ADMIN_V2_USER_IDS` out of the ambient environment — `.env` is gitignored, Mason's lists `73`, CI sets nothing — under comments saying the id "must match a constant in `admin_v2.py`", true until v3.17.0 moved it into the environment (**fifth stale-comment instance, and the first to keep a pipeline red**). Three are `test_digest_watchdog`, whose `override_settings(BASE_DIR=…)` is silently discarded by CI's `LOG_DIR: /tmp`, because `os.path.join` drops everything left of an absolute component — **a test that overrides a setting has not pinned the value if the code also reads the environment.** ⚠️ **And the alarm was broken in the same folder:** `.github/workflows/slack.yml` has been a five-line job *step* pasted at the top level of a workflow file since 02-08-26 — no `on:`, no `jobs:` — so it cannot parse: **312 runs, 312 failures, zero notifications**, and a permanently-red workflow beside `Django CI/CD` is part of why a red run there stopped meaning anything. Fixed in the test runner, which already exists because the *cache* leaked between tests; this is the same defect one layer out, **configuration leaking in from the host**. Neutralising the allowlist does not make those tests pass, it makes them fail *everywhere* — which is what forces them to say what they need. New `src/test_environment_independence.py` AST-walks `src/` for module-level env reads and fails on an unclassified one (the enumeration is three lines long and was never run); ⚠️ module level **only**, because an import-time read is baked in before any test starts and cannot be patched afterwards. Also 🟠 **v3.21.0's pledge quiz breakdown showed one pledge's exact score and right/wrong pattern to the whole class** — reproduced — under a header reading *"These are class totals. Nobody's individual answers are shown here."* Threshold of 3 in the **context builder, not the template**, matching `announcement_polls`' `> 2` and its "identifying early respondents by elimination" reasoning; educators unaffected. 🟡 A `--parallel` run can abort reporting **zero** tests despite `tblib`, so the push gate now re-runs serially when no summary line appears — *a gate that cannot say what failed is a gate that did not run*. Second pass added: 🟠 **`pledge_quiz_analysis` asked the sharing flag and not the entitlement** — `pledge_take_quiz` has always required a task to be *live* and assigned to this pledge; the analysis view, added four months later, applied neither, so an unpublished draft (and `education_duplicate_task` copies the sharing flag onto one) and another pledge's assigned quiz were both readable, question text and all. ⚠️ **My first draft of that note said nothing was disclosed** — reasoning that this release's own anonymity threshold would empty the rows — and running the control against `f241f45` disproved it, because that tree has no threshold either: **a protection you added five minutes ago is not evidence about the code you are reviewing.** Fixed with one shared `pledge_may_see_task` + a structural test (tenth instance of the shape). 🟡 **`education_add_meeting` was not atomic** — a failure between the two saves left an Event on the calendar with no meeting behind it and **no way to delete it from the UI**, since delete goes through the meeting. 🟡 Query budgets for `education_home` (37) and `education_pledge_detail` (34), with the property tests that outlive the numbers — v3.18.6 found two N+1 dashboards in prod rather than here because this suite only covers pages someone remembered to add, and **a measurement in a report is not a ratchet.** Plus `@require_POST` on the absence request. **No migration.** ⚠️ **`make hooks` required** (done in the review sandbox). ✅ 1,558 tests, 0 failures under two partitionings **and two environments**, bandit 0 MEDIUM+, pip-audit clean; **8/12 and 6/7 negative controls fail on `f241f45`.** |
| v3.21.4 | 08-20-26 | `f3658a9` | **Push gate: quiet and parallel.** Mason: *"just suppress it, this is really annoying and makes each push take several minutes."* **291 s → ~130 s** and **hundreds of output lines → 5**. The suite contained **43 `print()` calls** (34 in `src/tests.py`) and `test_ledger_check` instantiated the `preflight` command without capturing stdout, so every push printed a paste-ready ledger line for **`v9.9.9` — a fixture** — that read exactly like a real finding about a real release. ⚠️ The cost was never the noise: v3.19.9 had already had to make this hook re-print its verdict lines *because* a real `FAIL:` scrolled past behind this chatter and the first failure it reported was misdiagnosed as a vote bug. **A gate whose output nobody reads is a gate nobody reads.** Prints removed by AST (so multi-line calls came out whole), command stdout captured, and `src/test_suite_is_quiet.py` fails on a 44th. The hook now runs `--parallel` — safe only because `tblib` has been a dependency since v3.19.9, without which a parallel failure aborts with `cannot pickle 'traceback' object` and no results at all. ⚠️ **`scripts/pre-push.sh` changed — run `make hooks` on any other machine** (done on Mason's). Also **`make stamp-ledger`**, after the TENTH push blocked by `src.W003` — the one carrying the changelog that recommended building it. The gate was never the problem: it is right every time and prints the answer in its own error. What was missing is that acting on it meant hand-editing two lines per release. The tool decides nothing — it reads `git log --diff-filter=A`, the same source the check reads — and ⚠️ **deliberately never touches the "Deployed" column**, because git cannot know that and a tool inferring it would rebuild the 07-23→07-31 eight-report trap with better ergonomics. ⚠️ Its dry run caught a bug in itself first: testing only for the phrase "not yet" flagged four historical changelogs whose **correction notes quote it**, and "fixing" those would have overwritten the notes that exist because this kept going wrong. **No migration; tooling only.** ✅ 1,528 tests, 0 failures under two partitionings. |
| v3.21.3 | 08-20-26 | `d2d871e` | **"Log in as" now bypasses the forced password change as well as 2FA**, reported by Mason. `Enforce2FAMiddleware` exempted impersonation sessions and `ForcePasswordChangeMiddleware` did not, so logging in as a user with `force_password_change` set dropped the admin on a change-password screen for an account whose password he does not know — unable to proceed, unable to help. ⚠️ Setting one would be worse: it locks the user out and hands the admin a working credential, so the bypass walks PAST the requirement and leaves the flag set (asserted, since a bypass that quietly resolved it would look identical from the admin's side). **Two decisions about one session flag lived in two files and only one was written down** — ninth instance of that shape — so the response is new `src/impersonation.py` holding one `is_impersonating()` plus the policy, and a test that fails the build on a fourth raw read of the key. ⚠️ **Deliberately NOT bypassed: quarantine, emergency lockdown, maintenance mode.** Those are not setup steps someone failed to finish, they are decisions made about an account or the site during a problem — **a bypass that disables the controls you reach for in an incident works against you exactly when it matters** — and a structural test keeps that a deliberate choice rather than a consistency tidy-up. Onboarding needed nothing: it is only forced at login and impersonation calls `login()` directly. **No migration.** ✅ 1,525 tests, 0 failures under two partitionings; negative control fails exactly one test. |
| v3.21.2 | 08-20-26 | `d2d871e` | 🔴 **The modal component broke every submit button inside it — my regression from v3.21.0.** Extracting the modal footer into `components/modal_close.html` renders it AFTER the caller's `</form>`, and **a `<button type="submit">` outside its form submits nothing** — no error, no request, no console line. Add Task, Add Meeting and Restrict a Page all silently stopped working. Fixed with the HTML `form` attribute (`form_id` param + an id on each form). ⚠️ **Nothing caught it because the defect is not in any file** — the template reads correctly, `check` was silent, and `test_modal_component` was green because opens and closes were balanced. It exists only in the relationship between two elements of the RENDERED page. The new guard parses the rendered dashboard and requires every submit button to sit inside a form or name one that exists, with two controls (a hand-built detector check, since a page with no submit buttons passes trivially; and an assertion the footers still render at all). **A scanner approximates; a request does not** — the same sentence I wrote in v3.20.0 and then violated two releases later. **No migration.** ✅ 1,516 tests, 0 failures under two partitionings; negative control fails exactly one test. |
| v3.21.1 | 08-20-26 | `d2d871e` | 🔴 **`NoReverseMatch` on the education dashboard**, reported by Mason. `ParliamentUser.user_id` is a CharField pk: brothers carry a roll number that LOOKS numeric, but **a pledge carries `P-C7JKZY`** until initiation — and three routes declared `<int:…>` for a member id. `education_pledge_detail` used `{% url %}` so it 500'd loudly; `education_toggle_completion` (pre-existing) builds its path in JavaScript so the same defect **404'd quietly and had presumably never worked for a real pledge**; `get_member_adjustments` in service hours is a third, outside education entirely. ⚠️ **The tests were green throughout** because the education fixture used numeric pledge ids under a comment I wrote claiming real ids were numeric — exactly backwards, and the reason a 500 shipped past 119 passing tests. **A fixture that is easier than production tests something else.** Fixture now uses `P-` ids; reverting the converters gives **34 failures**. New `src/test_user_pk_routes.py` derives the population — every kwarg any view uses as a ParliamentUser pk, then any URL capturing one as `<int:>` — and pins the fixture, since that assertion is what keeps the `<str:>` routes load-bearing. **No migration.** ✅ 1,513 tests, 0 failures under two partitionings. |
| v3.21.0 | 08-20-26 | `d2d871e` | Ideas #6–#13, closing that list bar the two filed with caveats. ⚠️ **#9 could not be built as proposed** — `PledgeQuizAnswer` stored free text and nothing recorded whether an answer was right, so "which question did everyone get wrong" was not a question the data could answer; rather than ship a substitute that looked like the feature, v3.21.0 adds `is_correct` (nullable — unmarked ≠ wrong) plus Right/Wrong/Clear on the grading page, and every breakdown row reports how many are still unmarked. **Visibility is a model field, not a feature flag**, because Python flag reads fail OPEN and a gate on who sees the class's results is the wrong thing to be wrong about in that direction; one context builder serves both audiences so they cannot be told different numbers. **#6** a pledge can audit his own attendance (if you score someone he must be able to check it). **#7** absence requests — a new model, NOT `AttendanceExcuse`, which hangs off `Event` and is read by officers; approving writes `excused`, denying writes nothing, and past meetings are refused because that is a dispute about a record, not a request. **#8** duplicate a task — always as a draft, due date deliberately not copied. **#10** shared modal component + a balance test; **#11** empty states; **#12** one status vocabulary; **#13** mobile, incl. a sticky task column on the per-pledge grid. ⚠️ Three existing guards caught me — two multi-line `{# #}` comments and `test_hardcoded_urls` on JS that string-built a URL; fixed with a `data-mark-url` rendered by `{% url %}` rather than a suppression. **Migration `0019`, additive.** ✅ 1,509 tests, 0 failures under two partitionings. |
| v3.20.2 | 08-20-26 | `d2d871e` | The next three off the 08-19 ideas list, in that file's recommended order. **Overdue is visible** — `due_date` had existed since the model was written and was surfaced nowhere, so a task three weeks late rendered identically to one due tomorrow; new `is_overdue_for(completion)`, which takes the completion because **overdue is a property of a (task, pledge) pair, never of a task alone** (and `waived` counts as done — a chair decided he need not do it). Count in the My Tasks header, row tinted, chip reading "Past due — was Aug 4". **Bulk attendance** — Present/Absent/Clear above the roster, because real attendance is "everyone came except two"; client-side only, so nothing is written until Save and **no endpoint exists that can bulk-write a roster** (asserted, so a future one gets its own authz review). **A page per pledge** — the grid answers "who has not done task 4" and is useless for "how is Jack doing", the question before a progress conversation or an initiation vote; read-only so marking stays in one place, and tasks assigned to other pledges are excluded rather than greyed out because counting them would misreport his progress. ⚠️ v3.16.3's `test_template_comments` caught two more multi-line `{# #}` comments I wrote — third time in one day, cost nothing each time. **No migration.** ✅ 1,477 tests, 0 failures under two partitionings. |
| v3.20.1 | 08-20-26 | `d2d871e` | The two items Mason picked off the 08-19 ideas list, both responses to v3.20.0 findings. **`Parliament.post()` in `base.html`** — one place knows the CSRF token, and a non-2xx raises and is shown as a toast instead of being logged to a console nobody reads. That silence, not the 403, is what let every control on the education dashboard stay broken for months. Converted the two provably-broken pages (education dashboard, CSP violations); the other 37 hand-written `X-CSRFToken` templates are left alone deliberately, with `src/test_fetch_error_visibility.py` as a **ratchet** — twelve swallowing handlers listed by file and line, the number may only go down. **Meeting editing** — v3.20.0 shipped create and delete and no edit, so correcting a mistyped time meant deleting the meeting, and deletion cascades to attendance: a typo destroyed the record of who turned up. Editing keeps the pk and the same `Event`, so attendance survives; delete moved onto the edit page next to a warning that now has a safe alternative to point at. Form fields and parsing are shared by the Add modal and the edit page (`_education_meeting_fields.html` + `_apply_meeting_fields`) because two copies drift and the symptom is a field that silently does nothing. ⚠️ **Five self-references in one day and the fifth broke the site:** the helper's own comment named the content block, and **Django parses tags inside JS comments** — `'block' tag with name 'content' appears more than once`, every page 500ing. Describe the construct, never spell it. v3.16.3's `test_template_comments` then caught the follow-on multi-line `{# #}` comments unaided. **No migration.** ✅ 1,457 tests, 0 failures under two partitionings. |
| v3.20.0 | 08-20-26 | `d2d871e` | Pledge education feature batch, requested by Mason. 🔴 **Every interactive control on the education dashboard was a 403** — the page read the CSRF token from `document.cookie` and `CSRF_COOKIE_HTTPONLY = True`, so the token was permanently `''`: Delete Task, the completion grid, the publish toggle and both restriction endpoints have never worked from a browser, silently, because each handler ends in `console.error`. Same read in `admin_v2/csp_violations.html` (Dismiss also dead) and in `preferences.html` (worked only via its fallback, under a comment claiming the opposite). **`base.html` had already solved this with a `<meta name="csrf-token">` tag and said why in a comment** — ninth instance of "the helper existed and this page was outside it"; its own dead cookie fallback removed too, since a dead fallback reads as an endorsement. New `src/test_csrf_token_source.py` enumerates every template. 🟡 The Add Task modal had no max height and ran off the viewport with no way to scroll to its submit button; fixed on all three modals. 🔴 **The quiz grading page had never rendered** — `quiz_submissions.html` used `committee.committee_code` in four `{% url %}` tags and `Committee` has no such attribute, so every one reversed as `''` and raised `NoReverseMatch`. **That is also why finding 2 survived: the page whose buttons were broken could not be opened.** v3.16.3's template URL scanner checks url NAMES, and this was a bad ARGUMENT — fixed with tests that render the page rather than a deeper scanner. 🟠 **Both grading buttons did the same thing, and the wrong one** — the view ignored `set_status` and cycled, so from `pending` *Mark Incomplete* marked the pledge **passed**. 🟡 **`Committee.is_chair()` N+1** (4× per page, reported from prod dev mode) memoised on the USER, not the committee — a committee instance can be cached and a stale memo there is a permissions bug. **Features:** optional `max_score` on a task + per-pledge `score` (informational, never decides pass/fail; `0` is a real score; an absent score field leaves an existing mark alone); `EducationMeeting` as an `Event` sidecar like `RecruitmentEvent` — chapter-visible calendar entry, homework linked to real tasks, attendance points; and `EducationMeetingAttendance` as **its own table** so "pledges only" is true by construction rather than by 49 `Attendance` call sites remembering. Plus the off-centre My Tasks checkbox (an emoji at `text-2xl` beside 16px text → inline SVG) and per-type/per-status text saying what each task entails. **Migration `0018` — additive only.** 🟡 The meeting form's homework picker was a `<select multiple>` — a second pick needs ctrl/cmd-click and a plain click silently deselects everything, so the likely outcome was assigning one task when you meant three; now a checkbox list that says what each task IS (type, due date, required, scored out of N) and explains the empty state, since homework links to tasks that must already exist. **Audit of the surrounding code afterwards found three more, two of them introduced by the scoring change itself:** 🟡 `score_display` reads `completion.task` and neither page joined it — an N+1 on both pages scoring was built for (grading 44→32 queries, My Tasks 41→30); 🟡 a chair adding a question to a quiz reopened it for everyone who had sat it, leaving the OLD mark attached to the NEW answers — the score is now cleared with the status, since a stale grade is worse than none; 🟡 "N pledges marked" counted rows rather than marks, so a chair who opened the attendance form and saved without marking anyone saw the full roster reported as marked. ✅ 1,436 tests, 0 failures under two partitionings. |
| v3.19.11 | 08-20-26 | `421d429` | 08-19 auto-run fixes, all descending from v3.19.10's `get_instance()` change. 🟡 **`LandingPageContent.get_instance()` was the same `get_or_create` on the PUBLIC anonymous landing page** — measured: one `INSERT` on the first `GET /`, then one uncached SELECT forever. v3.19.10 fixed the model it was looking at and the population was never enumerated (eighth instance of that shape, and the first where what was left outside was another model). New `SingletonRow` mixin + `test_singleton_rows.py`, which walks `apps.get_models()` so the next singleton is covered by a test written today. 🟡 **v3.19.10 CREATED a 500 on the emergency-lockdown console** — once `get_instance()` stops creating the row it can return an unsaved instance, and `save(update_fields=[…])` on one raises `DatabaseError: Save with update_fields did not affect any rows.`; `manage_lockdown`'s "update whitelist" and "update message" both use it, i.e. the two actions you take during the fresh-install and restore situations where the row is absent. Guarded on the mixin, not at the call sites. 🟠 **Django 5.2.16 → 5.2.17** (PYSEC-2026-3717 / CVE-2026-15830, GeoDjango WKT/WKB unbounded recursion) — **not reachable** (`contrib.gis` is not installed), bumped because CI's pip-audit step and v3.19.10's two-day-old pre-push gate would both have blocked this very push. **No migration; `pip install -r requirements.txt` IS required.** 🟡 **The bandit suppressions, and this batch's own first pass got them wrong** — it called two stale; stripping each one and re-scanning says **25 of 26 are load-bearing**, and the tidy it proposed would have **reddened CI** (naming the ids on a `mark_safe` line leaves B308 reported — the other four sites were green only because prose tokens accidentally made them blanket). The one real redundancy was the comment written to explain a suppression, which bandit read as one. All 26 rewritten with the justification behind a second `#`; new `src/test_nosec_hygiene.py`; `Test in comment` warnings ~200 → 0. ✅ 1,372 tests, 0 failures under two partitionings, on 5.2.17; 13 of 19 new tests verified failing against `a168726`. |
| v3.22.0 | 08-23-26 ‡ | `ea0dd36` | 🟡 **`/my-attendance/` — a 224-line personal attendance dashboard — was linked from NOWHERE**; typing the URL was the only way in. Third instance of that shape on record and the first found deliberately. **A feature nobody can reach is indistinguishable from one that was never built, and costs more.** Now linked from both home layouts and the My Excuses header — ⚠️ deliberately NOT a nav item, because `UserPreferencesForm.clean()` caps a member at 9 nav entries and a new pref would either reproduce the bug (default False) or reject a config he never changed (default True). New `src/test_reachable_pages.py` closes the direction nothing checked: `test_hardcoded_urls` catches a link to nothing, this catches nothing linking to a page. `KNOWN_ORPHANS` is a RATCHET and may only shrink. Also rewrote `AI/Parliament-Roadmap.md`, which claimed *"Current Version: 2.28.1"* against a v3.21.7 app — ⚠️ **its first draft listed bulk member CSV import as unbuilt on a loose grep and it exists**; a roadmap written from a grep needs the grep checked. **No migration.** ✅ 1,606 tests. |
| v3.23.0 | 08-23-26 ‡ | `ea0dd36` | ⚠️ **`user_id` IS A SURROGATE KEY AND NEVER CHANGES AFTER CREATION — standing design rule.** Initiation had been *changing the primary key*, of which **150 FK columns hold a copy of the string**, in ~190 lines of raw SQL walking `information_schema` — which is PostgreSQL-only, so **the most dangerous operation in the app returned HTTP 500 against the SQLite test database and no test could ever execute it.** None of it was necessary: `role_number` had held the roll number correctly the whole time. Initiation is now three lines. New `generate_member_uid()` (`P-` + 6 chars from an alphabet with one of each confusable pair dropped, because these ids are read aloud); `src/test_user_id_is_permanent.py` fails the build if anything outside creation writes the key. 🟡 **"Remember this device" had NEVER worked for a pledge** — `int('P-C7JKZY')` raises into a swallowing `except`, so every pledge was asked for a code on every login. ⚠️ **Migration `0021` — DATA BACKFILL, read its output at deploy**: fills blanks only, skips pledges, and **REFUSES rather than colliding**, because a wrong roll number is worse than a missing one. Plus `0022` (help text). ✅ 1,620 tests. |
| v3.24.0 | 08-23-26 ‡ | `ea0dd36` | ⚠️ **THE `/admin/` "MIGRATE USER ID" BUTTON IS DELETED — DO NOT RE-ADD IT IN ANY FORM.** It rendered on **every row of the member list** and did exactly what v3.23.0 had just abolished. Reproduced end to end as an admin: the pk moved, the old row was deleted, and the member's `TwoFactorRequirement` row was **silently destroyed** — `getattr()` on a reverse OneToOne returns the object, not a manager, so `.all().update(…)` raised `AttributeError` into `except Exception: pass` and the delete CASCADEd. A **silent security downgrade**, plus 21 of 45 fields dropped and no CASCADE check. ⚠️ **v3.23.0's own guard could not see it: a regex matching attribute assignment, against a constructor kwarg. A GUARD WRITTEN AGAINST ONE SYNTAX IS A GUARD AGAINST ONE SYNTAX** — now an AST walk with four detectors, keyed on `(file, function)` because a file-level exemption would have re-opened the hole. 🟠 `/my-attendance/` cost **349 queries** at 120 events with the one-click "All time" filter, harmless for years because nothing linked to it and **v3.22.0 had put it on every member's home page the day before** — *promoting an unreachable page is a performance change*. 🟡 `_parse_remember_cookie` left outside v3.23.0's own fix; 🟡 three home badges still printing the pk; 🟡 a backfill assertion that could not fail. **No migration.** ✅ 1,633 tests. |
| v3.25.0 | 08-23-26 ‡ | `ea0dd36` | 08-23 auto-run fixes, in two passes. 🟠 **`test_url_smoke.py`'s N+1 sweep had been blind to every attendance page since it was written** — its fixture creates six events, all at `now + timedelta(...)`, and every attendance page filters `date_time__lt=now`, so a per-row query fired zero times and repeated zero times. ⚠️ **A FIXTURE CAN SATISFY "THE MODEL IS REPRESENTED" AND STILL SIT ON THE WRONG SIDE OF THE ONE FILTER THE PAGES APPLY** — fourth variant of that file's one lesson and the first to pass the other three checks. Same 216 pages, same detector, only the fixture changed: 0 offenders → 3. 🟠 That surfaced **`/officers/attendance/` at 271 queries** — the template renders its 20 past events twice (desktop + mobile) and each row called a six-query method, so exactly 40 calls → 240 queries **every time, bounded by the `[:20]` cap**. ⚠️ **A bounded cost is not a small cost, and a flat line is not evidence of health.** Now **33, flat**; `.order_by()` on the new aggregate is load-bearing (v3.18.6's GROUP BY trap) and `unmarked` counts every row because `'late'` is in no bucket. 🟡 **Three search boxes could not find a member by roll number** since v3.23.0 — and would have kept working on today's roster and failed only for members initiated from now on. **Second pass:** `/my-attendance/` measured (`BUDGET = 34`) and folded into the budget suite with its ratchet re-keyed on `QueryBudgetMixin` across every module; **`make_event`/`manage_event` deleted** (229 lines of a real-looking page whose view passed `{}`); a fifth raw-SQL detector on the key guard. **No migration.** ✅ 1,645 tests, two orderings. |
| v3.25.1 | 08-24-26 ‡ | `7296056` | See `changelogs/v3.25.1.md`. |
| v3.25.2 | 08-25-26 § | `13240de` | See `changelogs/v3.25.2.md`. |
| v3.25.3 | 08-25-26 § | `17b3d64` | See `changelogs/v3.25.3.md`. |
| v3.26.0 | 08-25-26 § | `17b3d64` | See `changelogs/v3.26.0.md`. |
| v3.26.1 | 08-25-26 § | `17b3d64` | See `changelogs/v3.26.1.md`. |
| v3.26.2 | 08-25-26 § | `fcdceb9` | See `changelogs/v3.26.2.md`. |
| v3.26.3 | 08-25-26 § | `fcdceb9` | See `changelogs/v3.26.3.md`. |
| v3.26.4 | 08-25-26 § | `9b40a83` | See `changelogs/v3.26.4.md`. |
| v3.26.5 | 08-25-26 § | `9b40a83` | See `changelogs/v3.26.5.md`. |
| v3.26.6 | 08-25-26 § | `c3f31b5` | See `changelogs/v3.26.6.md`. |
| v3.27.0 | 08-30-26 § | `d4495be` | See `changelogs/v3.27.0.md`. Code landed 08-28-26 in `b38b159`; stamped to `d4495be` (the commit that added this changelog file) 08-31-26 to match `git log --diff-filter=A` and clear `src.W003`. |
| v3.28.0 | 08-30-26 § | `d4495be` | See `changelogs/v3.28.0.md`. Code landed 08-29-26 in `44ac560`; stamped to `d4495be` 08-31-26, same reason as v3.27.0 above. |
| v3.28.1 | 08-30-26 § | `d4495be` | See `changelogs/v3.28.1.md`. Code landed 08-29-26 in `c6b5d93`; stamped to `d4495be` 08-31-26, same reason as v3.27.0 above. |
| v3.28.2 | 08-30-26 § | `d4495be` | See `changelogs/v3.28.2.md`. |
| v3.28.3 | 09-01-26 § | `d6d4de2` | See `changelogs/v3.28.3.md`. |
| v3.28.4 | 09-01-26 § | `34952f0` | See `changelogs/v3.28.4.md`. |
| v3.28.5 | 09-02-26 § | `68f4a5f` | See `changelogs/v3.28.5.md`. |
| v3.28.6 | 09-02-26 § | `68f4a5f` | See `changelogs/v3.28.6.md`. |
| v3.28.7 | 09-02-26 § | `68f4a5f` | See `changelogs/v3.28.7.md`. |
| v3.28.8 | 09-02-26 § | `68f4a5f` | See `changelogs/v3.28.8.md`. **⚠️ Superseded same day by v3.28.9** (uncommitted) — the feature this row's migration built was named under a wording mistake in the original request ("accommodation" instead of "commendation") and was also missing its one required field; v3.28.9 renames `KaiAccommodationRequest` → `KaiCommendation` throughout and adds it. This row still describes what commit `68f4a5f` actually contains — the rename hasn't been committed, so there's no new commit to point this row at yet. |
| v3.28.9 | 09-02-26 § | `ef21819` | See `changelogs/v3.28.9.md`. |
| v3.29.0 | 09-02-26 § | `c72b273` | See `changelogs/v3.29.0.md`. |
| v3.29.1 | 09-02-26 § | `c72b273` | See `changelogs/v3.29.1.md`. |
| v3.29.2 | 09-03-26 § | `4afc446` | See `changelogs/v3.29.2.md`. |
| v3.29.3 | 09-03-26 § | `4afc446` | See `changelogs/v3.29.3.md`. |
| v3.29.4 | 09-03-26 § | `ca6ffdb` | See `changelogs/v3.29.4.md`. |
| v3.29.5 | 09-03-26 § | `5a586a6` | See `changelogs/v3.29.5.md`. |
| v3.29.6 | 09-03-26 § | `5a586a6` | See `changelogs/v3.29.6.md`. |
| v3.29.7 | 09-03-26 § | `4dea670` | See `changelogs/v3.29.7.md`. |
| v3.29.8 | 09-03-26 § | `b720fa0` | See `changelogs/v3.29.8.md`. |
| v3.29.9 | 09-03-26 § | `b720fa0` | See `changelogs/v3.29.9.md`. |
| v3.29.10 | ≤ 09-10-26 (ancestry) | `c5df9f3` | See `changelogs/v3.29.10.md`. Row added 09-14-26 — this release had no changelog file, and therefore no ledger row, until tonight; see that file's header for why. Deploy date isn't independently confirmed the way the § rows are — it's derived from `git merge-base --is-ancestor c5df9f3 aeadea3` (the v3.29.33 commit, confirmed deployed 09-10-26), which proves this commit shipped in that deploy or an earlier one, not which one. |
| v3.29.11 | ≤ 09-10-26 (ancestry) | `c4d55a8` | See `changelogs/v3.29.11.md`. Row added 09-14-26, same circumstances as v3.29.10 above — `git merge-base --is-ancestor c4d55a8 aeadea3` confirms it shipped by 09-10-26, not on which date. |
| v3.29.12 | 09-05-26 § | `f4a7298` | See `changelogs/v3.29.12.md`. |
| v3.29.13 | 09-06-26 § | `9adada2` | See `changelogs/v3.29.13.md`. |
| v3.29.14 | 09-06-26 § | `15f2d93` | See `changelogs/v3.29.14.md`. |
| v3.29.15 | 09-06-26 § | `15f2d93` | See `changelogs/v3.29.15.md`. |
| v3.29.16 | 09-06-26 § | `51ff522` | See `changelogs/v3.29.16.md`. |
| v3.29.17 | 09-07-26 § | `873c325` | See `changelogs/v3.29.17.md`. |
| v3.29.18 | 09-07-26 § | `873c325` | See `changelogs/v3.29.18.md`. |
| v3.29.19 | 09-07-26 § | `873c325` | See `changelogs/v3.29.19.md`. |
| v3.29.20 | 09-07-26 § | `d8c9c89` | See `changelogs/v3.29.20.md`. |
| v3.29.21 | 09-07-26 § | `d8c9c89` | See `changelogs/v3.29.21.md`. |
| v3.29.22 | 09-07-26 § | `d8c9c89` | See `changelogs/v3.29.22.md`. |
| v3.29.23 | 09-07-26 § | `afc10d3` | See `changelogs/v3.29.23.md`. |
| v3.29.24 | 09-08-26 § | `1def1fb` | See `changelogs/v3.29.24.md`. |
| v3.29.25 | 09-08-26 § | `a042754` | See `changelogs/v3.29.25.md`. |
| v3.29.26 | 09-08-26 § | `a99596d` | See `changelogs/v3.29.26.md`. |
| v3.29.27 | 09-08-26 § | `7263a91` | See `changelogs/v3.29.27.md`. |
| v3.29.28 | 09-08-26 § | `79bdd96` | See `changelogs/v3.29.28.md`. |
| v3.29.33 | 09-09-26 § | `aeadea3` | See `changelogs/v3.29.33.md`. |
| v3.29.34 | 09-14-26 ¶ | `47b0d86` | See `changelogs/v3.29.34.md`. |
| v3.29.35 | 09-14-26 ¶ | `47b0d86` | See `changelogs/v3.29.35.md`. |
| v3.30.0 | 09-14-26 ¶ | `47b0d86` | See `changelogs/v3.30.0.md`. |
| v3.31.0 | 09-15-26 ¶ | `c912791` | See `changelogs/v3.31.0.md`. |
| v3.31.1 | 09-15-26 ¶ | `daf8dd4` | See `changelogs/v3.31.1.md`. |
| v3.31.2 | 09-15-26 ¶ | `daf8dd4` | See `changelogs/v3.31.2.md`. |
| v3.31.3 | 09-15-26 ¶ | `daf8dd4` | See `changelogs/v3.31.3.md`. |
| v3.31.4 | 09-15-26 ¶ | `5fdc06b` | See `changelogs/v3.31.4.md`. |
| v3.31.5 | 09-15-26 ¶ | `5fdc06b` | See `changelogs/v3.31.5.md`. |
| v3.31.6 | 09-15-26 ¶ | `0eb8a29` | See `changelogs/v3.31.6.md`. |
| v3.31.7 | 09-15-26 ¶ | `0eb8a29` | See `changelogs/v3.31.7.md`. |
| v3.32.0 | 09-15-26 ¶ | `0eb8a29` | See `changelogs/v3.32.0.md`. **⚠️ Read `changelogs/v3.32.0.md`'s deploy note before assuming this is fully settled: it warns that any officer without an explicit `EducationMemberPermission` grant loses education-dashboard access the moment this is live. Confirming the code shipped is not the same question as confirming officers were granted access before anyone noticed being locked out — that second thing is worth a direct check with Mason, not an inference from this row.** |
| v3.33.0 | live by 10-19-26 ‡ | `c5dc5dd` | See `changelogs/v3.33.0.md`. |
| v3.34.0 | live by 10-19-26 ‡ | `3ec50ba` | See `changelogs/v3.34.0.md`. |
| v3.34.1 | live by 10-19-26 ‡ | `d0b7a98` | See `changelogs/v3.34.1.md`. |
| v3.35.0 | live by 10-19-26 ‡ | `36d2348` | See `changelogs/v3.35.0.md`. |
| v3.35.1 | 09-27-26 | `314b118` | See `changelogs/v3.35.1.md`. |
| v3.35.2 | live by 10-19-26 ‡ | `62afafb`, `8be207d` | See `changelogs/v3.35.2.md`. |
| v3.35.3 | live by 10-19-26 ‡ | `b500a90`, `801b36b`, `65f9752`, `990e79f` | See `changelogs/v3.35.3.md`. |
| v3.36.0 | live by 10-19-26 ‡ | `7230b8b` | See `changelogs/v3.36.0.md`. |
| v3.37.0 | live by 10-19-26 ‡ | `e10b044`, `77a8182`, `1e2a443` | See `changelogs/v3.37.0.md`. |
| v3.37.1 | live by 10-19-26 ‡ | `b685bc7` | See `changelogs/v3.37.1.md`. |
| v3.38.0 | live by 10-19-26 ‡ | `4100131` | See `changelogs/v3.38.0.md`. |
| v3.38.1 | live by 10-19-26 ‡ | `7ea9605` | See `changelogs/v3.38.1.md`. |
| v3.38.2 | live by 10-19-26 ‡ | `736c335` | See `changelogs/v3.38.2.md`. |
| v3.39.0 | live by 10-19-26 ‡ | `7d20cb2` | See `changelogs/v3.39.0.md`. |
| v3.40.0 | live by 10-19-26 ‡ | `7976b7d` | See `changelogs/v3.40.0.md`. |
| v3.39.1 | live by 10-19-26 ‡ | `d7d840a` | See `changelogs/v3.39.1.md`. |
| v3.41.0 | live by 10-19-26 ‡ | `d497dd8` | See `changelogs/v3.41.0.md`. |
| v3.41.1 | live by 10-19-26 ‡ | `20dbd8a` | See `changelogs/v3.41.1.md`. |
| v3.41.3 | live by 10-19-26 ‡ | `4f5716c` | See `changelogs/v3.41.3.md`. |
| v3.41.2 | live by 10-19-26 ‡ | `08da9f1` | See `changelogs/v3.41.2.md`. |
| v3.41.4 | live by 10-19-26 ‡ | `08da9f1` | See `changelogs/v3.41.4.md`. |
| v3.41.5 | live by 10-19-26 ‡ | `08da9f1` | See `changelogs/v3.41.5.md`. |
| v3.42.0 | live by 10-19-26 ‡ | `ab9992f` | See `changelogs/v3.42.0.md`. |
| v3.42.1 | live by 10-19-26 ‡ | `b8aae7e` | See `changelogs/v3.42.1.md`. |
| v3.42.2 | live by 10-19-26 ‡ | `b8aae7e` | See `changelogs/v3.42.2.md`. |
| v3.43.0 | live by 10-19-26 ‡ | `febb066` | See `changelogs/v3.43.0.md`. |
| v3.44.0 | live by 10-19-26 ‡ | `febb066` | See `changelogs/v3.44.0.md`. |
| v3.44.1 | live by 10-19-26 ‡ | `65f7ee6` | See `changelogs/v3.44.1.md`. |
| v3.44.2 | live by 10-19-26 ‡ | `2830013` | See `changelogs/v3.44.2.md`. |
| v3.44.3 | live by 10-19-26 ‡ | `6848a63` | See `changelogs/v3.44.3.md`. |
| v3.44.4 | live by 10-19-26 ‡ | `868e2be` | See `changelogs/v3.44.4.md`. |
| v3.44.6 | live by 10-19-26 ‡ | `38246a7` | See `changelogs/v3.44.6.md`. |
| v3.44.7 | live by 10-19-26 ‡ | `5623e11`, `ac9ebaf` | See `changelogs/v3.44.7.md`. |
| v3.44.5 | live by 10-19-26 ‡ | `d6d19d5` | See `changelogs/v3.44.5.md`. |
| v3.44.8 | live by 10-19-26 ‡ | `8220f69` | See `changelogs/v3.44.8.md`. |
| v3.44.9 | live by 10-19-26 ‡ | `87318ce` | See `changelogs/v3.44.9.md`. |
| v3.45.3 | live by 10-19-26 ‡ | `1b1ff46` | See `changelogs/v3.45.3.md`. |
| v3.45.4 | live by 10-19-26 ‡ | `3e03e88` | See `changelogs/v3.45.4.md`. |
| v3.45.5 | live by 10-19-26 ‡ | `441b3e5` | See `changelogs/v3.45.5.md`. |
| v3.45.6 | live by 10-19-26 ‡ | `1f80ad5` | See `changelogs/v3.45.6.md`. |
| v3.45.7 | live by 10-19-26 ‡ | `2660ab9` | See `changelogs/v3.45.7.md`. |
| v3.46.0 | live by 10-19-26 ‡ | `b7dd062` | See `changelogs/v3.46.0.md`. |
| v3.47.0 | live by 10-19-26 ‡ | `2f48848` | See `changelogs/v3.47.0.md`. |
| v3.48.0 | live by 10-19-26 ‡ | `18d2486` | See `changelogs/v3.48.0.md`. |
| v3.48.1 | live by 10-19-26 ‡ | `d811fb6` | See `changelogs/v3.48.1.md`. |
| v3.49.0 | live by 10-19-26 ‡ | `d811fb6` | See `changelogs/v3.49.0.md`. |
| v3.45.1 | live by 10-19-26 ‡ | `5bd3791` | See `changelogs/v3.45.1.md`. |
| v3.45.2 | live by 10-19-26 ‡ | `5bd3791` | See `changelogs/v3.45.2.md`. |
| v3.50.0 | live by 10-19-26 ‡ | `5bd3791` | See `changelogs/v3.50.0.md`. |
| v3.46.1 | live by 10-19-26 ‡ | `3748430` | See `changelogs/v3.46.1.md`. |
| v3.46.2 | live by 10-19-26 ‡ | `3748430` | See `changelogs/v3.46.2.md`. |
| v3.50.1 | live by 10-19-26 ‡ | `3748430` | See `changelogs/v3.50.1.md`. |
| v3.50.2 | live by 10-19-26 ‡ | `6f51f2a` | See `changelogs/v3.50.2.md`. |
| v3.50.3 | n/a — tests only | `f006b53` | See `changelogs/v3.50.3.md`. |
| v3.51.0 | *not deployed* | `7613240` | See `changelogs/v3.51.0.md`. |
| v3.51.1 | *not deployed* | `c29b7a0` | See `changelogs/v3.51.1.md`. |
| v3.51.2 | *not deployed* | `c4946ad` | See `changelogs/v3.51.2.md`. |
| v3.51.3 | *not deployed* | `3196aa1` | See `changelogs/v3.51.3.md`. |
| v3.51.4 | *not deployed* | `095136a` | See `changelogs/v3.51.4.md`. |
| v3.51.5 | *not deployed* | `cbcecb2` | See `changelogs/v3.51.5.md`. |
| v3.51.6 | *not deployed* | `c973c85` | See `changelogs/v3.51.6.md`. |
| v3.51.7 | *not deployed* | `d16202f` | See `changelogs/v3.51.7.md`. |
| v3.51.8 | *not deployed* | `504e84b` | See `changelogs/v3.51.8.md`. |
| v3.51.9 | *not deployed* | `bea4dec` | See `changelogs/v3.51.9.md`. |
| v3.51.10 | *not deployed* | `453bdf6` | See `changelogs/v3.51.10.md`. |
| v4.0.0 | *not deployed* | `0493881` | See `changelogs/v4.0.0.md`. |
| v4.1.0 | *not deployed* | `0493881` | See `changelogs/v4.1.0.md`. |
| v4.1.1 | *not deployed* | `0493881` | See `changelogs/v4.1.1.md`. |
| v4.2.0 | *not deployed* | `0493881` | See `changelogs/v4.2.0.md`. |
| v4.3.0 | *not deployed* | `0493881` | See `changelogs/v4.3.0.md`. |
| v4.4.0 | *not deployed* | `d912f18` | See `changelogs/v4.4.0.md`. |
| v4.4.1 | *not deployed* | `5334960` | See `changelogs/v4.4.1.md`. |
| v4.4.2 | *not deployed* | `b04cae8` | See `changelogs/v4.4.2.md`. |
| v4.4.3 | live by 11-04-26 | `1a24464` | See `changelogs/v4.4.3.md`. Not confirmed on its own: it went out with the v4.4.4 deploy, which contains it. |
| v4.4.4 | 11-04-26 | `6023348` | See `changelogs/v4.4.4.md`. Deploy confirmed by Mason 11-05-26, through the site map fixes in `af36656` (collectstatic and `seed_feature_flags` run). |
| v4.4.5 | *not deployed* | `b08595d` | See `changelogs/v4.4.5.md`. |
| v4.4.6 | *not deployed* | `5036872` | See `changelogs/v4.4.6.md`. |
| v4.4.7 | *not deployed* | `2261932` | See `changelogs/v4.4.7.md`. |
| v4.4.8 | *not deployed* | `a7ceeff` | See `changelogs/v4.4.8.md`. |
| v4.4.9 | *not deployed* | `e9f79bd` | See `changelogs/v4.4.9.md`. |
| v4.4.10 | *not deployed* | `6af4141` | See `changelogs/v4.4.10.md`. |
| v4.4.11 | *not deployed* | `c5df5d9` | See `changelogs/v4.4.11.md`. |
| v4.4.12 | *not deployed* | `58f9cc4` | See `changelogs/v4.4.12.md`. |
| v4.4.13 | *not deployed* | `2920a25` | See `changelogs/v4.4.13.md`. |
| v4.4.14 | *not deployed* | `c3ef23f` | See `changelogs/v4.4.14.md`. |
| v4.4.15 | *not deployed* | `1b82795` | See `changelogs/v4.4.15.md`. |
| v4.4.16 | *not deployed* | `c5e2607` | See `changelogs/v4.4.16.md`. |
| v4.4.17 | *not deployed* | `f3b1a9a` | See `changelogs/v4.4.17.md`. |
| v4.4.18 | *not deployed* | `64ea750` | See `changelogs/v4.4.18.md`. |

> **‡ 10-19-26 — Mason: "All deployments are live on prod."** Every row marked ‡
> had been left *not deployed* while it shipped. He deploys as he goes; the exact
> deploy dates weren't recorded, so the column says "live by" the day he
> confirmed it rather than inventing dates.

> **⚠️ 09-02-26 — code for the whole backlog above (v3.25.2 through
> v3.28.8) was restarted into prod the same day, and Mason confirmed
> intent to deploy all of it. Left as `*not deployed*` here anyway,
> because the restart immediately produced a live error —
> `column src_kaiformfield.form_type does not exist` on `/kai/` — which
> is v3.28.8's own migration (`0029`), meaning `manage.py migrate` did
> not complete against this code before or during the restart. Since
> migrations apply sequentially, that calls the whole backlog's DB state
> into question, not just v3.28.8's. See `changelogs/v3.28.8.md`'s
> deploy note. Update these rows to real dates only after Mason confirms
> `manage.py migrate` has run clean and `/kai/` loads.**
>
> **⚠️ 09-02-26, later the same day — v3.28.8's feature was renamed,
> uncommitted, in v3.28.9.** Mason clarified the request behind v3.28.8
> was a wording mistake: he meant "commendation," not "accommodation."
> `v3.28.9.md` documents the full rename and adds the field the original
> was missing. **v3.28.9 has no row of its own above because it isn't
> committed yet** — `68f4a5f` (v3.28.8's commit) is still what's live in
> the working tree's git history, still under the old name, and is not
> being amended. Don't mark v3.28.8 "Deployed" once migrate is confirmed
> without checking whether v3.28.9 has been committed and deployed
> instead by then — deploying `68f4a5f`'s migration as-is ships the
> feature under the wrong name with no way to select a commendation's
> subject.
>
> **⚠️ 09-02-26, still later the same day — the first cut of that rename
> was itself unsafe, and the DuplicateColumn error above is why.** It
> rewrote `0029_kai_accommodations.py` in place under a new name, on the
> assumption that `0029` had never really applied anywhere — wrong,
> since Mason's `migrate` run hit `column "form_type" ... already
> exists`. **Fixed**: `0029_kai_accommodations.py` is restored to its
> exact original committed content (and will not be touched again); the
> rename is now a proper forward migration, `0030_rename_kai_
> accommodation_to_commendation`, tested against both a fresh DB and a
> DB with data already seeded under the old names (see `v3.28.9.md` →
> Verification). Whichever database produced the `DuplicateColumn`
> error should now be re-migrated — `manage.py migrate` again — and
> should complete cleanly against `0030` this time.

> **§ Resolved 09-10-26 — the caution above is closed, not overridden.**
> This block asked for the row to move off *not deployed* only once Mason
> confirmed `manage.py migrate` had run clean and `/kai/` loaded, rather
> than accepting "intent to deploy" as the same thing as "deployed." That
> distinction still stands. What changed: in a live session on 09-10-26,
> Mason stated directly, in the present/past tense rather than as an
> intent, that everything through v3.29.33 **has been** committed and
> deployed and that only the ledger was stale. That is a different kind
> of statement than the 09-02-26 one this block was written to be
> skeptical of, and it is the same kind of statement that moved the
> v3.21.5→v3.25.1 block (‡, below) and the pre-v3.19.10 block (†, below)
> off *not deployed*. See the § note near "How to update this" for the
> mechanics. **If a live error resembling the 09-02 `form_type` one
> resurfaces, that is new information and should be checked directly
> against the server rather than assumed away by this note.**

> **¶ Confirmed 09-16-26, dates derived — the fourth time, and the marker is
> still the point.** Twelve rows (v3.29.34 → v3.32.0) sat at *not deployed*.
> Mason confirmed directly, in chat on 09-16-26, that all of it — including
> the quote-book mobile CSS/JS fix committed the same day as `e1b93de`,
> which has no changelog and therefore no row of its own here — has been
> committed and deployed and that only this ledger was out of date. He did
> not give per-release dates and was not asked to reconstruct them from
> memory, so — same convention as the §/‡/† blocks — each date here is
> **the commit that added that release's changelog**, not an independently
> observed deploy date.
>
> **The commit hashes, by contrast, are observed** — `scripts/stamp_ledger.py`
> added all twelve rows in the same session, reading `git log
> --diff-filter=A` directly. Nothing here was inferred; the script fixed
> the Commit column and the missing rows, and left the Deployed column at
> its honest default of `*not deployed*` until this confirmation moved it.
>
> ⚠️ **Read the two columns differently, same as always.** Deployed is
> `≤ the date shown`, confirmed as a set on 09-16-26. Commit is exact. And
> per the v3.32.0 row's own note above: "deployed" here answers "did the
> code ship," not "did every officer who needs education-dashboard access
> get an `EducationMemberPermission` grant before v3.32.0 went live" —
> those are different facts, and only the first one is what this table
> tracks.

> **⚠️ Why v3.18.8 and v3.19.2 were missing (added 08-07-26).** Both were
> committed and pushed on 08-06, both changelogs still said
> `**Committed & pushed:** *not yet*`, and neither had a row here. Nothing
> failed — the mechanism is a per-release line that has to be revised at the
> moment of commit, and two commits made on the way out of a long session did
> not get it. **This is the file created to abolish exactly that failure**, so
> it is worth recording rather than quietly fixing: a ledger only works if
> writing to it is part of committing, and right now it is a separate act of
> memory. The 08-07 report proposes an `src.W003` system check that compares
> each changelog's claim against `git log --diff-filter=A` — the same technique
> as `src.W001`/`src.W002`, applied to the process documents.

> **⚠️ It has now happened FOUR releases running — v3.18.8, v3.19.2, v3.19.4,
> v3.19.5 — and the fourth one is the argument (added 08-09-26).** v3.19.5 went
> into `b7c80be` with its `**Committed & pushed:**` line still reading *not yet*
> and its row here reading *not committed*, **written that way deliberately**,
> minutes earlier, because a hash cannot honestly be guessed before the commit
> exists. Both were corrected within minutes of the push rather than the next
> morning, which is the best this can be done by hand — and it is still a
> separate act of memory that happens to have been remembered.
>
> **The lesson from four instances is narrower than "people forget".** Every
> other release detail is *knowable while writing the changelog*; these two lines
> are the only ones whose value does not exist until the write is over. A
> document cannot record a fact that postdates it, so no amount of care at
> authoring time fixes this — the check has to run *after* the commit. That is
> `src.W003`, and it has been deferred twice on v3.18.4's principle that the
> response to a pattern should not ride along with an instance of it. **The
> pattern has now recurred three times since that decision. Build it.**

**Outstanding spot-checks for v3.17.7** (from its changelog, not blockers):
Kai reports list as a *list-only* reviewer → Export CSV must show `[Redacted]` in
Submitted By / Targeted To / Description; home page "My Committees" member counts
(read "1 member" before); `/officers/activity/` tab counts.

---

## How to update this

When you deploy, add or amend the release's row. If several releases ship in one
push, give them the same commit — that is how v3.13.x and the `9c7c9d1` block are
recorded.

Each `changelogs/vX.Y.Z.md` also carries its own `**Deployed:**` line. Keep the
two in sync; this table is the index, the changelog line is the detail.

> **§ Confirmed 09-10-26, dates derived — the third time, and the marker is
> still the point.** Forty-eight rows (v3.25.2 → v3.29.33) sat at *not
> deployed*. Mason confirmed directly, in chat on 09-10-26, that
> everything through v3.29.33 has been committed and deployed and that
> only this ledger was out of date. He did not give per-release dates and
> was not asked to reconstruct them from memory, so — same convention as
> the ‡ and † blocks below — each date here is **the commit that added
> that release's changelog**, not an independently observed deploy date.
>
> **The commit hashes, by contrast, are observed** — they were already
> correct (or were just corrected by `scripts/stamp_ledger.py`, run the
> same session, which reads `git log --diff-filter=A` directly). Nothing
> here was inferred; the script fixes the Commit column and adds missing
> rows, and only ever leaves the Deployed column at its honest default of
> `*not deployed*` — this note is what moved it off that default, and it
> is a record of a person's confirmation, not a tool's guess.
>
> ⚠️ **Read the two columns differently, same as always.** Deployed is
> `≤ the date shown`, confirmed as a set on 09-10-26. Commit is exact.
> The v3.28.8 caution a few sections above (now resolved, see the §
> block there) is why this note exists rather than a silent edit.

> **‡ Confirmed 08-24-26, dates derived — the second time, and the marker is
> still the point.** Eight rows (v3.21.5 → v3.25.1) sat at *not deployed*.
> Mason confirmed on 08-24-26, in as many words, that **the only release not
> deployed is v3.25.2**. He did not give per-release dates and was not asked to
> reconstruct them from memory, so each date here is **the commit that added
> that release's changelog**, exactly as the † block below describes — and the
> double dagger says so, because a plausible-looking unverified claim is
> indistinguishable from a checked one.
>
> **The commit hashes, by contrast, are observed.** All eight were re-derived
> with `git log --diff-filter=A --format="%ad %h" --date=short -- changelogs/<f>`
> on 08-24-26 and every one matched both the existing Commit cell and the
> release's own `**Committed & pushed:**` line. Nothing needed correcting there.
>
> ⚠️ **Read the two columns differently.** Deployed is `≤ the date shown`,
> confirmed as a set on 08-24-26. Commit is exact.

> **† Reconstructed 08-17-26, and the marker is the point.** These six rows sat
> at *not deployed* for up to nine days while the releases were live. Mason
> confirmed on 08-17-26 that everything through v3.19.9 had shipped days
> earlier, and directed that the dates be taken from the commits that added each
> changelog. **They are therefore derived, not observed** — the dagger says so,
> because this file's entire reason for existing is that a plausible-looking
> unverified claim is indistinguishable from a checked one. Every other row in
> this table was written by someone who had just done the deploy.
>
> ⚠️ **AND THIS IS THE MIRROR OF THE EIGHT-REPORT ERROR, WHICH IS WORTH SAYING
> PLAINLY.** That one read a stale *"folds into the pending deploy"* line and
> concluded a backlog existed. The 08-17-26 auto-run read this column, found six
> explicit *not deployed* cells in a file that was visibly being maintained, and
> concluded the same thing — and was wrong the same way, for the opposite
> reason. **What was being maintained was the Commit column**, because
> `src.W003` and the pre-push hook can check a sha against `git log`. Nothing
> can check the Deployed column from inside the repo, so nothing did.
>
> **The half of the ledger that got a guard is the half that needed one least.**
> `preflight`'s `check_deploy_ledger_is_stamped` (v3.19.10) is the response: it
> runs on the server, after the restart, which is the only place and moment that
> knows what is actually live.

## Related

- `CLAUDE.md` → *Deployment Protocol (Parliament)* — the actual deploy steps
- `docs/RESTORE.md` — restoring from a snapshot
- `scripts/check_uptime.sh` — post-deploy watchdog

---

## The general lesson

**State that only ever lives in prose goes stale, and prose is persuasive.** The
changelogs never lied — each was accurate the day it was written. What made them
misleading is that they described a *future* ("folds into the pending deploy") in
a document nobody revisits, and a later reader cannot tell a stale future from a
current one.

Two rules that follow, worth applying past deploys:

1. **Don't write a claim about the future into a document nobody will revisit.**
   Put it somewhere with a status column, or write it as-of a date.
2. **When several sources agree, check whether they're independent.** Eight
   consecutive reports agreeing a deploy was pending looked like overwhelming
   evidence. It was one piece of evidence, read eight times — and the ninth run
   could have checked `git log --diff-filter=A` in about four seconds.
