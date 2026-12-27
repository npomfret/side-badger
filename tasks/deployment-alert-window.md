# Keep planned interruptions quiet for the marketing site

A green push-started Verify can replace the production container even for
documentation changes. Manual redeploys reach the same Jenkins Deploy job.
Trace `Jenkinsfile`, `scripts/deploy.sh` and `scripts/deploy-apply.sh`.
Coordinate restricted access with the operations owner before enabling
automatic muting. The production SSH key does not confer tools access.

Use [deployment](../docs/deployment.md) and its linked estate procedure.
Keep the unit mapping beside the deployment entry point and document manual
operations through the same mapping. Check existing orchestration first so
only one caller owns the window for a given operation.

## Acceptance

- After read-only preflight, open the exact unit and environment window as
  the first effect. Use the expected duration plus margin and a release or
  task reference. A failed start must stop the operation before disruption.
- Cover any application alert sender for the same period. Preserve unrelated
  alerts. Include applicable rollback, restore, migration and manual stop paths.
- Limit CI to `side-badger-website` in production. Cover both triggers
  and fallback to the previous image. Verify container health, public
  acceptance and the recorded SHA. Extend `tests/test_deploy.py`. Never
  mute the separate bill-splitting app or give Jenkins a tools shell.
- End the window after verified health. Preserve the original failure and
  surface any cleanup error. On unresolved failure let the window expire or
  end it early for attention. Never extend it to hide a failed change.
- Exercise the actual entry points with fake remote calls. Prove ordering,
  target isolation, denied start, failed acceptance, recovery and failed end.
  Check that dry runs leave monitoring and services untouched. Record evidence
  and update the operator procedure before closing.

## Progress, 27 December 2026

The wrapper, its tests and the operator procedure are done and independently
reviewed. Only the first real deploy's window is left to confirm.

- `scripts/alert-window.sh` holds the unit mapping for Jenkins and operators.
  `scripts/deploy.sh` owns the window for every deploy and fallback. The only
  earlier callers were ad hoc release watchers in `tmp/`, which must not be
  reused: their `end` would lift the deploy's window.
- 30 minutes: deploys took 6m55s and 8m09s on 26 December, and a fallback adds
  at most two one-minute health waits.
- `tests/test_deploy.py` runs both real deployment scripts against fake SSH,
  Docker and curl: ordering, target isolation, refused and lost starts, failed
  acceptance, fallback, failed end, interruption and dry runs.
- [x] Operations commit `99c3715` grants Jenkins' key this one unit. On tools it
  ran a real `start` and `end`. A shell, `id`, `list`, `billsplit production`,
  this unit in staging and an appended command were all refused with exit 2.
- [ ] Check the first deploy's window in its log and on tools, then delete this task.
