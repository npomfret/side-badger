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
serial tests and independent reviews passed. Staging and production now run
`622ca9cd04ae`; authenticated tool discovery and live-client acceptance remain
open. The refreshed 0.2.2 ZIP bundles that skill update
and covers the thirteen-tool source inventory; the retained 0.2.1 ZIP represents
the earlier ten-tool baseline. Do not advertise planned capabilities until their
tools, skill guidance and verification are delivered. Future package releases must reconcile the feature
inventory, ordinary entry prompts and reviewer cases against the deployed tools.

### Start here

Work from `/Users/nickpomfret/projects/side-badger` for this tenant delivery task.
The readiness audit below is complete; its temporary agent ownership and no-test
restrictions have ended. The standing rule remains: targeted tests run serially,
one worker, with no other controlled test run active.

The package refresh is complete locally: version 0.2.2 reconciles the listing,
three entry prompts and five positive/three negative cases with the thirteen
implemented tools and current shared skill. The shared packager built and checked
the archive. The tool inventory is recorded in `docs/chatgpt-plugin.md`.
Unsupported lifecycle capabilities remain excluded. None of the proposed cases
has been executed against the refreshed package.

The shared release passed staging and production checks. The current package is
0.2.3, aligning its publisher with the existing verified Pomocorp identity.
The private staging installation/account-linking flow is open in Safari and
blocked on updated policy acceptance for the documented smoke-test account.
Finish that approved policy/OAuth flow, refresh its cached tools, then verify
actual skill activation/client behavior.
The complete production package 0.2.3 and authenticated production tool inventory
still need their own acceptance checks.
Source and deployment health do not establish those client results.
The remaining transaction, group/member, collaboration and account/support
implementation stays in the shared coverage task; do not implement it here.

The publishing account is already established: **nick-openai@snowmonkey.co.uk**,
organization **pomo corp**, **Default project**
(`proj_0LqMWe8YF0D391E28KWZleCW`), developer identity **Pomocorp**. Reuse the
account that published ffs.guru; do not ask the publisher to choose it again.
Its live portal setup was verified in Safari on 11 December 2026. Side Badger's
own saved draft/connection still needs setup and verification.

Privacy review, reviewer scenarios/demo and portal work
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
- [x] Refresh the package after the landed read increment: bump the version,
  update supported listing/prompts/review cases, rebuild with the current shared
  skill and inspect ZIP/source parity. The completed 0.2.1 build above predates
  `get_group`, `get_expense` and `list_group_settlements`.
- [ ] Coordinate deployment of the implemented shared tools and verify the
  actual hosted inventory before testing the refreshed package in ChatGPT.
  Deployment is complete: staging/production run `622ca9cd04ae`, all six
  checks pass. Authenticated `tools/list` remains unverified.
- [ ] Check Side Badger's name, icons, ordinary entry prompts, advertised
  capabilities and website/support/privacy/terms links against actual behavior.
  Verify the imported publisher on Side Badger's saved draft; the existing
  Pomocorp identity/account is verified below.
- [x] Identify and verify the existing publishing account, organization/project
  and developer identity from the administration record, ffs.guru procedure and
  live portal. The intended account is company-owned, separate from the
  Apple-linked personal testing account.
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
- [x] Confirm intended availability countries with the publisher; do not inherit
  ffs.guru's GB-only setting. Omission preserves existing targeting and an empty
  list removes restrictions. The publisher chose all available countries on
  11 December 2026; 0.2.2 explicitly sets `publication.countries: []`.
  Saved portal targeting still needs verification.
- [ ] Upload the final ZIP with its production MCP connection, complete the
  draft-specific domain challenge and OAuth, resolve metadata/skill/tool scan
  findings, and verify the saved package version, review cases, branding,
  targeting and authentication. Record exact plugin/App/submission IDs.
- [ ] Have the publisher complete the current legal declarations and submit;
  track actual In review, approval and publication separately. Publish only
  with release authorization, then verify the public installation and mobile
  receipt flow. Existing private acceptance is not public acceptance.

## Reference and evidence

### Package refresh, 11 December 2026

Version 0.2.2 adds group settings/permissions, stored expense detail/attachment
metadata and payment history to listing copy, entry prompts and review cases.
It includes the shared skill from commit `622ca9cd0`; no shared runtime or skill
source was changed here. Opening an expense does not download files, settings
remain read-only, and the receipt copy distinguishes upload storage from saving
the confirmed expense.

PASS from the shared repository:
`npm run plugin:build -- --tenant-dir /Users/nickpomfret/projects/side-badger/integrations/chatgpt --out tmp/sidebadger-0.2.2.zip --yes`
(rebuilt after the publisher's country decision).
The canonical builder validated metadata/assets and ZIP/source parity: four
entries, 43,553 bytes. Its structured evidence is
`tmp/logs/plugin-package/build-1796996038560-21097.log` there. The artifact was
copied to this repository's `tmp/chatgpt-submission/sidebadger-0.2.2.zip`.
PASS `unzip -t tmp/chatgpt-submission/sidebadger-0.2.2.zip`;
`unzip -Z1` contains only `assets/icon.png`, `mcp.json`, `plugin.json` and
`skills/manage-shared-expenses/SKILL.md`. SHA-256 of both archive copies:
`330b1b250b51753f34262fe1737825ffd88e0cad740a75e57bb1b5b69735a86f`.

The initial read-only shared `scripts/deploy/release.sh plan production`
returned BLOCKED (exit 1): both hosts ran `3c3287c9dc58`, with nothing newer
to promote. The supported release workflow then succeeded:

- PASS `scripts/deploy/release.sh staging 622ca9cd0` (200 seconds), with all six
  version/liveness/OAuth/MCP-authentication/homepage/operational-status checks.
- PASS `scripts/deploy/release.sh plan production`: SIMPLE, 11 commits,
  no migrations, deployment/settings or bootstrap-data changes.
- PASS `scripts/deploy/release.sh production` (553 seconds): identical staging
  image content, pre-deploy backup and off-host upload, no migrations to run,
  rollout and all six production checks. Both environments now report
  `622ca9cd04ae08db827147c3808d464decdd312b`.

Evidence in the shared repository: staging
`tmp/logs/release-20261211T133341Z-19893.log`, plan
`tmp/logs/release-20261211T133713Z-25016.log` and
`tmp/release-plans/3c3287c9dc58..622ca9cd04ae.txt`, production
`tmp/logs/release-20261211T133728Z-26162.log`. The production backup is
`/srv/billsplit-production-backups/billsplit-production/20261211T134605Z`.
These checks establish the deployed revision and health, not authenticated
tool discovery, account linking or execution of the proposed client cases.

The connected WebStorm inspection server rejected the tenant manifest as outside
its active project, so IDE inspections were unavailable; canonical package
validation passed. No site source or application tests changed, and no site
build or test suite was run for this metadata/archive increment. Client cases,
publisher verification, policy adequacy, recording and portal actions remain
open. All available countries were explicitly selected by the publisher and
encoded as an empty country list; saved portal targeting remains unverified.

Fresh policy checks fetched the app's current privacy Markdown and verified it
renders on the public `/privacy/` page in Chrome. Sections 2.3 and 4.5 already
describe integration data, external assistants receiving permitted account/group
information, authorised actions, external-provider terms and revocation limits;
section 4.2 covers receipt processing. Publisher assessment remains open; a
missing named OpenAI reference alone is not evidence of a required policy edit.
The support Markdown again shows the confirmed contact address. Captures are
`tmp/chatgpt-submission/privacy-policy-20261211.md` and
`tmp/chatgpt-submission/support-20261211.md` (uncommitted).

Plugin discovery and the signed-in Chrome account's directory search returned
no Side Badger connection. Native ChatGPT automation was refused by the computer
tool. Version 0.2.2 was not installed and no client cases were run; acceptance
needs the intended account and existing development connection or a supported
installation of this exact package. No duplicate private plugin was created.
The earlier account question is resolved by the existing records and live portal
verification below.

Independent change review found no substantive issues in the metadata, proposed
cases, source inventory or final deployment evidence. The reviewer independently
compared all four ZIP entries with current sources and confirmed the archive hash.
PASS `git diff --check`. No tests or builds were delegated.

### Existing publisher account, 11 December 2026

The user directed reuse of the account that already published ffs.guru.
`/Users/nickpomfret/projects/google-workspace/docs/administration-history.md`
identifies `nick-openai@snowmonkey.co.uk` as the company publishing account;
`/Users/nickpomfret/projects/fantasy-football/plugins/ffs-guru/README.md`
documents the verified Pomocorp identity and separate Apple-linked private
testing account. Safari's existing authenticated portal session confirmed that
email, pomo corp organization, Default project
(`proj_0LqMWe8YF0D391E28KWZleCW`), and ffs.guru 0.6.40 Published / Listed
publicly with developer Pomocorp and no metadata/skill findings. The selected
project's plugin list showed ffs.guru, with no Side Badger draft listed.
No new login, account, identity or draft was created; no upload or publication
action was taken. The existing public ffs.guru App and plugin stay unchanged.

Side Badger 0.2.3 sets `author.name` and `developerName` to Pomocorp, preserving
Side Badger's display name, assets, support/legal URLs, OAuth connection,
thirteen-tool cases and all-country targeting. Recheck the identity imported
into its own eventual saved draft. Account discovery does not complete
Side Badger OAuth, authenticated tools/list, installed-package cases or demo.

PASS from the shared repository:
`npm run plugin:build -- --tenant-dir /Users/nickpomfret/projects/side-badger/integrations/chatgpt --out tmp/sidebadger-0.2.3.zip`.
The builder validated metadata/assets and ZIP/source parity: four entries,
43,575 bytes; log `tmp/logs/plugin-package/build-1797006546025-82343.log`.
Both archive copies have SHA-256
`5e3533ae6b7d962dc3853f76816dc66942471208cd77644c2ec84535e242d214`.
PASS `unzip -t tmp/chatgpt-submission/sidebadger-0.2.3.zip` and
`git diff --check`. Independent review reported no substantive findings and
independently compared all four ZIP entries with current source bytes. No tests
or builds were delegated; no site source/tests changed, so no site suite ran.

### Existing private test plugin, 11 December 2026

Safari's personal ChatGPT session contains **Side Badger Staging**,
`plugin_asdk_app_6ad8c06a6eb081919651ec7f42035b29`, App
`asdk_app_6ad8c06a6eb081919651ec7f42035b29`. The personal-plugin listing and
source reader confirmed USER scope / PRIVATE audience, version 1.0.0, and only
`.app.json` plus `.codex-plugin/plugin.json`, with no skill. Plugin permission
inspection and Safari both showed it was not installed. Its App dialog displayed
six cached tools: `list_groups`, `list_group_members`, `list_group_expenses`,
`get_group_balances`, `create_expense`, `record_settlement`.

An independent review found no substantive issues in the prepared private
skill-only overlay. It uses the existing V1 manifest to retain its complete
App-owned presentation, including `defaultPrompt: null`; only version 1.0.1
and `skills: ./skills/` change. No new helper was written. The checked ffs.guru
private-packaging helper assumes root/legacy manifests and a colocated skill
source absent here, so basic ZIP assembly was used for these two files only.
The public 0.2.3 ZIP remains separate and contains no App binding.

The guarded Plugin Creator update succeeded from
`PluginRelease_70541e5fa234819189566423e369b6ab` to
`pluginrel_6b1c25fbed2881919b0c6baf61b04368`, version 1.0.1. Source readback
confirmed unchanged `.app.json`, manifest presentation, name, USER/PRIVATE
scope/audience, and the new skill. `cmp` between the saved skill readback and
shared source passed. Safari visibly shows one App, one skill and version 1.0.1.
Ignored evidence is `tmp/chatgpt-submission/sidebadger-private-before.json`,
`sidebadger-private-after.json`, `sidebadger-private-readback-SKILL.md` and
`sidebadger-private-1.0.1.zip` in that directory; `unzip -t` passed.

The user approved installation for staging rehearsal. The existing plugin's
Install plugin / Connect Side Badger Staging flow opened the actual staging
OAuth login, requesting `groups expenses` with resource
`https://staging.sidebadger.me/api/mcp` and ChatGPT's CIMD client. The documented
`prod-test-user-1@snowmonkey.co.uk` staging fixture from the shared
`packages/smoke-tests/README.md` signed in successfully. Remember me stayed off
and Safari's password-save offer was declined.

Account linking is blocked by **Accept Updated Policies**, with zero of three
accepted. Current staging policies are Cookie Policy (16 November 2026), Privacy
Policy (18 November 2026) and Terms of Service (18 November 2026). Public text
captures are `tmp/chatgpt-submission/staging-cookies-20261211.md`,
`staging-privacy-20261211.md` and `staging-terms-20261211.md` in that directory.
No policy was accepted, OAuth grant completed, refreshed tool list obtained or
client scenario run. Installation is not yet verified complete. Computer Use
requires action-time confirmation before accepting a binding agreement, so the
owner must approve accepting these updated policies for the staging test account.
The pending OAuth tab remains open in Safari. No duplicate plugin or public draft
was created, and no country setting was changed online.

### Earlier 0.2.1 package

Use `docs/chatgpt-plugin.md` for the tenant procedure and the shared
`docs/chatgpt-tenant-plugin-delivery.md` for packaging. The published
`/Users/nickpomfret/projects/fantasy-football/plugins/ffs-guru` and its builder
provide working reference metadata and release lessons; do not copy its App IDs,
no-auth configuration, countries or product claims.

Official package/submission references were checked on 11 December 2026:
- https://developers.openai.com/plugins/build/plugins
- https://developers.openai.com/plugins/deploy/submission

The earlier source version 0.2.1 was built with the canonical shared packager:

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
