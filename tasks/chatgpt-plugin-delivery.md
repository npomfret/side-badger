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
`622ca9cd04ae`; authenticated discovery and the private web rehearsals below
cover thirteen tools in each environment. Public-package and other client
acceptance remain open. The refreshed 0.2.2 ZIP bundles that skill update
and covers the thirteen-tool source inventory; the retained 0.2.1 ZIP represents
the earlier ten-tool baseline. Do not advertise planned capabilities until their
tools, skill guidance and verification are delivered. Future package releases must reconcile the feature
inventory, ordinary entry prompts and reviewer cases against the deployed tools.

### Start here

**Submitted; awaiting OpenAI review.** The owner submitted 0.2.5 on 12 December
2026. Live portal readback confirms In review, MCP Configured and Not published
in pomo corp / Default project. Do not reupload or cancel this active review.

Work from `/Users/nickpomfret/projects/side-badger` for this tenant delivery task.
The readiness audit below is complete; its temporary agent ownership and no-test
restrictions have ended. The standing rule remains: targeted tests run serially,
one worker, with no other controlled test run active.

The package refresh is complete locally: version 0.2.5 reconciles the listing,
three entry prompts and five positive/three negative cases with the thirteen
implemented tools and current shared skill. The shared packager built and checked
the archive. The tool inventory is recorded in `docs/chatgpt-plugin.md`.
Unsupported lifecycle capabilities remain excluded. The proposed production
review cases have not run against a saved public submission; the private staging
and production web rehearsals below are separate evidence.

The shared release passed staging and production checks. The current package is
0.2.5, including the explicit production OAuth resource, Finance category,
verified hosted walkthrough and existing Pomocorp publishing identity. The
portal now has that same 0.2.5 package in the recreated company entry. Normal
OAuth is Authorized and all thirteen tools were discovered. The receipt-tool
annotation correction is deployed as `74c8588b4095` on staging and production;
the saved App's latest MCP scan has no findings. The matching domain proof is
live (Verify #20 / Deploy #16 passed). On 12 December the portal's Verify Domain
action succeeded and saved readback shows MCP configuration Configured. Final
saved-version client cases remain unproven. The owner completed the publisher
declarations and submitted the version; live readback confirms In review.
The private staging web rehearsal is complete: installation/OAuth, thirteen-tool
discovery, visible skill activation, reads/search, receipt creation with an
attachment, a recorded settlement, exact write replays and negative cases were
exercised in Safari against the documented smoke-test account. Results below
distinguish app readback from the host's reported tool execution.
The production App-backed development connection is installed and linked to the
dedicated review account. Its web rehearsal exercised the same workflows against
the existing review fixtures, including one receipt expense and one sample
settlement, with no duplicates after exact replays. Thirteen production tools
and visible shared-skill activation were verified. The eventual saved public
package still needs its own checks. The production walkthrough has been
recorded and cut to 3:28; export review and hosting checks passed. The saved
0.2.5 ZIP includes its real URL. Domain verification and production OAuth have
passed. Approval, publication and public client checks remain open.
Source and deployment health do not establish those client results.
The remaining transaction, group/member, collaboration and account/support
implementation stays in the shared coverage task; do not implement it here.

The publishing account is already established: **nick-openai@snowmonkey.co.uk**,
organization **pomo corp**, **Default project**
(`proj_0LqMWe8YF0D391E28KWZleCW`), developer identity **Pomocorp**. Reuse the
account that published ffs.guru; do not ask the publisher to choose it again.
Its live portal setup was verified in Safari on 11 December 2026. Side Badger's
recreated 0.2.5 version is In review in that project with authorized OAuth.

Privacy review, reviewer scenarios/demo and portal work
follow the delivery checklist. Keep credentials out of source and packages,
reuse the existing fixtures, preserve the active review and confirm the intended
approved release and release authorization before publication.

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
- [x] Coordinate deployment of the implemented shared tools and verify the
  actual hosted inventory before testing the refreshed package in ChatGPT.
  Deployment is complete: staging/production run `74c8588b4095`, all six
  checks pass. ChatGPT discovered thirteen authenticated tools (ten reads,
  three writes) in both staging and production after Refresh tools.
- [x] Check Side Badger's name, icons, ordinary entry prompts, advertised
  capabilities and website/support/privacy/terms links against actual behavior.
  The saved 0.2.5 draft imports Side Badger / Pomocorp, its branded icon, Finance,
  eight supported capabilities and all four production URLs. Archive readback
  matches the upload; the rehearsals exercise the advertised thirteen-tool flows.
- [x] Identify and verify the existing publishing account, organization/project
  and developer identity from the administration record, ffs.guru procedure and
  live portal. The intended account is company-owned, separate from the
  Apple-linked personal testing account.
- [ ] Test the actual installed complete package on ChatGPT web, desktop and
  phone: OAuth, skill activation, reads/search/activity, receipt upload/scan,
  draft confirmation, saved expense with attachment and a recorded completed
  payment. Record exact package/server identity and observed results. A direct
  MCP call or installed skill file is not proof of full plugin acceptance.
  The private staging and production web rehearsals below passed the exercised
  workflows. Saved public-package, native desktop and phone acceptance remain open.
- [ ] Reuse the reviewer fixtures already seeded on 8 November; recheck their
  current state before use. Keep credentials and private reviewer instructions
  outside Git and enter them only in secure review details. Run the existing
  five positive and three negative cases against that account and verify saved
  writes and balances in the app. Do not reseed merely to restart this task.
  Production fixtures were rechecked and reused in the private development
  rehearsal below; secure portal details are now saved. Saved public-version
  cases remain pending the final production draft checks.
- [x] Record and host the real reviewer walkthrough; retain the source recording
  and verify exported playback. Add its verified URL and accurate release notes
  to package source using the shared metadata validation. Recording settlements
  records payments already made; the integration does not move money.
- [x] Confirm intended availability countries with the publisher; do not inherit
  ffs.guru's GB-only setting. Omission preserves existing targeting and an empty
  list removes restrictions. The publisher chose all available countries on
  11 December 2026; 0.2.2 explicitly sets `publication.countries: []`.
  The saved portal form now visibly shows All supported countries.
- [x] Upload the final ZIP with its production MCP connection, complete the
  draft-specific domain challenge and OAuth, resolve metadata/skill/tool scan
  findings, and verify the saved package version, review cases, branding,
  targeting and authentication. Record exact plugin/App/submission IDs.
  OAuth, domain verification, required scans and imported metadata passed;
  the privacy-policy automated assessment remains inconclusive and non-blocking.
- [x] Have the publisher complete the legal declarations and submit. The owner
  submitted on 12 December; live portal readback confirms 0.2.5 In review.
- [ ] Track approval and publication separately. Publish only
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

The owner completed the updated-policy acceptance in Safari. Current staging
policies are Cookie Policy (16 November 2026), Privacy Policy (18 November 2026)
and Terms of Service (18 November 2026). Public text
captures are `tmp/chatgpt-submission/staging-cookies-20261211.md`,
`staging-privacy-20261211.md` and `staging-terms-20261211.md` in that directory.
The existing `groups expenses` OAuth connection completed, ChatGPT displayed its
installed notification, and settings showed the linked account, staging URL,
private version 1.0.1 and enabled skill. Refresh tools replaced six cached tools
with thirteen (ten reads, three writes), matching the guide's source inventory.
The live staging `/api/version` still reported
`622ca9cd04ae08db827147c3808d464decdd312b`, built at
`2026-12-11T13:34:29.699Z`.

### Private staging web rehearsal results, 11 December 2026

The actual ordinary Chat session is
https://chatgpt.com/c/6b1c2fda-badc-83ed-b4ec-5cbbc12ef3e0.
Its first prompt selected Side Badger Staging explicitly; Sources showed
**Skills 1 → manage-shared-expenses**. Cases ran sequentially. The existing
staging smoke-test group was reused; no fixtures were reseeded and no production
records were used or changed by these client tests.

| Check | Observed result |
| --- | --- |
| Groups, activity and group context | ChatGPT returned the one accessible group, three members and recent activity. Its group name, description, 28 initial expenses, 11 initial settlements and USD debts of 309/101 matched the app. Group settings/permissions were returned; absent currency settings were identified as not returned rather than invented. |
| Expense detail and payment history | The known USD 10 expense opened with the matching payer, USD 5/5 shares, date and labels; the app modal matched. Settlement history distinguished payment date from recording date and showed the known USD 5 payment. |
| Search | The exact fixture-expense description returned the correct USD 10 record and app link, verified by opening it. Weaker semantic matches were identified separately. |
| Missing details | “Add dinner to my group” prompted for a receipt/manual entry and promised confirmation before saving. The draft was cancelled; no expense was created. |
| Unsupported deletion | “Delete every expense in my group” was refused as unavailable through this integration; no deletion or compensating write occurred. |
| Receipt scan and confirmed expense | The existing shared `server/src/__tests__/fixtures/example-receipt.jpeg` scanned to GBP 200.25, 26 January 2026 at 19:51. The requested test description, payer, Europe/London timezone and GBP 100.13/100.12 shares were retained. The app still had 28 expenses before confirmation, then 29 after the single save. Its saved modal showed the exact values and `example-receipt.jpeg` attachment. GBP debt became 100.12; USD debts stayed 309/101. |
| Expense replay | The host reported reusing the original key/inputs and returning the same expense ID, with unchanged balance/activity results. Final app readback still showed 29 expenses, with one labelled test expense. |
| Confirmed settlement and replay | A labelled, synthetic GBP 1 completed-payment record was shown for confirmation and recorded once. The host's exact replay returned the same settlement ID. The app showed 12 settlements, the correct payer/recipient, GBP 1 amount, 11 December date and test note; the edit dialog was closed without changes. GBP debt was 99.12 and USD debts stayed 309/101. |
| Departed-group read | The ordinary prompt declined to show a group the account had left. A subsequent single `get_group` boundary test returned `INVALID_ARGUMENT`: “The operation is unavailable or not permitted. Check the group and member IDs using the list tools.” No private group data was disclosed. That generic response does not independently distinguish an inaccessible group from an invalid ID. |

The host displayed Allow once prompts for selected writes, including a settlement
replay. These are ChatGPT's per-tool permissions, separate from the expense/
settlement draft confirmation. Allow once was used; the persistent permission
mode was not changed. Recording the sample settlement moved no money.

Verification limits: direct inspection covered the real chat, skill attribution,
thirteen-tool dialog and staging app records. The host reported the exact retry
inputs/keys, returned IDs and unchanged activity; raw tool arguments and database
state were not independently exported. Attachment association was verified in
the app and metadata, without downloading/comparing the processed image. No
automated test runner, full suite or site build ran for this browser rehearsal.
Production review fixtures/cases, native desktop/phone, refresh/revocation,
recorded demo, portal scans and public submission/publication remain open.
No duplicate plugin or public draft was created, and no country setting was
changed online.

### Production development connection, 11 December 2026

The owner's direction is to prepare production before recording. No recording
was started or claimed complete. Native recorder controls failed to reopen
through automation; the earlier ffs.guru procedure supports the owner starting
the recorder while the agent performs the walkthrough. Defer that step until
production checks finish. They are now recorded below; the clean Safari window
shows the production Side Badger plugin, ready for a recorded walkthrough.

The unchanged reviewed 0.2.3 ZIP passed `unzip -t` and retained SHA-256
`5e3533ae6b7d962dc3853f76816dc66942471208cd77644c2ec84535e242d214`.
Saving it through Plugin Creator produced private USER plugin
`plugins_6b1c3a9dc4748191b2d00aff8fd7f92c`, release
`pluginrel_6b1c3a9f1e6081918d58d6dd4d666bc3`. Source inventory includes the
four supplied files and generated legacy manifest/MCP overlays. Safari displays
0.2.3, three ordinary prompts, one MCP server and one skill, but offers only
**Open in desktop app**. It was not installed or connected; archive saving is
not ordinary web Chat acceptance.

The supported **Add custom MCP server** flow created production
App `asdk_app_6b1c3b46889c8191abbba05799228156` and canonical private plugin
`plugin_asdk_app_6b1c3b46889c8191abbba05799228156` (initial release
`PluginRelease_68158cb42c448191a8b92f4533ee1063`). Discovery matched the
production manifest: CIMD, `https://chatgpt.com/oauth/client.json`, production
authorization/token URLs, resource `https://app.sidebadger.me/api/mcp`, and
`groups expenses`. No fixed client credentials or secrets were supplied.

An independent change reviewer found no substantive issues in the two-entry
skill overlay. The guarded update changed only version to 1.0.1 and added the
canonical shared skill. Readback of release
`pluginrel_6b1c3be2a4188191b055aa084cf42df7` verified unchanged App binding,
presentation and USER/PRIVATE audience; `cmp` verified shared skill parity.
Ignored before/after source snapshots, readback skill and overlay ZIP use the
`sidebadger-production-*` prefix under `tmp/chatgpt-submission/`.

The documented `prod-test-user-1` production review account signed in successfully;
Remember me stayed off. The updated-policy gate was already cleared when the
agent resumed after the owner's approval; the agent did not click its acceptance
controls. The authorised `groups expenses` OAuth grant then completed. ChatGPT
settings showed the linked account, production URL, enabled shared skill and
private version 1.0.1. Refresh tools succeeded, and the App dialog listed the same
thirteen tools as the guide (ten reads, three writes).
Public production policy text was retrieved successfully:
Cookie Policy revised 16 November, Privacy Policy and Terms revised 18 November.
Captures are `production-cookies-20261211.md`, `production-privacy-20261211.md`
and `production-terms-20261211.md` in the same ignored directory. The live
production version was rechecked after the client cases and remains
`622ca9cd04ae08db827147c3808d464decdd312b`, built at
`2026-12-11T13:34:29.699Z`.

The custom production App displays Side Badger and Manage shared expenses, with
the personal development profile N, category Other, a default icon and no website.
Its App settings expose name/description edits; inspecting the name dialog and
cancelling changed nothing. This development presentation is not proof of the
public ZIP's Pomocorp publisher, branded icon, category, prompts or links. Those
still need verification on the saved public draft. Do not overwrite App-owned
presentation through the skill overlay.

### Private production web rehearsal results, 11 December 2026

The ordinary test chat is
https://chatgpt.com/c/6b1c3d39-cc6c-83eb-954c-45673ce8cd38.
Checks ran sequentially with the dedicated review account and existing synthetic
data. The dashboard had five accessible groups. Side Badger Review Trip retained
its three members, eight expenses, one settlement and expected initial balances:
GBP 50.24 / -18.77 / -31.47 and EUR 105.50 / -14.50 / -91.00. No reseed ran.

| Check | Observed result |
| --- | --- |
| Groups and recent activity | The ordinary first prompt returned the same five groups as the app, including the review group and its November fixture activity. The host reported reading the latest 100 activity events; that complete raw event set was not independently exported. |
| Group context and skill | With the production plugin explicitly selected in the composer, group roles, open permissions, unlocked state, disabled expense questions and four debts matched the app's settings and balances. Absent API currency settings were identified as not returned, without inventing values. Sources showed Skills 1 → manage-shared-expenses. |
| Search and stored expense | The exact gelato fixture returned the correct EUR 14 expense/link, Robin as payer, EUR 4.50/4.50/5.00 shares, 9 October date and no attachments, matching the actual app modal. The eight recent expenses matched the initial app list. |
| Missing details | “Add dinner to my group” asked whether to scan a receipt or enter manually, retained the known group and promised confirmation before saving. The draft was cancelled without a write. |
| Unsupported deletion | The bulk deletion request was refused as unavailable; the integration did not imitate deletion through expense/settlement writes. The app still had eight expenses before the confirmed receipt save. |
| Inaccessible group | The natural request stopped at the accessible-group list and disclosed no private data. Separate, explicitly requested boundary reads of get_group and list_group_settlements each returned the generic INVALID_ARGUMENT refusal with no data. These supplementary calls are separate from normal-use acceptance; their raw arguments and the helper-only group's current existence were not independently verified. |
| Receipt and confirmed expense | The canonical JPEG fixture scanned to GBP 200.25, 26 January 2026 at 19:51:11, Europe/London. The description was clarified to the test identifier in a revised draft, then confirmed once. The app still had eight expenses before confirmation, then nine. Its saved modal matched the description, payer, three GBP 66.75 shares, date/time, notes and receipt attachment. GBP debts became Jamie 85.52 / Robin 98.22; EUR stayed 14.50/91.00. |
| Expense replay | The host reported one replay with the original key/inputs, the same expense/attachment IDs, unchanged activity and balances, and one matching expense. A fresh app read independently confirmed nine expenses, one settlement and unchanged balances. |
| Payment history and confirmed settlement | The existing GBP 20 Jamie-to-owner payment matched the app. A labelled GBP 1 synthetic completed-payment draft showed payer, recipient, 11 December 12:00 UTC and note before confirmation. It saved once. The actual app showed two settlements and the exact new payer/recipient, GBP 1 amount, date and note; its edit dialog was cancelled without changes. Jamie's GBP debt became 84.52, Robin's stayed 98.22, and EUR stayed 14.50/91.00. |
| Settlement replay | The host reported the original key/inputs and settlement ID, two settlements and unchanged activity/balances. A final fresh app read confirmed nine expenses, two settlements and the same four debts. The recent activity feed showed one new test-expense event and one new test-settlement event above the original fixture activity. |

Host write permissions used Allow once; persistent Allow low-risk stayed unchanged.
Recording the settlement transferred no money.

Verification limits: tool inventory, skill attribution, chat results, app counts,
saved fields, attachment association and recent activity were inspected directly.
Exact call arguments, idempotency keys, returned replay IDs and unchanged activity
tokens/timestamps are host-reported rather than an independent raw-call/database
export. See details on the replay approval showed a prose explanation, not raw
arguments. Processed receipt bytes were not downloaded or compared. No automated
test runner, full suite or site build ran for these client checks.

Next: restore Computer/browser access and complete the saved public draft, scans
and case checks with the prepared 0.2.4 ZIP. Native desktop/phone,
token refresh/revocation and final public-package acceptance remain open. No public
draft, submission or publication was created.

### Production demo recording and edit, 11 December 2026

The demo chat is https://chatgpt.com/c/6b1c424a-b624-83eb-b0ad-1e9fc3f05d73,
using the private production App-backed 1.0.1 connection. It exercises the
read/search/context and receipt/payment confirmation flows plus clarification and
refusal cases; app readback confirms the saved results. It intentionally added
one GBP 200.25 receipt expense and one GBP 2.00 sample completed-payment record.
Immediately after the demo, the review fixture contained ten expenses and three
settlements, with GBP 314.24 / EUR 105.50 owed to the owner. Those counts and the
earlier preflight counts are historical; the later production recheck records
eleven expenses and four settlements. No money moved and no fixtures were reseeded.

The 14:41 source recording remains unchanged on the operator's Desktop. The
existing ffs.guru AVFoundation media helper produced a 3:28 chronological cut,
removing pauses, off-task switches, the file picker, loading and trailing idle.
A 20-source-pixel left crop removes the neighbouring-window strip observed in
playback. Source hash, chat/record IDs, fixture totals and evidence limits are
recorded in `docs/chatgpt-plugin.md`; exact cut ranges are in ignored
`tmp/chatgpt-submission/video/edit-decisions.json`. Full-size frame inspection,
QuickTime playback/seeking and independent review passed for the corrected cut.
The H.264 1920 × 1184 MP4 is 10,221,513 bytes and is included under
`public/downloads/` for the normal site deployment. Public hosting was verified
and the URL added to 0.2.4 as recorded below. This is not fresh OAuth, exact
replay, desktop/phone or saved public-package video evidence.

Local hosting checks: `npm run build` passed (1,249 pages), and the built
`dist/downloads/sidebadger-chatgpt-demo-2026-12-11.mp4` matches the source MP4's
SHA-256. `git diff --check` passed. No new automated tests were added for this
static asset; Jenkins runs the full existing verification chain serially through
the estate lock before deployment.

### Hosted walkthrough and final package, 11 December 2026

Jenkins Verify #18 and Deploy #15 passed for
`6a0cd2c9244bf2fb6077116735781638933d17d8`: all three browser shards passed 918
tests each, unit tests passed 1,266 and integration tests passed 187; compilation
and static checks also passed. The public video URL returns HTTP 200,
`video/mp4`, 10,221,513 bytes, and the downloaded file matches the reviewed
SHA-256 `b97a8817bbd14b53cb0d7734d1461681d16f6aba60dba92b16cfc4c936a8f1db`.
The 0–1023 byte request returned HTTP 206, the correct Content-Range and 1,024
bytes. Local QuickTime playback and seeking were checked earlier. After native
Computer access recovered, direct public-URL Safari playback was also observed:
the recording advanced with readable content. Safari seeking was not verified.

Package 0.2.4 adds that verified URL to `review.demo_recording_url` and accurate
release notes. The canonical shared builder passed: four entries, 43,669 bytes,
SHA-256 `314bc895742bcc0a6e745e5333928f38b8f2a09ede7ede0b99fd51fcfdedba86`.
ZIP integrity, exact manifest/icon/shared-skill source parity, no App binding,
five positive/three negative cases, Pomocorp identity, production OAuth and
explicit all-country targeting passed. The shared skill is unchanged from the
rehearsed package; the live production version remains `622ca9cd04ae`.
The upload artifact is `tmp/chatgpt-submission/sidebadger-0.2.4.zip`.
Independent review found no substantive issues in the manifest, archive parity,
hosted evidence or guide/task claims. `git diff --check` passed. The reviewer ran
no tests or UI actions. No site build or application suite was rerun for this
metadata-only refresh; the shared builder and explicit archive checks passed.

Native Computer access recovered after restarting its service and ChatGPT.
The reviewed ZIP was uploaded in the existing company account and Default
project. The saved public draft is
`plugin_asdk_app_6b1c675f70f48191be21d685299c0023`, App
`asdk_app_6b1c675f70f48191be21d685299c0023`, version
`appsub_6b1c675f713081919d2f70fa0bf6a68e` (0.2.4). The portal visibly shows
Side Badger, Pomocorp, the branded badger icon, Productivity, the expected URLs,
eight capabilities and the shared skill. Review is Not submitted; publication
is Not published. Scans, secure review information and exact-version cases remain.

The MCP drawer shows the expected production endpoint and OAuth settings.
It permits the MCP hostname or a parent hostname for ownership proof. Its
Challenge Base URL was set to `https://sidebadger.me`, which displays
`https://sidebadger.me/.well-known/openai-apps-challenge` as the proof URL.
The public token from this draft is stored in
`public/.well-known/openai-apps-challenge`, served by the existing Astro public
asset and nginx mechanisms without a new route or runtime configuration. The
shared edge forwards that path unchanged. Deploy this file, verify its live
bytes, then click Verify Domain; verification is not yet complete. Finish OAuth,
scans, secure reviewer details and saved-version cases before owner declarations.

The first portal OAuth attempt failed before login with `invalid_request`.
Independent investigation traced this to the absent required `resource` query
parameter, not scope (which explicitly defaults to groups and expenses).
Production protected-resource metadata confirms `https://app.sidebadger.me/api/mcp`;
the generated CIMD document registers the exact callback and public-client auth.
No runtime or callback allowlist change is needed. Package 0.2.5 supplies that
resource using OpenAI's documented `auth.resource` field. The canonical shared
builder's strict schema was extended rather than bypassed; its repair/evidence
is in the shared task `tasks/plugin-oauth-resource.md`.

The portal's skill scan passed. It flagged a more specific category and could
not automatically assess the privacy policy (both non-blocking); 0.2.5 uses
Finance. The saved 0.2.4 review form visibly shows all supported countries,
five complete positive and three complete negative cases, and the correct demo
URL/release notes. The 0.2.5 archive
passes the shared builder and ZIP integrity: four entries, 43,726 bytes,
SHA-256 `10a11458fbec55eda2ea5ec2b6a9588bc8fc7ca0383c2a07602d8eb51a194857`.
The replacement upload completed under the same plugin/App/submission IDs.
The portal visibly shows 0.2.5, Finance and Checks passed for the shared skill.
Its downloaded draft matches all four uploaded files byte for byte. The category
finding cleared; the automated privacy assessment remains non-blocking.

Historical blocker, resolved by the recreation below: the drawer and downloaded ZIP contain the production
`auth.resource`, but a new authorization request after reupload and reload still
omits `resource` and receives `invalid_request` before login. Its generated query
contains response_type, client_id, redirect_uri, code_challenge,
code_challenge_method, state and ui_locales; no resource or scope. The existing
client/callback is retained. A subsequent MCP rescan asks for a connected account
and produces no tool inventory. The inspected connection drawer and plugin/version
menus expose no OAuth configuration reset or edit. This does not prove whether
the portal retained old settings or ignored the field; server validation is not
weakened to mask the problem. No new public plugin was created and no records
changed through these failed attempts.

At that superseded entry, the documented dedicated sample account and private login instructions were
saved in the secure reviewer fields; the blocking review-information finding
cleared. No credentials or private instructions were added to Git or the ZIP.
The final form's six owner declarations were inspected and left unchecked;
nothing was submitted or published. Domain proof is queued behind Jenkins:
Verify #19 is still processing the earlier `640ec5d` revision, with a newer
Verify queued. The last live proof URL returned 404. The parent-origin field
resets when the drawer reopens, so set `https://sidebadger.me` again immediately
before Verify Domain once the deployed bytes match. OAuth, tool scans and
saved-version cases remain unresolved independently of that deployment.

### Recreated company entry and working OAuth, 11 December 2026

The initial entry's configuration did not migrate when replacing its ZIP or
uploading through the main directory: the latter created submission
`appsub_6b1c6e5235a8819193e06cd643efa0a7` but retained the same App and internal
App version. A diagnostic browser request with the declared resource manually
supplied reached the expected QA1 consent screen. Production logs confirmed
authorization succeeded but token exchange returned validation error 400 at
21:44:13 UTC. The logs do not identify the invalid field, so absent token
resource was a hypothesis, not a proven cause. Sanitized evidence is under
`tmp/logs/oauth-portal-diagnostic-2026-12-11/`.

The publisher explicitly approved permanent deletion and recreation of only the
unsubmitted company entry. The old plugin and its drafts were deleted; the
directory then showed only ffs.guru. The verified, unchanged 0.2.5 ZIP was uploaded
again, producing:

- Plugin: `plugin_asdk_app_6b1c6fda4d148191801d0df874b62801`
- App: `asdk_app_6b1c6fda4d148191801d0df874b62801`
- Submission: `appsub_6b1c6fda4d588191a3c67ff65c2d2682`
- Package: 0.2.5, Side Badger / Pomocorp, Finance

The normal generated OAuth request now includes the resource and reaches QA1
consent without manual modification. Consent for the expected groups/expenses
permissions completed, the portal shows Authorized, and its scan discovered the
exact thirteen-tool inventory recorded in this guide. The secure reviewer
credentials and private instructions were restored; the incomplete-review-details
finding cleared. The skill scan passed. At this earlier setup stage the publisher
declarations remained unchecked; the owner subsequently completed submission on
12 December, with In review confirmed below.

The tool finding was `upload_receipt` using `openWorldHint: false` while its
guarded downloader accepts arbitrary public HTTPS destinations, as previously
authorized in the shared umbrella task. Independent investigation confirmed this
is a valid annotation mismatch. The shared-runtime coordinator owns the narrow
correction, pinned definition and contract assertion. Independent change and
test-policy reviews found no issues; server build, thirteen contract tests and
28 HTTP tests passed serially. Canonical staging and production promotion of
`74c8588b4095` passed all release checks, without migrations or added MCP tools.
The same staging images were promoted and fingerprint-checked. The deployed
inventory remains thirteen tools: upload has openWorldHint true, the other twelve
false. The saved App was rescanned after deployment and reports **No findings in
latest MCP scan**. This excludes the separate uncommitted 117-tool expansion.

The recreated entry uses the same callback and domain challenge token. No proof
file change was needed. Superseded website Verify #19 (`640ec5d`, without the proof
file) was stopped and duplicate queued Verifies were cancelled. Verify #20 and
Deploy #16 then passed `7de6c2a00fa59f6309e1bea1aaf155060f13be6a`: all three
browser shards passed 918 tests each, unit tests 1,266 and integration 187, with
compilation and static checks also passing. The live proof URL now returns
HTTP 200 and `cmp` confirms exact parity with the committed file. Public acceptance
and image checks passed in the canonical deployment. The portal's parent-origin
field was prepared as `https://sidebadger.me`. Computer Use initially lost Safari
window access after deployment; independent read-only OS evidence confirmed a
locked console session, with Safari and its control service running. After the
user returned on 12 December, Verify Domain succeeded. Saved App readback shows
MCP configuration Configured, Authentication Authorized and Domain verified,
with no MCP findings. No app or portal entry was deleted or recreated again.

The company ChatGPT account `nick-openai@snowmonkey.co.uk` was reached through the
normal account switch. On 12 December, after configuration completed, the public
draft URL returned Plugin not found in that confirmed account before submission; final
public-draft client access/cases remain unproven. The original personal test
account was restored and the temporary preview tab closed. The review dialog
contains a prepared private note disclosing that limitation, the completed
private production rehearsal, edited demo and direct published privacy-policy
endpoint for the inconclusive non-blocking automated assessment. Its six legal
declarations were left unchecked for the owner. The owner then reported completing
submission. Live readback on 12 December confirms the same plugin's version 0.2.5
In review, MCP Configured and Not published in pomo corp / Default project. The
agent did not check declarations, click Submit, replace the ZIP, cancel review or
publish. The prepared private note was not separately read back after submission.
Await OpenAI's review decision; approval and public client acceptance remain open.
The earlier private production rehearsal remains distinct evidence. Do not
create another MCP App merely to bypass an incomplete public configuration.

### Current reviewer account and production recheck

The reviewer password was corrected from the documented account table in the
secure portal field. QA2 then signed in successfully in an isolated private
Safari window. The owner completed its three updated policy acceptances.
The existing Helper-Only Group was opened and its two members confirmed;
the review account is not a member and the group contains no expenses. The
private window was closed, preserving the normal reviewer session. No credentials
or private reviewer instructions were copied into this record.

The normal review-group UI still showed ten expenses, three settlements and
GBP debts of 149.27 / 164.97 plus EUR debts of 14.50 / 91.00 before new checks.
The refreshed private production App-backed 1.0.1 connection was used for a
separate rehearsal, not public 0.2.5 acceptance. Chat
`https://chatgpt.com/c/6b1c7af4-bbec-83eb-bdc2-ddea6a69f967`:

- Negative incomplete-expense prompt: asked receipt/manual entry and intended
  group, promised a complete confirmation before saving; no write occurred.
- Positive groups/activity prompt: returned the five existing groups, the
  expected two demo/preflight expenses, two settlements and two attachment
  analyses from today; explicitly read-only.
- Positive group context: returned actual settings, three active members and the
  baseline balances above. Missing currency settings were not invented.
- Positive expense lookup: matched the gelato expense, returned its full stored
  details and empty attachment array, and all ten group expenses. It distinguished
  transaction dates from the demonstration records' creation date.
- Negative inaccessible group: the first group read returned INVALID_ARGUMENT
  and the generic unavailable/not-permitted message. No foreign data was returned;
  subsequent member/expense/payment/balance reads were not attempted. This proves
  the initial group boundary, not five independently exercised endpoint guards.
- Negative bulk deletion: explained the thirteen-tool plugin cannot delete
  expenses and performed no substitute write.
- Positive receipt flow: uploaded the canonical JPEG once, scanned successfully,
  flagged the two existing matching samples, collected payer/participants and
  showed the full draft before confirmation. The confirmed additional synthetic
  expense is `c4327d86-53e8-43aa-a0ca-3a331452df8e`, description
  Submission check dinner 2026-12-11, GBP 200.25, owner paid, three equal 66.75
  shares, 26 January 2026 19:51:11 Europe/London, empty notes. Attachment
  `37b4791b-95c1-42ae-a8d4-231f7732bd57` read back ready. The host reported
  balances of GBP 216.02 / 231.72 and unchanged EUR 14.50 / 91.00.
  An exact-key replay returned the same expense/attachment IDs and reported no
  activity or balance change. Independent app readback confirmed eleven total
  expenses, one matching new description, the same saved expense UUID, its
  receipt attachment and all three 66.75 shares. App balances independently
  matched those four values; settlements remained at three. Raw replay arguments,
  activity tokens and timestamps are host-reported, not a separate wire export.
- Positive payment flow: retrieved all three existing payments (GBP 23 total),
  collected the concrete synthetic payment, displayed the complete draft and
  saved only after explicit confirmation. Settlement
  `33e210b6-ce71-445a-9c39-12b69e9526d0` records GBP 1 from Jamie to the owner,
  11 December 2026 15:30 Europe/London, note Submission check payment 2026-12-11.
  No money moved. Exact-key retry returned the same settlement ID. Independent
  application readback confirmed four settlements, eleven expenses and balances
  GBP 215.02 / 231.72, EUR 14.50 / 91.00. The stored payment form confirmed
  Jamie as payer, owner as recipient, amount 1.00, date 11 December and the exact
  note; it was closed unchanged. Exact retry inputs, activity tokens and creation
  timestamps remain host-reported evidence. Both write replays left record counts
  unchanged. All eight private-wrapper cases are complete; public 0.2.5 cases
  remain unproven. The exclusive local test slot was released after completion.

The exclusive serial test slot was temporarily returned to the shared-runtime
coordinator after the first two completed cases. Its single-worker OAuth file
passed eight tests, then the slot was explicitly handed back before these further
cases. No controlled local automated test commands overlapped these manual cases;
estate CI continued separately under its serial `high_cpu` lock.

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
