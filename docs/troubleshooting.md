# Troubleshooting

For the local marketing site use `npm run docker:logs` to follow
`side-badger-website` until interrupted. Capture the browser's path,
locale, response status and UTC time. Distinguish the site's redirect
from the separate application's response. For production launch counts
use the [existing query](../scripts/launch-totals.logql) with the estate's
Loki access. For a failed deployment or missing browser trace, follow
[CI operations](ci.md) to find the deployment job or browser evidence archive.

## Jenkins

Use controller SSH access and `python3 scripts/jenkins.py status` for the
`side-badger` folder. Match the revision with `python3 scripts/jenkins.py chain --build N`
using the Verify number. For a failed [leg](../Jenkinsfile), substitute its own
job and number in `python3 scripts/jenkins.py log --job JOB --build N --lines 80`
(copy in `tmp/jenkins/`). List reports with `python3 scripts/jenkins.py artifacts --job JOB --build N`.
