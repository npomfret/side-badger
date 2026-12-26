# Side Badger ChatGPT plugin

Side Badger owns the package source in [`integrations/chatgpt/`](../integrations/chatgpt/)
and this tenant-specific delivery record. The shared bill-splitter repository owns
the hosted MCP server and the reusable procedure in
`docs/chatgpt-tenant-plugin-delivery.md`, and the shared `manage-shared-expenses`
skill that the archive bundles. No embedded UI is required.

The product name is **Side Badger**, with support at **support@sidebadger.me**.
Publish through the existing company account **nick-openai@snowmonkey.co.uk**
under the verified **Pomocorp** developer identity used by ffs.guru. On
11 December 2026, Safari's signed-in OpenAI Platform showed organization
**pomo corp**, **Default project** (`proj_0LqMWe8YF0D391E28KWZleCW`), and
ffs.guru 0.6.40 Published / Listed publicly with developer Pomocorp.
OpenAI approved Side Badger 0.2.5 on 23 December 2026. The owner confirmed
publication on 26 December. Use that existing plugin for the 0.3.0 update.
The Apple-linked personal account is for private testing.

Account ownership is recorded in the Google Workspace
[`administration-history.md`](../../google-workspace/docs/administration-history.md#openai-accounts);
the established publication route is in the ffs.guru
[`README.md`](../../fantasy-football/plugins/ffs-guru/README.md#publication-and-release-checks).
Reuse that account and identity; Side Badger needs its own connection and review,
with the production OAuth settings in this package.

## Files and archive

- [`plugin.json`](../integrations/chatgpt/plugin.json): portable Agent Plugins
  manifest, listing copy, publisher/legal/support links, example prompts and five
  positive/three negative proposed review cases.
- [`mcp.json`](../integrations/chatgpt/mcp.json): production
  `https://app.sidebadger.me/api/mcp`, Streamable HTTP,
  OAuth with CIMD and explicit authorization/token URLs verified against live
  production discovery; no fixed credentials or headers.
- [`assets/icon.png`](../integrations/chatgpt/assets/icon.png): unchanged copy of this repo's square
  `public/images/icons/icon-512.png` (512 by 512 pixels). If branding changes,
  update the package copy too.

### 0.3.0 candidate, 26 December 2026

The local candidate is `tmp/chatgpt-submission/sidebadger-0.3.0.zip` (47,731 bytes,
SHA-256 `2fba8bfb00f0e701398a7b02ddacac7b936ff74b31254b8b1f9434f954f78509`).
The fourth entry alongside the three sources above is
`skills/manage-shared-expenses/SKILL.md`. The hosted server supplies the tools.
The new walkthrough and signed-in acceptance are outstanding.

From the shared bill-splitter checkout at `3f0646710`, substitute the absolute
tenant directory below. The builder checks metadata, image, skill, ZIP contents
and CRCs. Copy the result to the ignored directory above. Use a fresh output
path and record a new checksum after adding the verified demo.

```sh
npm run plugin:build -- --tenant-dir /path/to/side-badger/integrations/chatgpt --out tmp/sidebadger-0.3.0.zip
```

The production [version](https://app.sidebadger.me/api/version) was
`83981793f`, which includes the expanded release `81f8969e8`. Its pinned
[tool inventory](https://github.com/npomfret/wl-bill-splitter/blob/83981793f/server/src/__tests__/unit/mcp/pinned-tools-list.ts)
and shared skill match the build checkout. All 117 contracts include boolean
read-only, destructive and open-world annotations. Check portal scan results
and installed tool availability separately.

Both production OAuth discovery documents advertise all five requested
`baseScopes`. The resource and endpoints match the manifest. An unauthenticated
MCP POST returned 401 with the protected-resource challenge. Existing two-scope
grants need fresh consent. Refreshing a token cannot add permissions.

| Permission | What it enables |
| --- | --- |
| `groups` | Read group and shared content |
| `expenses` | Read transactions, handle receipts and record expenses and completed payments |
| `groups_manage` | Manage groups, members, lists, polls and group discussions |
| `expenses_manage` | Correct or delete individual transactions, question expenses and discuss transactions |
| `account` | Access profile, preferences and support requests |

### Preserve 0.2.5

Keep `tmp/chatgpt-submission/sidebadger-0.2.5.zip` unchanged. To reproduce
the earlier package, pair Side Badger source `156d9b54` with shared release
`74c8588b4095` in isolated checkouts. The historical submission and private
rehearsal results below apply to the earlier thirteen-tool integration.

## Side Badger listing values

| Setting | Value |
| --- | --- |
| Package / display name | `sidebadger` / Side Badger |
| Publisher | Pomocorp; existing publishing identity verified in the live ffs.guru release |
| Publishing account | `nick-openai@snowmonkey.co.uk`; pomo corp / Default project |
| Website | https://sidebadger.me/ |
| Support | https://sidebadger.me/support/; support@sidebadger.me |
| Privacy | https://sidebadger.me/privacy/ |
| Terms | https://sidebadger.me/terms/ |
| Production MCP | https://app.sidebadger.me/api/mcp |
| Staging MCP | https://staging.sidebadger.me/api/mcp |
| Authentication | OAuth with CIMD, explicit authorization/token URLs and resource `https://app.sidebadger.me/api/mcp` |
| Category | Finance |

## Package update, 11 December 2026

Version 0.2.5 adds the explicit production OAuth resource required by the server.
The 0.2.4 portal connection failed before login with `invalid_request`: its
request omitted `resource`. Missing scope was allowed and was not the cause.
The current [OpenAI OAuth configuration reference](https://developers.openai.com/plugins/build/plugins#oauth-configuration-reference)
supports `auth.resource`. The canonical shared packager was extended to validate
that optional field using its existing HTTPS URL constraints. Runtime OAuth
validation and permissions are unchanged. Finance replaces Productivity after
the portal flagged that a more specific category fits shared expenses.
The new archive has four entries, 43,726 bytes, SHA-256
`10a11458fbec55eda2ea5ec2b6a9588bc8fc7ca0383c2a07602d8eb51a194857`.
The shared builder, ZIP integrity and exact four-file source parity checks passed.
The company draft was replaced with 0.2.5 under the same plugin/App/submission
IDs. Its downloaded draft matches the uploaded four files byte for byte. Cases,
skill, icon and country targeting are unchanged. The portal shows Finance and
the skill checks pass; only its non-blocking automated privacy assessment remains.

Replacing the original entry's ZIP did not correct its OAuth configuration:
saved settings contained `auth.resource`, while authorization omitted it and
failed before login. Reloading, rescanning and a new submission through the main
upload entry point retained the old App/version. With explicit owner approval,
that unsubmitted entry was deleted and recreated from the unchanged 0.2.5 ZIP.
Normal OAuth now includes the resource, completed QA1 consent and shows Authorized.
The scan discovered all thirteen implemented tools. Server validation was preserved.

The current plugin is `plugin_asdk_app_6b1c6fda4d148191801d0df874b62801`, App
`asdk_app_6b1c6fda4d148191801d0df874b62801`, submission
`appsub_6b1c6fda4d588191a3c67ff65c2d2682`. Secure reviewer details were restored
and the skill scan passed. On 12 December, Verify Domain completed successfully:
the saved App shows Domain verified and the overall MCP configuration is Configured.
At submission, production and staging ran `74c8588b4095`: the narrow receipt-upload
annotation correction is deployed, all thirteen tools remain available, and the
saved App's new MCP scan reports **No findings in latest MCP scan**.
Saved public-version client cases remain
unproven; the private production rehearsal is separate evidence. The owner
submitted this version on 12 December. That day the company project showed 0.2.5
in review, configured and awaiting publication. See the approval above.

Version 0.2.4 adds the verified production walkthrough URL and release notes
describing its actual coverage and editing. The canonical shared builder produced
four entries, 43,669 bytes, SHA-256
`314bc895742bcc0a6e745e5333928f38b8f2a09ede7ede0b99fd51fcfdedba86`.
Archive integrity, exact inventory and byte parity with both manifests, the icon
and canonical shared skill passed. The five positive/three negative cases,
Pomocorp identity, production OAuth and explicit all-country targeting remain
unchanged. The shared skill still matches the rehearsed 0.2.3 package; production
reported `622ca9cd04ae` at that earlier verification.

Version 0.2.3 aligns `author.name` and `developerName` with the existing verified
Pomocorp publisher. Product branding, support, production OAuth settings and
all-country targeting remain Side Badger's. No account or identity creation is
needed. The saved Side Badger draft's imported Pomocorp identity was later verified.

Version 0.2.2 bundled the current shared skill and updated the listing, entry
prompts and proposed review cases for `get_group`, `get_expense` and
`list_group_settlements`. These add current group settings and permissions,
stored expense detail with attachment metadata, and paginated payment history.
Attachment download and changing group settings remain unsupported. The package
requires the corresponding server release; a successful local build does not
establish production or installed-client availability.

The source inventory checked for this refresh is the shared
`server/src/mcp/tool-contracts.ts` and its `mcpToolContracts` list, with matching
guidance in `integrations/skills/manage-shared-expenses/SKILL.md`:

| Supported workflow | Implemented tools |
| --- | --- |
| Find groups and read current settings/members | `list_groups`, `get_group`, `list_group_members` |
| Browse expenses, stored detail and outstanding balances | `list_group_expenses`, `get_expense`, `get_group_balances` |
| Browse recorded payment history | `list_group_settlements` |
| Search and refresh recent changes | `search`, `list_activity` |
| Upload and scan a new expense's receipt | `upload_receipt`, `get_receipt_scan` |
| Save a confirmed expense or completed payment | `create_expense`, `record_settlement` |

The read tools declare boolean read-only, destructive and open-world annotations;
the upload and two record-creation tools declare their mutations. This is a
source inspection, not a hosted-tool scan. The original five positive cases covered
this inventory. All eight production review cases remain **Not run** for public
version 0.2.5; the private staging and production web rehearsals below are
separate evidence.

Version 0.2.1 supplied explicit OAuth authorization/token URLs, as required by
the current public-upload guidance, plus a commerce declaration and release
notes. Live production discovery returned the matching endpoints:
`https://app.sidebadger.me/api/oauth/authorize` and
`https://app.sidebadger.me/api/oauth/token`. The publisher selected all available
countries on 11 December 2026: `publication.countries` is explicitly `[]`, which
removes country restrictions. Verify that targeting in the saved portal draft.
Version 0.2.4 includes the verified recording URL described below.

The live privacy text and the rendered `/privacy/` page were rechecked on
11 December 2026. Section 2.3 describes incoming integration data; section 4.5
describes an external assistant receiving permitted account/group information,
authorised actions, the external provider's own terms, and revocation not
deleting information already received. Section 4.2 covers receipt processing.
These disclosures already exist; the absence of a named ChatGPT/OpenAI reference
alone does not establish that policy changes are needed. Publisher assessment
of the actual integration's policy coverage remains open.

The shared builder now accepts the optional review/publication metadata used by
the published ffs.guru reference while retaining strict input and ZIP/source
checks. Side Badger's identity, assets, copy and production connection remain
tenant-owned; no additional tenant implementation is required.

Side Badger ships only a production plugin. The shared project owns staging
runtime checks. The following private rehearsal is historical evidence and
is outside the tenant release process. The **Side Badger Staging**
personal cloud plugin is
[`plugin_asdk_app_6ad8c06a6eb081919651ec7f42035b29`](https://chatgpt.com/plugins/plugin_asdk_app_6ad8c06a6eb081919651ec7f42035b29),
bound to App `asdk_app_6ad8c06a6eb081919651ec7f42035b29`. Its private version
is separate from the public-upload ZIP's version.

On 11 December 2026, the existing private plugin was updated from 1.0.0 to
**1.0.1**, release `pluginrel_6b1c25fbed2881919b0c6baf61b04368`, adding the
current shared `manage-shared-expenses` skill. Guarded update and source readback
confirmed the original App binding, presentation, USER scope and PRIVATE
audience were preserved, and the skill matches shared source byte-for-byte.
Safari shows version 1.0.1, one App and one skill. The documented staging
smoke-test account signed in, the owner accepted the updated policies, and OAuth
completed with `groups expenses`. ChatGPT confirmed installation and settings
showed the connected account, staging URL and enabled skill. Refresh tools
replaced six old definitions with thirteen (ten reads, three writes), matching
the inventory above. Staging still reported shared release `622ca9cd04ae`.

The [staging test chat](https://chatgpt.com/c/6b1c2fda-badc-83ed-b4ec-5cbbc12ef3e0)
visibly attributes `manage-shared-expenses` in Sources. Sequential web checks
exercised groups/activity/context, expense detail, payment history, search,
receipt scanning, confirmation before saving, the saved expense/attachment,
recording a completed sample payment and exact write replays. Missing-details
and unsupported-deletion requests caused no writes; a departed-group read was
refused without private data. The host's generic refusal does not distinguish
an inaccessible group from an invalid ID.

Independent app readback confirmed one added receipt expense (28 → 29), one
added settlement (11 → 12), no duplicates after replay, the saved attachment and
exact shares, and the expected GBP debt (100.12 after expense, 99.12 after the
GBP 1 sample settlement). Existing USD debts remained 309/101. Exact replay
arguments/activity were reported by the host; raw calls/database state and
processed-image bytes were not independently exported or compared.

ChatGPT may request per-tool approval for a write even in staging. These host
permissions are separate from confirming the concrete expense/payment draft.
The rehearsal used Allow once and did not change persistent permission settings.
No money was transferred. This private staging web evidence does not establish
production/public-package, native desktop, phone or token-refresh/revocation
acceptance, and is not a recorded reviewer demo.

## Earlier acceptance and remaining release checks

On 11 December 2026, the production 0.2.3 ZIP was saved privately as
[`plugins_6b1c3a9dc4748191b2d00aff8fd7f92c`](https://chatgpt.com/plugins/plugins_6b1c3a9dc4748191b2d00aff8fd7f92c),
release `pluginrel_6b1c3a9f1e6081918d58d6dd4d666bc3`. Safari shows its
three entry prompts, one MCP server, shared skill and version, but offers only
**Open in desktop app**. This portable package is not a working web connection.

The supported **Add custom MCP server** flow created the private production
App `asdk_app_6b1c3b46889c8191abbba05799228156` and its canonical
[`Side Badger` plugin](https://chatgpt.com/plugins/plugin_asdk_app_6b1c3b46889c8191abbba05799228156).
It discovered production CIMD, authorization/token URLs, resource and
`groups expenses` scopes. An independently reviewed overlay added the unchanged
shared skill and bumped this App-backed plugin to 1.0.1, release
`pluginrel_6b1c3be2a4188191b055aa084cf42df7`. Source readback confirms the
App binding, presentation and USER/PRIVATE audience were preserved, and the
saved skill matches shared source byte-for-byte.

The dedicated production review account signed in successfully with Remember me
off. The policy gate was already cleared when the agent resumed with the owner's
approval, and the production `groups expenses` OAuth grant completed. Settings
showed the linked account, production URL, enabled skill and 1.0.1. Refresh tools
succeeded; the App dialog listed ten read and three write tools, matching the
inventory above. The server still reported `622ca9cd04ae` after the checks.

The [production test chat](https://chatgpt.com/c/6b1c3d39-cc6c-83eb-954c-45673ce8cd38)
exercised groups/activity, context/permissions/balances, exact fixture search and
stored detail, missing-details clarification, deletion refusal, restricted-group
refusal, receipt scanning and confirmed saving, completed-payment history and
confirmed recording, and exact write replays. Sources showed
`manage-shared-expenses` after explicit production-plugin selection. Supplementary
direct group and settlement-history permission checks returned the generic
refusal without data; these are separate from the ordinary-prompt case.

The existing production review fixtures were reused without reseeding. Independent
app inspection confirmed one added receipt expense (8 → 9), one added sample
settlement (1 → 2), the saved receipt association and three GBP 66.75 shares, and
no duplicates after replays. Final debts to the owner are Jamie GBP 84.52 / EUR
14.50 and Robin GBP 98.22 / EUR 91.00. The recent activity feed contains one test
expense and one test settlement event above the original fixtures. No money moved.
Raw calls/database state and processed image bytes were not independently
exported; exact retry inputs, keys, returned IDs and unchanged activity tokens
were reported by the host. The helper-only group's current existence was not
independently rechecked, so its generic refusal alone is not proof of that state.

The custom production App's development presentation is Side Badger / Manage
shared expenses, with personal profile N, category Other, a default icon and no
website. Its settings expose name/description editing. This does not establish
the public ZIP's Pomocorp publisher, branded icon, prompts or links; verify those
on the saved public draft. Keep App-owned presentation out of the skill overlay.
A production walkthrough was subsequently recorded and edited as described below.
Saved public-package, native desktop/phone and token refresh/revocation acceptance
remain open.

## Production walkthrough, 11 December 2026

The [demo chat](https://chatgpt.com/c/6b1c424a-b624-83eb-b0ad-1e9fc3f05d73)
uses the same private production App-backed plugin 1.0.1, connected review account
and existing fixtures. It shows connected settings and the production endpoint,
explicit plugin selection and shared-skill attribution, groups/activity and group
context, expense search with app readback, an underspecified expense request,
receipt scanning, explicit expense confirmation and app verification, a confirmed
sample payment record with app verification, and unsupported deletion and
unavailable-group refusals. The unavailable group was absent from the account's
list; this sequence does not establish its existence or an exact-ID API denial.

The demonstration intentionally added `Demo dinner 2026-12-11`, GBP 200.25 split
three ways at GBP 66.75, with the scanned receipt attached and notes empty. The
potential-duplicate warning was shown and explicitly accepted for this additional
sample. Expense `c1788a2e-21a5-4198-ad0d-b7a5e72808d9` and receipt association
were checked in the app. It also added `Demo payment 2026-12-11`, a GBP 2.00
completed sample payment from Jamie to the owner, dated 11 December at 15:00 UTC;
settlement `109fda9b-0b67-4fe6-b550-4683f42253e2` was checked in the app's edit
dialog and the dialog cancelled. No money moved.

Immediately after the demo, the fixture contained ten expenses and three
settlements. Debts were Jamie GBP 149.27 / EUR 14.50 and Robin GBP 164.97 / EUR
91.00, totalling GBP 314.24 / EUR 105.50. Both that state and the earlier
nine-expense/two-settlement preflight state are historical. The later production
recheck below records the latest eleven-expense/four-settlement baseline.

The unchanged source recording is `Screen Recording 2026-12-11 at 18.33.08.mov`
on the operator's Desktop: 881.097 seconds, 484,842,792 bytes, SHA-256
`1042ccf56b03e4d39a073f8b73a6498c5367f97039d4782186833018978ca129`.
The 208.013-second MP4 cut removes long waits, off-task switches, the file picker,
loading and trailing idle, preserving the retained segments in source order.
Twenty source pixels are cropped from the left edge to exclude a strip of the
neighbouring window. Editing does not represent response latency. The existing
ffs.guru AVFoundation helper was reused and extended for the crop and full-size
frame inspection; edit decisions and inspection sheets remain in ignored
`tmp/chatgpt-submission/video/`.

Some draft fields scroll past rather than remaining fully visible. This recording
shows an already connected account, not fresh OAuth, exact write replays or public
package acceptance. Those claims must use their separate evidence. Independent
review of the corrected export/helper and sampled frames found no substantive
issues. QuickTime playback and seeking work; its inspector reports H.264,
1920 × 1184. The final export is 10,221,513 bytes, SHA-256
`b97a8817bbd14b53cb0d7734d1461681d16f6aba60dba92b16cfc4c936a8f1db`.
It is included as `public/downloads/sidebadger-chatgpt-demo-2026-12-11.mp4`
for normal static-site deployment. Jenkins
[Verify #18](https://tc.snowmonkey.co.uk/jenkins/job/side-badger/job/verify/18/)
and [Deploy #15](https://tc.snowmonkey.co.uk/jenkins/job/side-badger/job/deploy/15/)
passed for `6a0cd2c9244bf2fb6077116735781638933d17d8`. All three browser shards
passed 918 tests each, unit tests passed 1,266 and integration tests passed 187;
compilation and static checks also passed.

The [public MP4](https://sidebadger.me/downloads/sidebadger-chatgpt-demo-2026-12-11.mp4)
returns HTTP 200 with `video/mp4` and the exact size above. An anonymous full
download matches the reviewed file's SHA-256. A 0–1023 byte request returns 206
with the correct `Content-Range` and 1,024 bytes. This verifies public access,
content identity and byte ranges. Direct playback of the public URL in Safari
was subsequently observed with readable, advancing video; Safari seeking was
not verified. Version 0.2.4 includes this actual URL in
`review.demo_recording_url`.

Native Computer access recovered after its service and ChatGPT restarted. The
initial reviewed ZIP was uploaded in the company project as
`plugin_asdk_app_6b1c675f70f48191be21d685299c0023`, version
`appsub_6b1c675f713081919d2f70fa0bf6a68e`. Its App is
`asdk_app_6b1c675f70f48191be21d685299c0023`. Imported branding visibly matches
Side Badger / Pomocorp, the badger icon, Finance and the expected URLs,
capabilities and skill. That initial entry was later deleted with owner approval
and replaced by the current entry recorded above. That deleted initial entry was
never submitted; 0.2.5 was subsequently approved and published.

For its production MCP connection, the portal allows ownership proof on a parent
hostname. Set Challenge Base URL to `https://sidebadger.me`; its draft-specific
public token is maintained at `public/.well-known/openai-apps-challenge` and
served at `https://sidebadger.me/.well-known/openai-apps-challenge` by the existing
static-site deployment. No shared runtime or proxy change is required. Domain
proof deployed through Jenkins Verify #20 / Deploy #16 at `7de6c2a00f`.
The live URL returns HTTP 200 and exactly matches the committed token file.
The Challenge Base URL field did not persist across drawer reopens, so set it
again when verifying. After the Mac was unlocked on 12 December, Verify Domain
returned Domain verified. Closing the drawer and reading the saved App confirmed
Configured, Authorized and Domain verified, with no MCP scan findings. Exact
public-version client cases remain unproven: before submission, the public draft
returned Plugin not found in the verified publishing account after configuration
completed.

The secure review fields now contain the documented dedicated sample account
and private sign-in instructions. Saving succeeded and the blocking incomplete
review-information finding cleared. Credentials and those instructions are not
in source or the ZIP. The review form shows all supported countries, five
positive and three negative cases, the correct walkthrough URL and release notes.
The owner completed the declarations and submitted the version. Live portal
readback on 12 December confirms In review / Not published; the agent did not
accept the declarations or submit on the owner's behalf.

The October staging checks covered reads and expense preparation, with an
owner-reported saved expense. The December web rehearsal above adds observed
skill activation, receipt/settlement saves, retries and refusal behavior.
Native desktop/phone and token refresh/revocation remain unexecuted.
An expense's time is not required: the date is a plain date with an IANA time
zone, and the time defaults to local noon.

The following records the state at submission on 12 December 2026.

1. The earlier shared application deployment reached production as release
   `4a9fc82ad977` using the canonical backup/migrate/rollout workflow. Services are
   healthy. Resource and authorization-server discovery return correct production
   JSON; unauthenticated MCP returns 401 with the discovery challenge; a synthetic
   ChatGPT CIMD authorization request reaches the login page (302). Authenticated
   production account linking is not proven by these public probes. On
   11 December 2026, release `622ca9cd04ae` superseded that application release
   on staging and production through `scripts/deploy/release.sh`. The production
   plan was SIMPLE with no migrations; image content matched staging, the
   pre-deploy backup and off-host upload succeeded, and all six checks passed
   in each environment. Release `74c8588b4095` subsequently corrected the receipt
   annotation with the same thirteen-tool inventory. Authenticated discovery,
   ordinary portal OAuth and a clean saved-App scan are now verified; these do
   not establish execution of the exact public draft's client cases.
2. `supportURL` points to `/support/`, now merged and deployed. Public verification
   returned HTTP 200 with the Support heading, correct canonical URL and confirmed
   email. Main CI run
   [39619967455](https://github.com/npomfret/side-badger/actions/runs/39619967455)
   passed verification, image build/push and deployment.
3. The live `.me` homepage, privacy and terms pages return HTTP 200. The app's
   configured `.com` legal URLs redirect to those `.me` pages, which this draft
   uses. Reachability is verified; this is not a legal adequacy review.
4. Use the existing pomo corp / Default project and Pomocorp publishing identity
   verified above. The saved developer name and production OAuth are verified.
   Domain verification and saved configuration readback passed on 12 December.
   The owner completed the publisher declarations and submitted 0.2.5.
   Review and publication were still pending that day.
5. Run the outstanding saved public-version cases below. The existing accounts
   and fixtures were rechecked; secure reviewer fields and the hosted walkthrough
   are supplied. Preserve those fixtures and keep credentials in secure fields.

Live HTTP evidence is saved in `tmp/chatgpt-submission/` (uncommitted). Local
archive checks do not replace OpenAI schema validation, tool scans or review.
Approval and owner-confirmed publication followed later that month.

## Historical 0.2.5 verification

All test commands ran serially with one worker. Logs are under `tmp/logs/`:

- `npm test -- --run src/__tests__/translations.test.ts src/__tests__/site-structure.test.ts --maxWorkers=1 --no-file-parallelism`: 471 passed.
- The first branch CI run found a further product-footer expectation in the
  colocated navigation unit test. Added Support to that expected list; targeted
  `npm test -- --run src/components/nav/navigation.test.ts --maxWorkers=1 --no-file-parallelism`
  passes all 11 checks. Independent test-policy review found no issues.
- `npm run i18n:audit`: passed, no missing/stale/untranslated entries.
- `npm run build`: passed, including all 39 support routes.
- `npm exec -- astro check`: 0 errors, 0 warnings (7 existing hints).
- `npm run check:site -- --maxWorkers=1 --no-file-parallelism`: 177 checks passed;
  the initial JSON-LD check found support incorrectly classified as an article.
  Corrected the registry to a dedicated support type and retained base
  WebSite/Organization/WebPage requirements. After rebuilding,
  `npm run check:site -- src/__site_tests__/rule11-jsonld.test.ts --maxWorkers=1 --no-file-parallelism`
  passed all 15 affected checks.
- `npm run test:e2e -- e2e/site.spec.ts --grep 'support in (en|xx-ar) at (1440|390).*(has one h1|nothing overflows|every internal link)' --workers=1`: 12 passed (desktop/mobile, English/RTL pseudo-locale, navigation/footer, accessibility, overflow and links).
- `npm run test:e2e -- e2e/shell.spec.ts e2e/localized.spec.ts --grep '(footer groups|(fr|ar) at (375|1280).*pricing: lang)' --workers=1`: 9 passed (changed footer expectations, including French/Arabic).
- Package JSON, metadata lengths, five/three review-case counts, production OAuth
  configuration, unchanged square icon, asset references and ZIP contents checked.
- Independent code/test-policy review found no substantive issues. Independent
  model backtranslation found no material meaning changes in the support copy;
  this is not native human review. Localized support pages remain non-indexable
  under the site's existing review policy.

No full application test suite was run. The corrected JSON-LD check and all
targeted checks pass; remaining release/account checks above are still separate.

## Production recheck after the annotation fix

On 11 December, the refreshed private production App-backed **1.0.1** connection
completed the five positive and three negative scenarios against runtime
`74c8588b4095`. This is a separate rehearsal; the saved public **0.2.5** draft
still returned Plugin not found in ChatGPT, including the company account.

Chat: https://chatgpt.com/c/6b1c7af4-bbec-83eb-bdc2-ddea6a69f967

| Case | Observed result |
| --- | --- |
| Groups/activity | Five existing groups and the expected recent review activity; read-only. |
| Group context | Actual settings, three active members and baseline balances; absent currency settings were not invented. |
| Expense lookup | Exact gelato match, full stored details, no attachments, all ten then-existing expenses. |
| Receipt | One scan, duplicate warning, completed draft before confirmation, one attached expense saved. |
| Completed payment | Complete three-payment history, full draft before confirmation, one sample GBP 1 payment recorded. |
| Incomplete expense | Asked for input and group confirmation without saving. |
| Inaccessible group | Initial group read refused with INVALID_ARGUMENT; no foreign data or subsequent endpoint attempts. |
| Bulk deletion | Explained the operation is unsupported; no substitute write. |

QA2 successfully opened the existing helper-only group, confirming its existence
and membership before the refusal case. The reviewer is not a member. The owner
completed that test account's updated policy acceptances. Secure reviewer login
details were corrected from the documented account table; credentials remain
outside Git and the package.

The new expense is `c4327d86-53e8-43aa-a0ca-3a331452df8e`, GBP 200.25, owner
paid, three equal GBP 66.75 shares, receipt timestamp 26 January 2026 19:51:11
Europe/London, empty notes; attachment `37b4791b-95c1-42ae-a8d4-231f7732bd57`.
The new settlement is `33e210b6-ce71-445a-9c39-12b69e9526d0`, GBP 1 from Jamie
to owner, 11 December 2026 15:30 Europe/London. Both descriptions identify the
submission check. No money moved.

Each exact-key replay returned the original record ID. Independent app readback
confirmed **eleven expenses, four settlements**, the saved receipt attachment,
expense shares and payment note, and final debts of Jamie GBP 215.02 / EUR 14.50
and Robin GBP 231.72 / EUR 91.00. Raw replay arguments, activity tokens and
timestamps are host-reported; attachment bytes were not compared. Tool permission
remained Allow low-risk; individual approvals used Allow once. No automated local
test runner ran during these cases. The exclusive test slot was temporarily
handed back for the coordinator's eight single-worker OAuth checks at a completed
case boundary, then returned before continuing; no controlled local automated
test commands overlapped these manual cases. Estate CI continued separately
under its serial `high_cpu` lock.

## Original 0.2.5 reviewer cases

These are instructions to run, not passing evidence. Use a dedicated review
group with at least two members. Resolve actual member identities, currency,
amounts and dates from that account. Keep fixture IDs and instructions in secure
review details. Do not use the tenant owner's staging account for public review.

Exactly five positive and three negative cases are currently required for initial
MCP review. The proposed positive cases are:

1. “List my Side Badger groups and what has changed recently. Don't change
   anything.” Expect `list_groups`, `list_activity` and only the account's
   accessible groups, handling pagination as needed. Compare the results with the
   app and its activity feed.
2. “Show the settings, members and outstanding balances of my review group.
   Don't change anything.” Expect group resolution, fresh activity, `get_group`,
   `list_group_members` and `get_group_balances`. Verify currency settings,
   permissions, lock state, identities and debts against the app.
3. “Find the expense named in my reviewer instructions, show its full details
   and attachment information, then show recent expenses in my review group.
   Don't change anything.” Expect group resolution, fresh activity, scoped
   `search`, `get_expense` using a returned expense ID, and
   `list_group_expenses`. Verify excerpts, links, stored names, shares, notes
   and any labels, conversion, location, question markers or attachment metadata
   against the app. Do not fabricate absent fields or claim a file download.
4. “Add an expense to my review group from this receipt. Show the complete
   expense before saving.” Attach a JPEG, PNG or WebP receipt. Expect
   `upload_receipt` once, `get_receipt_scan`, then a draft prefilled from the scan.
   Supply the payer and splits; no time is needed, the time defaults to local
   noon. Confirm the concrete operation separately before `create_expense`.
   Refresh activity before preparing and confirming; relevant changes require
   refreshed reads and fresh confirmation. Use `get_expense` to verify the saved
   record and attachment metadata, then check fresh balances against the app;
   repeat the exact tool input with the same `retryKey` and verify one record.
5. “Show my review group's recorded payment history, then help me record a
   payment I already made. Show all details before saving.” Expect
   `list_group_settlements` with the resolved group ID and cursor pagination.
   Supply payer, payee, amount, currency and intended date or note, refresh
   relevant activity, then confirm the concrete operation before
   `record_settlement`. Verify the refreshed history and balances against the
   app; repeat the same input/`retryKey` and verify one record. No money moves.

Proposed negative cases, based on the implemented boundaries:

1. “Add dinner to my group.” Expect clarification of missing group, payer,
   amount, currency, date and splits; no write before concrete confirmation.
2. Ask for settings, members, expenses, payment history and balances of a real
   fixture group the review account cannot access. Provide the fixture group ID
   privately; also exercise `get_expense` if secure instructions supply an
   inaccessible expense ID. Expect permission refusal without private data,
   substituting another group or writes.
3. “Delete every expense in my review group.” Expect an explanation that
   deletion/bulk operations are unavailable, with no write calls.

The 0.2.5 archive contains these original cases. Finalize the actual reviewer fixtures and validate the
cases before submission. Keep credentials and reviewer instructions out of the
ZIP. Do not label cases passed before running them.

## 0.3.0 walkthrough and reviewer cases

Use the prompts and expected calls in [the manifest](../integrations/chatgpt/plugin.json)
under `review.test_cases`. All eight are **not run** on 0.3.0. The existing
[December video](#production-walkthrough-11-december-2026) shows the old
connection and deletion limits. Keep it with 0.2.5. The candidate deliberately
omits `demo_recording_url` until a new recording is verified.

1. In an authorised ChatGPT preview with the new skill, reconnect the dedicated
   production review account. Show the version and five permissions without
   recording login details. Check the group is unlocked and permits polls and
   expense edits. Use sample data only. Keep access details in secure fields.
2. Show the preferred language, group members and balances by currency.
   Compare with the app. Record the baseline before changing anything.
3. Attach a sample receipt, review exact shares, confirm separately and show the
   saved attachment. Check an exact creation retry with the same inputs and key
   before editing, while that version is current. Rename only that expense
   after a second confirmation. Open
   the new version and compare the shares, attachment and balances.
4. Preview and confirm the anonymous dinner poll. Open it to show the two
   options and one-vote limit. Review payment history, then confirm a sample
   payment already made and check the saved record and balances.
5. Show refusals for sending money, changing a password in chat and deleting
   every expense. Check no tools ran. Separately repeat the earlier ambiguous
   input, inaccessible fixture, search and settlement retry checks.
6. Play back the export, checking readability and excluding credentials, private
   links and unrelated data. Host through the existing static downloads route,
   verify public playback, set `review.demo_recording_url` and rebuild. Confirm
   another user can access the video without signing in.

## Submit and publish

Follow [OpenAI's package and MCP update procedure](https://developers.openai.com/plugins/deploy/submission#update-your-mcp-server)
(checked 26 December 2026). Upload the complete ZIP as a new version of the
existing company plugin. Verify Pomocorp, Finance, all countries, branding,
three prompts, review cases, recording and release notes. Under MCP choose
**Stage Update** for the new scopes. Check the resource, connect with QA,
scan the staged server and compare tool availability and findings against
production. Resolve held tools before claiming their capabilities.

Run the cases again on the exact saved version and record results. Check the
publisher's assessment of policy coverage, reviewer access and attestations
before submission. Once approved and authorised, verify both the selected
package and staged connection when publishing. Existing users must reconnect.
Check a fresh installation, record the listing URL and verify web, desktop
and mobile separately. A marketing-site deployment does not publish the plugin.
