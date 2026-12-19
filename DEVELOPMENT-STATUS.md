# FlockVault development checkpoint
Updated 2026-12-19 (Central time).

## Current releases
- LIVE main: `1ee25873d6fbe847df5a0641873510a1f96fcad5` (Phase 56.2.1 appointment-time update; Phase 57.0 grow-out planner previously published). User verified appointment time works in LIVE and BETA. LIVE private pet photo storage remains unfinished.
- BETA main: `43412bbeb148ef7d445b406537be5f4f48d8c449` (Phase 56.3.1 background push transport test plus WNS support). Original Pages deployment completed successfully. Server version 2 is ACTIVE. User confirmed background notification appeared on Windows desktop Edge after closing BETA tab. User also confirmed Android phone received the delayed background notification using Microsoft Edge (Chrome permission remains an issue).
- BETA fallback branch: `backup-before-5631-BETA` at `3feb741ea62f079cdde4b1cdc1b6c6a7aead3594`. BETA development branch `phase-5631-background-push`.
- Phase 56.3.1 BETA database migration and Edge Function `fv-background-test` deployed to TESTING only. No LIVE changes as part of 56.3.1.
- Local tests passed: new background push client/worker, existing local notification/UI, smart assistant, cache fallback, farm calendar. Database RLS/privileges verified, retry/cooldown tested in rollback-only transaction. The Edge Function is deployed, and database status confirms one accepted push. User separately confirmed desktop receipt. BETA membership check fixed with limited service-role SELECT on user_id only; WNS host/path and raw header validated with synthetic tests. Android Chrome reports permission blocked despite global/site/app settings checked; no site notification permission listed. No data clear/reset performed. Actual authenticated Android Edge push verified by user; Chrome permission is unresolved. Security advisory scan found existing unrelated warnings; do not disable or change existing farm functions without review.

## Next step: finish Phase 56.3.1 click routing and prepare Phase 56.3.2
1. Desktop Edge and Android Edge delayed background delivery both confirmed by user.
2. Tap Android notification to confirm it opens BETA, not LIVE; click routing was unit-tested but actual device routing is not yet confirmed.
3. Then build Phase 56.3.2 durable opt-in enrollment and preferences in BETA; no real scheduled alerts yet.
4. Do not promote to LIVE until this works. This stage deliberately has no persisted subscriptions or scheduled automatic reminders. Next stages: durable opt-in device enrollment, preferences and actual server-side scheduling, cancellation, deduplication, privacy, quiet hours, safe retries and BETA verification.
5. User-approved notification preferences are documented in BETA `PHASE5631.md` (lockdown 3 days before hatch; hatch morning of; vet 24h + 2h; puppy milestones morning; chores at scheduled time; low feed below minimum; overdue daily morning; bills 3 days before due date. Morning 7 AM Central, quiet 9 PM–5 AM Central).
6. In parallel plan only: Phase 57.1 Breeding Season Planner is still pending, build atop existing Breeding Center, keep proposed pairings separate from real flock records. User reported LIVE backup completed before this stage. Do not restart Phase 57.0.

## Rules
Keep TESTING and LIVE separate. Never copy TESTING wholesale over LIVE. Preserve production database configuration, features, farm records, photos and history. Back up before production changes. Provide edit, trash and restore where appropriate. Promote verified improvements safely. Never publish private backups, farm inventory, credentials or personal data in repositories.

## Resume prompt
Resume FlockVault from this status file. Revalidate GitHub and BETA deployment, continue the next incomplete step, keep replies concise, and update this checkpoint after milestones.
