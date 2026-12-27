# Deployment

[CI operations](ci.md#deployment) owns deployment of the marketing site.
A green push-started Verify on `main` deploys automatically, including
documentation changes. Check `python3 scripts/jenkins.py status` before
considering another deployment. A manual Verify or nightly never deploys.

For a requested redeploy or a rollback select an already verified revision
through the documented Jenkins Deploy job. Check the deployed SHA and public
acceptance. On failure inspect the [job evidence](troubleshooting.md)
and confirm the previous image was restored. The application at
`app.sidebadger.me` is separate.

## Alert window

Planned interruptions follow the
[estate maintenance procedure](https://github.com/npomfret/snowmonkey-proxy-common/blob/main/docs/APP-ALERTING.md#deploys-and-planned-work-mute-alerts).
[`scripts/alert-window.sh`](../scripts/alert-window.sh) holds the only mapping,
`side-badger-website` in production. The site has no alert sender of its own,
stored data or migrations, so nothing else needs muting.

**Jenkins deploys manage their own window.** This covers pushes, `npm run deploy`,
rollbacks and the automatic fallback to the previous
image. Do not open another around them: starting replaces any window
already open, and the first `end` lifts it.

- [`scripts/deploy.sh`](../scripts/deploy.sh) opens 30 minutes after its
  preflight, before it contacts production. If that fails, nothing is deployed.
- It ends the window once the container is healthy, the public site answers and
  the recorded SHA matches. It also ends it after a failure, so anything still
  broken emails within about 5 minutes.
- `alert-window-left-to-expire` means the deploy was interrupted while the
  host may still have been replacing the container. Check the container, the site and `DEPLOYED_SHA`,
  then end the window by hand.
- `alert-window-end-failed` in the deploy log means alerts may stay muted until
  the 30 minutes run out. Exit 4 means only that: the release itself is live.
  End the window by hand.
- **Exception:** a deploy runs the scripts of the revision it ships. Rolling back
  to a revision without `scripts/alert-window.sh` mutes nothing, so open a manual
  window as below, for 30 minutes, and end it yourself.

**Manual work** on the container, such as a stop, restart or hand restore,
needs a window first. Check that no deploy is running or about to start, and use
an SSH key with operator access to tools:

```sh
scripts/alert-window.sh start --identity ~/.ssh/id_rsa --minutes 15 --reason 'manual restart'
# Do the work, then check https://sidebadger.me/ and the container's health.
scripts/alert-window.sh end --identity ~/.ssh/id_rsa
```

Stop if `start` fails. If the work fails, end the window early or let it expire;
never extend it. Jenkins' key can only start and end this one window on tools,
through a forced command owned by the operations repository.
