# Deployment

Nothing deploys the marketing site by itself. [Buildboard](ci.md) has no deploy
jobs yet, so a push to `main` is verified and stays unreleased until somebody
runs the release below. The application at `app.sidebadger.me` is separate.

## Release, redeploy or rollback

1. Choose a full commit SHA on `main` and check that Buildboard
   [passed every job](ci.md#is-a-commit-green) for it. Nothing else checks this:
   `deploy.sh` cannot tell whether a commit was verified or is on `main`.
   - A rollback target often has no build: Buildboard started on 31 December 2026
     and keeps builds for 30 days. Ask for one with `trigger_build`, the full SHA
     and no job list. Its browser shards wait for the owner's laptop; only the
     owner can decide to release without them.
   - **Never use this procedure for a commit before `37ec5b9a` (23 November
     2026).** Its `deploy.sh` ignores every option, `--dry-run` included, and
     changes production at once. For older content, revert on `main` and release
     that.
2. Make sure nobody else is deploying. Nothing queues two deploys.
3. From the repository root run the scripts of that exact commit in a clean
   worktree. The chain stops before the release if the commit is older than
   `37ec5b9a` or not on `main`. Put the production key in an agent of its own, which ends with the
   command:

   ```sh
   git fetch origin &&
   git merge-base --is-ancestor 37ec5b9a FULL_SHA &&
   git merge-base --is-ancestor FULL_SHA origin/main &&
   git worktree add --detach tmp/worktrees/release FULL_SHA &&
   cd tmp/worktrees/release &&
   ssh-agent bash -c 'ssh-add "$1" && bash scripts/deploy.sh --config deploy/production.conf --revision "$2"' \
     release "/path/to/production-key" FULL_SHA
   ```

   Add `--dry-run` after `"$2"` to check the key, host pins and checkout without
   contacting production.
4. The command prints only its log path, `tmp/logs/deploy-*.log` in that worktree.
   Exit 0 means the release is live and verified; exit 4 means it is live but its
   alert window is still open. On any other failure read the log and confirm that
   the previous image was restored.
5. Copy a log worth keeping, then `git worktree remove` the worktree.

The production key is the private half of
[`deploy/production.pub`](../deploy/production.pub), fingerprint
`SHA256:ENOOD3VjgiKU9T1VWaJdIwnoeraF56zYLwvpcoQYqbU`. It is in the `side-badger`
folder of the iCloud Drive `projects` folder; find it by fingerprint with
`ssh-keygen -lf`. Never copy it into the repository. `deploy.sh` refuses any other
key.

## What a release does

The deploy transports a Git archive of the exact revision to production, selecting
only the dedicated SSH identity and pinned host key. The host builds and tests the
actual nginx image before replacing the existing container. Compose waits for
health; failed container or public acceptance restores the previous immutable
image. The successful revision is recorded in
`/opt/side-badger-website/DEPLOYED_SHA`. No volume is pruned.

## Alert window

Planned interruptions follow the
[estate maintenance procedure](https://github.com/npomfret/snowmonkey-proxy-common/blob/main/docs/APP-ALERTING.md#deploys-and-planned-work-mute-alerts).
[`scripts/alert-window.sh`](../scripts/alert-window.sh) holds the only mapping,
`side-badger-website` in production. The site has no alert sender of its own,
stored data or migrations, so nothing else needs muting.

**`deploy.sh` manages its own window.** This covers releases, rollbacks and the
automatic fallback to the previous image. Do not open another around them: starting replaces any window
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
never extend it. The deployment key can only start and end this one window on tools,
through a forced command owned by the operations repository.
