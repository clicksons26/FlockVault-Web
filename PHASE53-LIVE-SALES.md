# LIVE sales center release candidate (54.2B)
- Preserve the LIVE environment, existing records, direct actual-sale and void flows, housing protections, attachments export and legacy verifier.
- Add owner/manager-only sales catalog, customer directory, reservations, payment/refund ledger, registered-bird pickup completion, pickup calendar and date-only rescheduling.
- Add a consistent version 2 database backup and local verification/recovery review. Keep the records + attachments export as well; neither includes auth accounts or all system data.
- No historical sale conversion or imported customer data. No new farm, customer, payment, reservation or catalog rows are seeded by the migration.
- Apply only the combined atomic migration `supabase/phase53-live-sales-reservations-pickup.sql` after the owner confirms a fresh private backup and approves release, and isolated QA passes. The component SQL files are references, not additional migrations.
- Separate projects: never copy data, credentials, identities or entitlements between BETA and LIVE. No real records should be created for QA.
- Tests use a disposable PostgreSQL database with synthetic data and exact existing LIVE guard/sale functions, isolated Chrome fragments and mock clients. They are not a full authenticated LIVE integration test.
