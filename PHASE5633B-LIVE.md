# Phase 56.3.3B LIVE — scheduled generic notification test
Promoted the BETA owner-tested one-shot pilot after LIVE backup confirmation. No automatic delivery of actual farm, pet, appointment, or personal records is enabled.
- Isolated LIVE project, worker scope, cache namespace, fixed message marker, device enrollment and job queue. Existing LIVE index and breeding planner are unchanged; no BETA data copied.
- User API requires JWT, signed-in session, membership, consent and an enrolled current-device subscription. Queue due in 90 seconds, expires in 270 seconds; once per account per five minutes. Cron polls each minute, only wakes on offered due jobs. Service-only one-use claim, no secrets or private details in pg_net wakes. Unknown wake rejected (403).
- Sign-out requests best-effort cancellation before existing sign-out handler, bounded to three seconds. Cron also checks current session. No cancellation can retract an in-progress send.
- Provider acceptance does not establish receipt. No retry on ambiguous delivery. Explicit test only; not suitable for time-critical appointments.
- Recovery branch: backup-before-5633b-LIVE. SQL migrations: phase5633b_live_scheduled_pilot and phase5633b_live_pilot_cron. Both Edge functions deployed separately to LIVE.
- Local regression tests, synthetic API/worker/permission tests, rollback-only real service-role database tests passed. No real device test sent by developer. Owner must test LIVE receipt.
- Disable pilot cron if needed: select cron.unschedule('fv-scheduled-pilot-live'); leave farm records intact.
- Owner test: refresh LIVE; Farm Command Center > Smart Farm Assistant > Device notifications > Smart notification settings > Load notification settings; connect current private device if necessary; Scheduled background test > Queue scheduled test > Confirm; close LIVE without signing out, wait 2–3 minutes, then check notification tray and status.
