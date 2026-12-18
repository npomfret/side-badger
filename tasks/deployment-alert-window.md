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
