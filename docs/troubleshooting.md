# Troubleshooting

For the local marketing site use `npm run docker:logs` to follow
`side-badger-website` until interrupted. Capture the browser's path,
locale, response status and UTC time. Distinguish the site's redirect
from the separate application's response. For production launch counts
use the [existing query](../scripts/launch-totals.logql) with the estate's
Loki access. For a failed deployment read the log it
names, `tmp/logs/deploy-*.log` in the checkout it ran from, and
[deployment](deployment.md).

## Buildboard

For a red build use the `buildboard-builds` skill: `list_builds` with
`projectId` `side-badger` and the full commit, then `get_build_failures`, and
`get_job_log` only if that is not enough. Buildboard keeps logs and test results
but no browser traces or screenshots;
[reproduce the shard](ci.md#browser-failures) to get them.
