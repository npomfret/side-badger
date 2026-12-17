# Deployment

Before planned service interruption, follow the
[estate maintenance procedure](https://github.com/npomfret/snowmonkey-proxy-common/blob/main/docs/APP-ALERTING.md#deploys-and-planned-work-mute-alerts).
Select `side-badger-website` in production. Verify the window is active before the first stop or replacement,
including manual work. Check the actual wrapper for coverage and follow the
operator procedure if it does not manage the window.
A push can trigger this deployment. Check the [pipeline](../Jenkinsfile)
and [wrapper](../scripts/deploy.sh) for window coverage before pushing.
The production SSH identity does not grant access to mute alerts on tools.
Automated muting requires a restricted command key from the operations owner.

[CI operations](ci.md#deployment) owns deployment of the marketing site.
A green push-started Verify on `main` deploys automatically, including
documentation changes. Check `python3 scripts/jenkins.py status` before
considering another deployment. A manual Verify or nightly never deploys.

For a requested redeploy select an already verified revision through
the documented Jenkins Deploy job. Check the deployed SHA and public
acceptance. On failure inspect the [job evidence](troubleshooting.md)
and confirm the previous image was restored. The application at
`app.sidebadger.me` is separate.
