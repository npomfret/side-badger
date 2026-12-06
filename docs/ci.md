# TeamCity

## Jenkins cutover

The Jenkins replacement is [Side Badger](https://tc.snowmonkey.co.uk/jenkins/job/side-badger/).
It preserves Compile, Static Checks, Unit Tests, Integration Tests and the three
serial browser shards, including JUnit and browser evidence. Every leg keeps
the estate `high_cpu` lock and each test runner uses one worker.
TeamCity remains the CI of record until the repository pause settings are
imported. That same commit enables Jenkins deployment after a green
push-started Verify; manual and nightly Verifies do not deploy.

The operations repository records the green-build and pause acceptance.
TeamCity configurations and history remain available as the fallback.

All checks run on the estate Mac agents. `python3 scripts/teamcity.py status`
reports the project; `settings --sync-status` reports Kotlin import errors.
A push to main queues Deploy (Production), which snapshots All Checks and every
verification leg at the same revision. The nightly All Checks at 22:00 London
forces clean dependencies without deploying. Every leg uses the existing estate
`high_cpu` writer lock to honor the owner's serial test rule; no agent requires
Docker. Test reports and failure traces/screenshots publish even after failure.

`npm run deploy` queues the same gated deployment. Its uploaded SSH key is
`side-badger-prod`, dedicated to this site. Its private file is stored in the
project's iCloud secrets directory and TeamCity; only the public key and pinned
prod host key are committed. The separate read-only GitHub key is
`side-badger-ci`. Neither tests nor repository checkout can use the production
credential. GitHub Actions no longer tests or deploys this repository.

The deploy transports a Git archive of the exact checked revision to prod,
selecting only the dedicated SSH identity and pinned host key. The host builds
and tests the actual nginx image before replacing the existing container.
Compose waits for health; failed container or public acceptance restores the
previous immutable image. Application state is static, and no volume is pruned.
The successful revision is recorded in `/opt/side-badger-website/DEPLOYED_SHA`.

## Diagnosing failures

Use `python3 scripts/teamcity.py status`, then `chain --build ID` and
`failures --build ID` to identify the failing leg and tested revision. Collect a
bounded log excerpt with `log --build ID --grep 'error|Error|clipped' --lines 80`;
the CLI retains the build log under `tmp/teamcity/`. Browser failure screenshots,
traces and error context are published as `browser-evidence.zip`: fetch them with
`artifacts --build ID --get browser-evidence.zip --out-dir tmp/logs/ci-browser-ID`.
These commands use the same `python3 scripts/teamcity.py` prefix and existing
authorized SSH access; do not use the SSO browser as an API fallback.

For homepage clipping failures, check the browser's date as well as its viewport
and locale. December decorations lower the header and reduce pinned scene space.
The dated phone cases in `e2e/christmas-lights.spec.ts` exercise that layout;
ordinary settlement-fit cases explicitly use November. Both reuse the stage
clipping measurement in `HomePage.expectSettleContentFitsStage`.
