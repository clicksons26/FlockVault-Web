# FlockVault development checkpoint
Updated 2026-12-10. Prior-session reports, not independently revalidated here.

## Current release
- LIVE: Phase 50.1, Mortality Integration and Recovery.
- TESTING: Phase 51.0.2-T.
- Recovery branch: backup-before-51-LIVE (reported commit 0b0dd81).
- Integration branch: phase-51-live-integration.
- Draft PR: https://github.com/clicksons26/FlockVault-Web/pull/1
- Prior session reported private backup checksum and attachment validation passed, guarded patch and syntax checks passed. No production deployment yet.
- TESTING passed pen creation, edit, trash and restore.

## Next actions
1. Recheck current PR, branch heads and deployment state.
2. Runtime-test housing creation, edit, trash and restore in isolated environment; verify occupied pens and linked historical records cannot be trashed.
3. Verify inventory counts against private backup baseline, accounting for legitimate changes.
4. Only after successful checks, integrate/deploy to LIVE and verify mobile and desktop functionality.
5. Update this checkpoint after each milestone.

## Rules
Keep TESTING and LIVE separate. Never copy TESTING wholesale over LIVE. Preserve production database configuration, existing features, farm records, photos and history. Back up before production changes. Provide edit, trash and restore where applicable. Promote verified improvements safely. Never publish private backups, farm inventory, credentials or personal data in this repository.

## Resume prompt
Resume FlockVault development from DEVELOPMENT-STATUS.md on the development-status branch of clicksons26/FlockVault-Web. Revalidate current GitHub state before acting. Continue from the next incomplete step without asking for repeated uploads or confirmations of already approved steps. Keep responses concise. Update this file after milestones.
