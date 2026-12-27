# CI

## Operating the pipeline

Jenkins tracks `side-badger/verify`. Check the [pipeline](../Jenkinsfile)
and [test coverage](testing.md) for the jobs, commands and reports.
The [local CLI configuration](../.jenkins/cli.json) selects the folder.
From the repository root with controller SSH access use
`python3 scripts/jenkins.py status`, then
`python3 scripts/jenkins.py chain --job verify --build N` and
`python3 scripts/jenkins.py failures --job verify --build N`
with the exact Verify number. See [troubleshooting](troubleshooting.md)
for evidence. Use the CLI over SSH only, never the browser or public API.
Keep the admin token in curl stdin config.

Use the [CLI guide](https://github.com/npomfret/agent-standards/blob/main/docs/jenkins-builds.md)
for queue, watch, rerun and cancellation syntax. Routine verification operations
are authorised for the task. Check release effects before pushing or queuing.
The [operations repository](https://github.com/npomfret/snowmonkey-proxy-common/blob/main/jenkins-pilot/README.md)
owns the registry, controller and shared library. Follow the
[pipeline conventions](https://github.com/npomfret/agent-standards/blob/main/docs/jenkins-reference.md).
Follow the [release procedure](deployment.md) for any publication or deployment.
A green push to main automatically deploys the marketing site, including documentation changes.

[Jenkins Side Badger](https://tc.snowmonkey.co.uk/jenkins/job/side-badger/)
verifies `main` and deploys production after each green push-started Verify.
The clean nightly runs at the time set in the [operations registry](https://github.com/npomfret/snowmonkey-proxy-common/blob/main/jenkins-pilot/repositories.json) and does not deploy; neither
does a manual Verify. Polling checks every five minutes, builds the newest
branch head and includes documentation-only changes.

The repository's `Jenkinsfile` defines Compile, Static Checks, Unit Tests,
Integration Tests and three Browser Tests shards. Verify gathers those jobs;
Verify commit runs the same chain at an explicit full SHA. Every leg holds the
estate `high_cpu` lock, and each test runner uses one worker. The migration
baseline matched TeamCity: 1,266 unit tests, 187 integration/output tests and
918 tests per browser shard. Production services are not exercised by these
Mac verification jobs.

Each job installs the lockfile in an empty exact-revision workspace, publishes
JUnit and step logs, then removes the workspace even after failure. Browser
jobs publish traces, screenshots and output as `browser-evidence.zip`.
The operations repository owns the controller, shared library, registry and
credentials; see its [runbook](https://github.com/npomfret/snowmonkey-proxy-common/blob/main/jenkins-pilot/README.md).

## Deployment

`npm run deploy` queues the same Jenkins Deploy job. An omitted revision uses
the latest completed green Verify; `npm run deploy -- --revision FULL_SHA`
selects a SHA that Verify or Verify commit already passed. Deploy refuses
unverified revisions and revisions outside `main`. One deployment runs at a
time. Only Deploy receives the folder's `side-badger-production` SSH key, in
its own temporary ssh-agent. It is the existing dedicated production key;
the read-only `side-badger-ci` GitHub key is separate.

The deploy transports a Git archive of the exact checked revision to prod,
selecting only the dedicated SSH identity and pinned host key. The host builds
and tests the actual nginx image before replacing the existing container.
Compose waits for health; failed container or public acceptance restores the
previous immutable image. The successful revision is recorded in
`/opt/side-badger-website/DEPLOYED_SHA`. The deploy mutes the site's alerts
for its duration through its own [alert window](deployment.md#alert-window). No volume is pruned. GitHub Actions
does not test or deploy this repository.

## Diagnosing failures

Use `python3 scripts/jenkins.py status`, then `chain --job verify --build NUMBER`
and `failures --job verify --build NUMBER` to identify that composite's exact
leg builds and revision. Collect a bounded excerpt with
`log --job JOB --build NUMBER --grep 'error|Error|clipped' --lines 80`;
the CLI retains logs under `tmp/jenkins/`. Fetch browser evidence with
`artifacts --job browser-tests-1 --build NUMBER --get browser-evidence.zip --out-dir tmp/logs/ci-browser-NUMBER`.
All commands use the `python3 scripts/jenkins.py` prefix. The `npm run ci:*`
shortcuts call that same shared CLI, delivered by agent-standards. Use its
SSH-authenticated API transport, never the SSO browser as a fallback.

For homepage clipping failures, check the browser's date as well as its viewport
and locale. December decorations lower the header and reduce pinned scene space.
The dated phone cases in `e2e/christmas-lights.spec.ts` exercise that layout;
ordinary settlement-fit cases explicitly use November. Both reuse the stage
clipping measurement in `HomePage.expectSettleContentFitsStage`.

## TeamCity fallback

All nine configurations in `.teamcity/settings.kts` are paused, including
DeployProduction. Their IDs, history, triggers and keys remain intact.
Returning requires a coordinated reversal of the pause and Jenkins tracking,
using the operations runbook to prevent two deployment schedulers running at
once. Keep the estate TeamCity queue paused.
