# CI

[Buildboard](https://buildboard.snowmonkey.co.uk) is the only CI server. It builds
each push to `main`, documentation-only changes included, and the head of `main`
every night. It never deploys: see [deployment](deployment.md).

This project's build is
[`deploy/projects/side-badger.json`](https://github.com/npomfret/buildboard/blob/main/deploy/projects/side-badger.json)
in `npomfret/buildboard`, not a file here. Change it there, with the
`buildboard-projects` skill and that repository's
[project guide](https://github.com/npomfret/buildboard/blob/main/docs/projects.md).
A merged definition is live only once Buildboard has been deployed with it.

## Jobs

| Job | Command | Results | Limit |
|---|---|---|---|
| Compile | `npm run compile` | log | 15 min |
| Static Checks | `npm run verify:checks` | log | 15 min |
| Unit Tests | `npm test -- --run` | `test-results/unit.xml` | 15 min |
| Integration Tests | `npm run verify:integration` | `test-results/site.xml` | 25 min |
| Browser Tests (1), (2), (3) | `npm run test:e2e -- --shard=N/3` | `test-results/playwright.xml` | 30 min each |

Every job checks that Node is the version in `.node-version`, runs `npm ci` in a
fresh checkout of the exact commit and sets `I18N_MODE=strict`; Buildboard sets
`CI=true`. The browser shards also download the Chromium that the locked Playwright
pins. They run only on a Mac with the `playwright` label, which is the owner's
laptop, so they wait while it is away. Each has a port of its own (`E2E_PORT` 18721
to 18723). The other jobs run on Linux or a Mac.

No job holds a credential, tests a live service or builds the Docker image. The
production host builds and smoke-tests the image during a release, and
`npm run check:nginx` does so locally.

## Is a commit green?

Use the Buildboard MCP tools with the `buildboard-builds` skill. In short:

1. Get the full SHA: `git ls-remote origin main`.
2. `list_builds` with `projectId` `side-badger` and `revision` that SHA. A push is
   picked up within about a minute. If several pushes arrive while a build waits,
   only the newest is built, so a commit in between may have no build and is not
   green.
3. `get_build` shows each job. A commit is green only when all seven jobs passed: a
   build that was asked for may hold fewer. `lost` and `cancelled` are not results.

For a failure use `get_build_failures`, then `get_test` or `get_job_log` if needed.
`rerun_build` is fine for a lost build or a suspected flaky test. Do not trigger a
build that a push will start anyway. Cancelling, pausing and moving the queue are
the owner's.

## Not run by Buildboard

| Job | Why | Instead |
|---|---|---|
| Deploy to production | Buildboard has no deploy jobs and holds no job secrets | [Run by hand](deployment.md#release-redeploy-or-rollback) at a green commit |
| Keeping browser traces and screenshots | Buildboard keeps only logs and JUnit results | [Reproduce the shard](#browser-failures) |

Buildboard's own
[plan](https://github.com/npomfret/buildboard/blob/main/tasks/missing-jobs.md)
tracks both.

## Browser failures

Run the failing shard or spec locally at the same commit, for example
`I18N_MODE=strict npm run test:e2e -- --shard=1/3`. Traces and screenshots of
failures are written under `test-results/`.

For homepage clipping failures, check the browser's date as well as its viewport
and locale. December decorations lower the header and reduce pinned scene space.
The dated phone cases in `e2e/christmas-lights.spec.ts` exercise that layout;
ordinary settlement-fit cases explicitly use November. Both reuse the stage
clipping measurement in `HomePage.expectSettleContentFitsStage`.
