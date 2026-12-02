# December settlement clipping

Browser Tests (1) fails at 390×844 in `xx-ja`, in both native and fallback scene
engines. December's header clearance reduces the pinned stage to 748px; its
centered content extends from -5px to 753px. The heading and link are clipped.

Evidence: TeamCity BrowserTests1 #22 (6829), revision `3ffe77ab`; the same failures
occurred in #20 (6728) at `2f9fccbb`. Retained logs and screenshots are under
`tmp/logs/ci-red-20261202/` and `tmp/teamcity/build-6829.log`.

The existing canonical sizing mechanism is `AppFrame`'s inherited `--frame-zoom`,
used by `SceneSettle` for phone and December short-phone sizing. Search of the
homepage scenes found no separate fit mechanism to extend. Keep the correction
local to this scene's illustration; preserve heading, body and link text sizes.

Scope inventory: settlement scene only; phone viewports 320×568, 360×640 and
390×844; native and stages engines; existing English, Arabic and pseudo-locale
checks. Extend the explicit December suite to those sizes and fix the ordinary
fit suite's date to November so coverage is independent of the machine date.

Acceptance: reproduce the dated 390×844 failure, make the December and ordinary
phone-fit tests pass serially with one worker, pass compilation/type checks,
obtain independent review, push the fix to main and verify the CI chain.

Both dated regression cases reproduced locally before the fix (2 failures).
The illustration uses the existing `--frame-zoom` contract at 0.85 on December
phones taller than 740px, saving approximately 24px at 390×844. Short-phone
rules retain their existing sizing. No catalogue entries or copy changed.

Verification: all 60 focused phone-fit cases passed serially with one worker
(`npm run test:e2e -- e2e/christmas-lights.spec.ts e2e/home.spec.ts --grep 'settle content' --workers=1`).
`npm run compile` passed with zero errors and warnings; all 187 built-output
checks passed with one worker. Independent UI review found no substantive
issues in the fix, tests or diagnostic documentation. Logs are retained in
`tmp/logs/ci-red-20261202/`.

Delivered to `main` as `5178e6945cf59d44b32101bf26bec26643571a83`.
TeamCity All Checks #22 (6854) passed all seven legs and 4,207 reported tests,
including 918 tests in each browser shard. The explicit December 390×844
Japanese cases passed with both engines. Deploy (Production) #13 (6855) also
succeeded. The checkout and remote matched the tested revision.

- Verification: https://tc.snowmonkey.co.uk/buildConfiguration/SideBadger_AllChecks/6854
- Deployment: https://tc.snowmonkey.co.uk/buildConfiguration/SideBadger_DeployProduction/6855

Status: dev-complete; no remaining work. Remove this completed task in a separate
follow-up commit; durable diagnostic guidance is in `docs/ci.md`.
