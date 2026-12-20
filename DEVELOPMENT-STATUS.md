# FlockVault development checkpoint
Updated 2026-12-19 (Central time).

## Current releases
- LIVE main: `1ee25873d6fbe847df5a0641873510a1f96fcad5` (Phase 56.2.1 appointment-time update; Phase 57.0 grow-out planner previously published). User verified appointment time works in LIVE and BETA. LIVE private pet photo storage remains unfinished.
- BETA main: `d5ac941c3c7b5e6b05aecbf644a94cd3c15f5b15` (Phase 56.3.2 Smart Notification Settings, based on latest Phase 57.1.1 BETA branch; Pages build 50558787557 succeeded). Desktop and Android Edge delayed push receipt plus Android click routing confirmed by user. Chrome permission remains unresolved.
- BETA fallback branch: `backup-before-5631-BETA` at `3feb741ea62f079cdde4b1cdc1b6c6a7aead3594`. BETA development branch `phase-5631-background-push`.
- Phase 56.3.1 BETA database migration and Edge Function `fv-background-test` deployed to TESTING only. No LIVE changes as part of 56.3.1.
- Local tests passed: new background push client/worker, existing local notification/UI, smart assistant, cache fallback, farm calendar. Database RLS/privileges verified, retry/cooldown tested in rollback-only transaction. The Edge Function is deployed, and database status confirms one accepted push. User separately confirmed desktop receipt. BETA membership check fixed with limited service-role SELECT on user_id only; WNS host/path and raw header validated with synthetic tests. Android Chrome reports permission blocked despite global/site/app settings checked; no site notification permission listed. No data clear/reset performed. Actual authenticated Android Edge push verified by user; Chrome permission is unresolved. Security advisory scan found existing unrelated warnings; do not disable or change existing farm functions without review.

## Phase 56.3.2 next step: actual BETA settings test
1. BETA migration deployed, Edge Function version 3 active; no LIVE edits. BETA recovery branch `backup-before-5632-BETA` at `26b049fbb60c9fbb2bdc39368fd2cc1163da3a64`. Local UI/validation and existing assistant/calendar/push tests passed. DB RLS/service-only privileges and rollback-only enrollment deduplication/cross-account refusal verified. Actual settings save/enrollment/removal on user's phone is pending.
2. Open BETA in Android Edge, refresh. Farm Command Center > Smart Farm Assistant > Device notifications > Smart notification settings · Phase 56.3.2 BETA. Load notification settings and verify approved defaults. Save, refresh/load, and verify persistence. Name device, prepare/connect, reload and verify. Test removal, reconnect if desired.
3. Scheduler remains inactive; future-scheduling opt-in defaults off. Before actual scheduler release, implement sign-out/account switching and device revocation semantics, safe generic notifications and durable schedules, edits/completion cancellation, deduplication, quiet-hour policy, retry/expiry, and BETA checks. No LIVE until verified.
5. User-approved notification preferences are documented in BETA `PHASE5631.md` (lockdown 3 days before hatch; hatch morning of; vet 24h + 2h; puppy milestones morning; chores at scheduled time; low feed below minimum; overdue daily morning; bills 3 days before due date. Morning 7 AM Central, quiet 9 PM–5 AM Central).
6. Parallel Phase 57.1/57.1.1 Breeding Season Planner work was already on BETA main when Phase 56.3.2 began; preserved it intact. Revalidate that separate workstream before changes. Keep proposed pairings separate from actual records. Do not restart Phase 57.0.

## Rules
Keep TESTING and LIVE separate. Never copy TESTING wholesale over LIVE. Preserve production database configuration, features, farm records, photos and history. Back up before production changes. Provide edit, trash and restore where appropriate. Promote verified improvements safely. Never publish private backups, farm inventory, credentials or personal data in repositories.

## Resume prompt
Resume FlockVault from this status file. Revalidate GitHub and BETA deployment, continue the next incomplete step, keep replies concise, and update this checkpoint after milestones.
