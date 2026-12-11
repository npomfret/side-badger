# Deliver the Side Badger ChatGPT plugin

Side Badger is the only real tenant. Its ChatGPT plugin must carry Side Badger's
identity and connect to its own account and application domain. A package exists,
but installed-client acceptance and public submission are still incomplete.

## Ownership and existing implementation

This project owns `integrations/chatgpt/plugin.json`, `mcp.json`, its icon,
listing copy, website/support/legal links, publisher and submission details, and
`docs/chatgpt-plugin.md`. Keep tenant-specific work here.

The shared bill-splitter project owns MCP tools, OAuth and tenant isolation,
`integrations/skills/manage-shared-expenses/SKILL.md`, the existing
`npm run plugin:build` command and package validation. Its umbrella task is
`/Users/nickpomfret/projects/wl-bill-splitter/wl-bill-splitter_1/tasks/chatgpt-claude-mcp-plugins.md`.
Reuse these sources; do not copy the skill or fork the server here. No additional
tenant or onboarding framework is required for this release.

## Work

The shared implementation target now covers the complete end-user feature set,
including group organizers/admins within their own groups (user confirmation,
11 December 2026). Its staged implementation plan is
`/Users/nickpomfret/projects/wl-bill-splitter/wl-bill-splitter_1/tasks/chatgpt-mcp-user-feature-coverage.md`.
The first runtime increment is complete in shared source (`622ca9cd0`):
`get_group`, `get_expense` and `list_group_settlements` add group context, expense
detail and settlement history with matching shared skill guidance. Targeted
serial tests and independent reviews passed; deployment and live-client
acceptance were not performed. The current 0.2.1 ZIP predates that skill update
and still represents the earlier ten-tool baseline;
do not advertise planned capabilities until their tools, skill guidance and
verification are delivered. Future package releases must reconcile the feature
inventory, ordinary entry prompts and reviewer cases against the deployed tools.

### Start here

Work from `/Users/nickpomfret/projects/side-badger` for this tenant delivery task.
The readiness audit below is complete; its temporary agent ownership and no-test
restrictions have ended. The standing rule remains: targeted tests run serially,
one worker, with no other controlled test run active.

The next tenant increment is a package refresh: bump the existing manifest
version, reconcile listing/prompts/review cases with the thirteen implemented
tools and current shared skill, then rebuild and inspect the archive using the
shared packager. Keep unsupported lifecycle capabilities out of the listing.
The existing 0.2.1 ZIP remains evidence of the earlier package only.

Before installed-client acceptance, coordinate release of shared commit
`622ca9cd0` through the bill-splitter deployment workflow and verify the actual
production tool inventory. Source on main does not prove that deployment happened.
The remaining transaction, group/member, collaboration and account/support
implementation stays in the shared coverage task; do not implement it here.

Publisher verification, privacy review, reviewer scenarios/demo and portal work
follow the delivery checklist. Keep credentials out of source and packages,
reuse the existing fixtures, and retain the publisher's separate submission/legal
declarations and release authorization before publication.

### Completed tenant readiness audit, 11 December 2026

- **Branding and assets:** No source mismatch found. `plugin.json` uses Side
  Badger for the display and developer names and the confirmed support address.
  Both icon references point to `assets/icon.png`; it and
  `public/images/icons/icon-512.png` are 512 × 512 and have SHA-256
  `db931b161cf36dc5c472e6f6b0482a63228b35078c7275783865accd3fbec9fa`.
  At audit time, before shared commit `622ca9cd0`, the 0.2.1 ZIP's manifest,
  MCP settings, icon and shared skill bytes matched their sources. The shared
  skill has since changed; bump and rebuild the package before testing that new
  workflow. Manifest identity is not verified publisher identity:
  the publisher must verify the intended OpenAI organization in the dashboard.
- **Copy and prompts:** No source-level mismatch found against the shared
  `integrations/skills/manage-shared-expenses/SKILL.md` for the advertised
  baseline, receipt formats, confirmation and recorded payments. This is not
  evidence that the deployed tools or installed clients successfully perform
  those flows. For the next package release, reconcile the listing, three entry
  prompts and five positive/three negative review cases with the deployed tool
  inventory and observed client behavior before changing capability claims.
- **MCP and OAuth:** No configuration mismatch found in public discovery.
  `mcp.json` names `https://app.sidebadger.me/api/mcp`; GET on that endpoint
  returned 405, while `/.well-known/oauth-protected-resource/api/mcp` returned
  200 and named that resource and `https://app.sidebadger.me` authorization
  server. `/.well-known/oauth-authorization-server` returned 200, matching the
  manifest's `/api/oauth/authorize` and `/api/oauth/token` endpoints and
  reporting CIMD support. These probes do not establish authenticated linking,
  deployed tool inventory, or installed-client behavior.
- **Website and legal:** The manifest's homepage, `/support/`, `/privacy/` and
  `/terms/` each returned HTTP 200. `/support/index.md` displays
  `support@sidebadger.me`; delivery to that address was not tested. The live
  app policy text endpoints for privacy and terms also returned 200; the site
  loads their content in the browser. The privacy text describes providers and
  receipt processing but does not name ChatGPT or OpenAI. Reachability does not
  establish privacy-content adequacy for connected ChatGPT use. Before release,
  the policy owner should assess disclosures for the actual integration and
  update the app-owned policy if needed; verify the rendered policy afterwards.
- **Verification boundaries:** Read-only HTTP, source and archive inspection;
  no tests, builds, credentials, account changes, fixtures or dashboard access.
  Publisher verification, policy adequacy and installed-client acceptance
  remain open. No package source, version or capability claim was changed.

### Delivery checklist

- [x] Refresh the existing tenant package using the shared builder. Current
  OpenAI guidance requires explicit authorization/token URLs even with CIMD.
  On 11 December 2026, live production discovery returned
  `https://app.sidebadger.me/api/oauth/authorize` and
  `https://app.sidebadger.me/api/oauth/token`. Bump the package version when
  changing its source and inspect the regenerated archive.
- [ ] Refresh the package after the landed read increment: bump the version,
  update supported listing/prompts/review cases, rebuild with the current shared
  skill and inspect ZIP/source parity. The completed 0.2.1 build above predates
  `get_group`, `get_expense` and `list_group_settlements`.
- [ ] Coordinate deployment of the implemented shared tools and verify the
  actual hosted inventory before testing the refreshed package in ChatGPT.
- [ ] Check Side Badger's name, icons, ordinary entry prompts, advertised
  capabilities and website/support/privacy/terms links against actual behavior.
  Confirm the publisher identity in the intended OpenAI organization rather
  than assuming the listing's developerName proves verification.
- [ ] Test the actual installed complete package on ChatGPT web, desktop and
  phone: OAuth, skill activation, reads/search/activity, receipt upload/scan,
  draft confirmation, saved expense with attachment and a recorded completed
  payment. Record exact package/server identity and observed results. A direct
  MCP call or installed skill file is not proof of full plugin acceptance.
- [ ] Reuse the reviewer fixtures already seeded on 8 November; recheck their
  current state before use. Keep credentials and private reviewer instructions
  outside Git and enter them only in secure review details. Run the existing
  five positive and three negative cases against that account and verify saved
  writes and balances in the app. Do not reseed merely to restart this task.
- [ ] Record and host the real reviewer walkthrough; retain the source recording
  and verify exported playback. Add its verified URL and accurate release notes
  to package source using the shared metadata validation. Recording settlements
  records payments already made; the integration does not move money.
- [ ] Confirm intended availability countries with the publisher; do not inherit
  ffs.guru's GB-only setting. Omission preserves existing targeting and an empty
  list removes restrictions, so neither is evidence of a country decision.
- [ ] Upload the final ZIP with its production MCP connection, complete the
  draft-specific domain challenge and OAuth, resolve metadata/skill/tool scan
  findings, and verify the saved package version, review cases, branding,
  targeting and authentication. Record exact plugin/App/submission IDs.
- [ ] Have the publisher complete the current legal declarations and submit;
  track actual In review, approval and publication separately. Publish only
  with release authorization, then verify the public installation and mobile
  receipt flow. Existing private acceptance is not public acceptance.

## Reference and evidence

Use `docs/chatgpt-plugin.md` for the tenant procedure and the shared
`docs/chatgpt-tenant-plugin-delivery.md` for packaging. The published
`/Users/nickpomfret/projects/fantasy-football/plugins/ffs-guru` and its builder
provide working reference metadata and release lessons; do not copy its App IDs,
no-auth configuration, countries or product claims.

Official package/submission references were checked on 11 December 2026:
- https://developers.openai.com/plugins/build/plugins
- https://developers.openai.com/plugins/deploy/submission

The source is now version 0.2.1, built with the canonical shared packager:

`npm run plugin:build -- --tenant-dir /Users/nickpomfret/projects/side-badger/integrations/chatgpt --out tmp/sidebadger-0.2.1.zip`

Passed: 4 entries, 42,805 bytes, metadata/assets validated and extracted ZIP
bytes checked against source. The artifact was copied to this repository's
ignored `tmp/chatgpt-submission/sidebadger-0.2.1.zip`.
`unzip -t /Users/nickpomfret/projects/side-badger/tmp/chatgpt-submission/sidebadger-0.2.1.zip`
passed; `unzip -Z1` confirmed only the two manifests, icon and shared skill.
`shasum -a 256` on both copies returned
`6df76b111fa334ee87589ad8bcf1226311e61f3235a6332dbc2b054f555ecb93`.
`git diff --check` passed. No site build/tests were needed for these package,
guide and task changes; the shared builder's targeted test/build evidence is in
its umbrella task. Public OAuth discovery was read; no
authenticated ChatGPT acceptance, dashboard upload, scan, submission or
publication has been performed by this task update.

Independent change and test-policy reviews reported No findings; reviewers ran
no tests or builds. Shared tests ran serially with one worker. Remaining work
above is tenant delivery, not another MCP server or skill implementation.
