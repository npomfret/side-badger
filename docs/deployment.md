# Deployment

[CI operations](ci.md#deployment) owns deployment of the marketing site.
A green push-started Verify on `main` deploys automatically, including
documentation changes. Check `python3 scripts/jenkins.py status` before
considering another deployment. A manual Verify or nightly never deploys.

For a requested redeploy select an already verified revision through
the documented Jenkins Deploy job. Check the deployed SHA and public
acceptance. On failure inspect the [job evidence](troubleshooting.md)
and confirm the previous image was restored. The application at
`app.sidebadger.me` is separate.
