# Phase 56.3.1–56.3.2 LIVE — Notification setup and one-shot transport testing

Port only the tested notification code onto the current LIVE release. The previous LIVE assistant matched the pre-notification BETA assistant exactly. Preserve LIVE app shell, navigation, farm records, private family history, and concurrent Phase 57.1.1 Breeding Season Planner. Keep the LIVE service worker scope, separate project and independent VAPID key and endpoint registry. LIVE neither reads nor copies BETA settings, subscriptions, users or farm records.

On the LIVE phone or computer: Farm Command Center > Smart Farm Assistant > Device notifications > Smart notification settings · Phase 56.3.2 LIVE. Load, verify and save preferences; prepare and connect a private device. Use the existing or background 15-second test to verify actual LIVE receipt/click routing. Remove and reconnect enrollment to check opt-out. No scheduled jobs, automatic appointment alerts, or reminder delivery yet; scheduling remains explicitly disabled, and future opt-in defaults off. Do not rely on automatic reminders until Phase 56.3.3+ is fully tested.

BETA transport receipt on desktop and Android Edge, notification click routing, settings persistence, desktop device enrollment, persistence and removal were user-confirmed. Chrome permission on Android is unresolved. The LIVE tests must be repeated after deployment. Before scheduling is activated, implement safe account-switch/sign-out revocation, completion/edit cancellation, quiet hours, durable job deduplication/retry, and explicit privacy-safe notification consent.

## Release verification
- LIVE notification schema, server-only permissions and RLS verified; pre-existing farm and family row counts unchanged.
- LIVE edge function deployed (JWT required); client/worker/assistant/calendar regression checks passed.
- Actual signed-in LIVE device enrollment and receipt require the owner’s acceptance test. Automatic scheduling remains disabled.
