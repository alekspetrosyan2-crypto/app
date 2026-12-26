# v25 audit remediation — status

## Implemented
- AI generation/cache and question-bank routes require a real session. Limited login attempts, concurrent AI generation, and daily per-user/global request counts in SQLite. Quota is request count, not guaranteed monetary spending. Offline uses no paid API.
- Grade submissions are checked against known topic/level/language question IDs and valid answers; scores and XP are calculated server-side. Browser-supplied history no longer earns XP. Existing historical scores are preserved, not retroactively certified.
- Load only the selected topic/language bank; no giant combined raw JS bundle on initial page. Accurate offline counts; private packs cannot be requested by arbitrary file path. Gzip and versioned static caching.
- Secure cookie flag, strict HTTPS Origin checks, allowlisted hosts, explicit production configuration, loopback binding, security headers, private data directory option. Production admin login requires TOTP; management CLI can set up MFA and revoke sessions.
- Question report API and admin report view, admin detail read audit entries, generic duplicate-registration errors, pinned icon URL, SQLite WAL.
- Backup helper, staging reverse-proxy and systemd configuration examples, CI workflow. No credentials included.

## Partial / test scope
- Self-study, not a secure examination system: the browser receives answers for immediate feedback, and students can repeat quizzes. Server does not issue single-use timed attempts. No validated senior certification. Past XP is not verified.
- Existing question bank retained and filtered, not a new independent review of every answer, translation or difficulty. Numeric variations remain; some locale/topic/level combinations have much smaller coverage. Questions can be reported, not automatically quarantined.
- AI requests are tested with mocked provider responses, not a live key. No guaranteed provider availability, answer correctness, token-cost estimates or real spending cap. Only existing Gemini provider is integrated.
- Login throttles are single-process/in-memory; nginx examples add edge limits. No distributed limiter, independent external penetration test or load test.
- Added accessibility landmarks and controls; no comprehensive WCAG or live browser verification. Logos still require CDN access (fallback text remains). Practice editor/terminal are learning simulators, not arbitrary code execution.

## Not complete / before public launch
- No AWS resources, domain, TLS certificates, or cloud secret storage actually provisioned. Python standard-library HTTP server is a local/staging server; use a reviewed production application server/architecture and test it before internet launch.
- Implement verified email ownership, self-service recovery, account deletion/export and retention policy, MFA recovery workflow, full admin MFA enrollment UI, comprehensive privacy/consent policy and independent security review. No plaintext passwords are stored or shown. CLI password reset remains.
- Implement isolated execution sandbox if real code execution is required. Do not execute learner commands on the server.
- Review source and asset permissions, including character avatars, before public publication. CI workflow has not been run on GitHub itself.

## v26 follow-up to Claude and Grok
- Fixed AI lock lifetime: acquire after parsing/validating, release before HTTP reply on success, quota denial or exception. Mocked integration test asserts lock is already free at write time; two consecutive batches tested.
- Trusted proxy client IP: only explicit CODEANDOS_TRUST_LOOPBACK_PROXY=1 in production trusts a single address from a loopback peer; nginx examples overwrite X-Forwarded-For with $remote_addr, never append untrusted input. Invalid/duplicate/chained headers rejected. Per-IP and per-IP+username throttles; a different IP can still log into the same account. Added nginx general API limit. Limits remain process/edge scoped, not distributed. Do not expose the upstream directly or allow untrusted local traffic in production.
- XP: correct IDs checked against canonical questions; credit each distinct ID once per account, then 10 XP per newly correct ID and 20 XP bonus if first completed quiz earns credit. Retries with different quiz IDs may still be recorded as practice but cannot award points for already credited IDs. Identical quiz IDs remain idempotent. Existing v25/older XP is preserved and not backfilled with per-question credits (historical IDs were not recorded); older questions may earn credit once after upgrade. IDs are topic/level/language-specific, so translated/near-duplicate/AI generated variants can still earn XP. This is not a proctored exam.
- Added profile account export and password-confirmed self-service account deletion for regular users, with a separate admin restriction and active-session revocation. Export excludes password hashes, tokens and MFA keys; deletion removes account-linked active data, anonymizes matching audit identifiers and aggregates AI usage. Old backups/logs/external copies may retain data, and retention procedures still need deployment-specific review.
- Live local HTTP regression tests check production-mode Secure cookie and HSTS headers, Origin rejection, OTP login and replay rejection, per-IP isolation, quiz replay/overlap, export/delete and provider-response lock order. These do not constitute deployed HTTPS or a real proxy integration test.
- Gemini IDs verified in Google's published model documentation, not with a live project/API key: https://ai.google.dev/gemini-api/docs/generate-content/computer-use. The audit's claim that both IDs are nonstandard is not supported by that documentation; configurable model access may still differ per account.
- 18 Python tests passed and JavaScript state tests passed. No full browser a11y or nginx/AWS live deployment. No new question content or formal certification. No real code sandbox.
- Remaining: verified email and self-service recovery, centralized rate limiter if scaling, production application server, independent load/penetration test, full content/translation QA, public privacy/retention policy, license and asset review, automated backups/monitoring, live provider checks. The historical v25 section above describes the prior release.
