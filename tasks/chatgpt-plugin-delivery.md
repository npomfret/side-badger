# Deliver the Side Badger ChatGPT plugin

**Preparing 0.3.0.** OpenAI approved 0.2.5 on 23 December 2026 after submission
on 12 December. The owner confirmed publication on 26 December. Preserve the
published plugin, its ZIP and the existing private production connection.

The 117-tool server needs renewed consent for management and account operations.
Update the tenant manifests in `integrations/chatgpt/`, the delivery record and
the integration documentation tracker. Reuse the existing icon and shared
builder, skill and MCP contract from `wl-bill-splitter`. The old recording shows
the earlier permissions and deletion limits. A new walkthrough needs a working
five-scope QA connection.

## Published 0.2.5

- [Tenant package](../integrations/chatgpt/README.md) and [delivery record](../docs/chatgpt-plugin.md)
  identify the submitted version, publisher, archive checksum, portal entry,
  walkthrough, tool inventory and reviewer scenarios. The listing uses Side
  Badger branding, Pomocorp as publisher and all supported countries.
- Production at submission was `74c8588b4095` with 13 tools and the corrected
  receipt annotation. Production gained 117 tools on 15 December. The original
  two-scope grant still restricts access. Domain verification and OAuth passed
  and the original scan had no findings. The automated privacy assessment was inconclusive.
- The private production web connection passed five positive and three negative
  cases, including readback of the saved receipt expense and settlement and
  exact retries without duplicates. The public draft preview returned “Plugin
  not found” even after configuration. The submitted version, native desktop
  and mobile receipt flow still lack direct acceptance evidence.

## Remaining work for 0.2.5

- [x] Confirm the decision and publication with the owner. Keep the existing
  reviewer fixtures available and their access details in secure fields.
- [ ] Confirm the publisher's assessment of the privacy disclosures for the
  actual integration. The delivery record identifies the relevant policy
  sections. If a change is needed, coordinate with the app policy owner and
  verify the rendered page.
- [ ] When the exact version is accessible, run the [reviewer cases](../docs/chatgpt-plugin.md#original-025-reviewer-cases)
  against the existing sample data. Check its current state first. Verify
  OAuth, visible skill use, reads, search, activity, clarification, access
  denial and unsupported actions. Compare both confirmed writes, attachment,
  balances and retries with the app. Recording a payment never moves money.
- [ ] Confirm public branding and availability. Record the listing URL and
  verify discovery and installation from a fresh account.
- [ ] Check ordinary Chat on web, native desktop and phone. Record the client,
  package and server versions and any availability restrictions. On mobile,
  try camera and photo-library input, verify draft review and confirmation,
  and check the saved attachment. Check manual entry when scanning is declined
  and ask only for missing details. Share sanitised download-host, format and
  size evidence with the shared project.

## 0.3.0 — production only

Side Badger ships one ChatGPT plugin against `https://app.sidebadger.me/api/mcp`.
The 117-tool server reached production
on `81f8969e8`, and signed-in OAuth (consent with two and five scopes, tool
inventory, scope refusals, refresh, revocation) passed on staging with that
release ([record](https://github.com/npomfret/wl-bill-splitter/blob/163551ea1/tasks/chatgpt-claude-mcp-plugins.md#result-15-december-2026)).
Production's Turnstile refuses automated browsers, so the signed-in production
check is the QA reconnect below. No staging plugin update, installation or tenant
sign-off is required. Leave the existing private connection untouched.

**Discovery, 26 December 2026.** Desktop refresh on the private 1.0.1
connection rejected `create_group` on production `83981793f`. The connected
session still lists 13 tools. The [shared fix](https://github.com/npomfret/wl-bill-splitter/blob/316f4d3d4/tasks/chatgpt-mcp-create-group-schema.md)
passed local discovery on both transports and shipped to production as
`316f4d3d4`. The running API generated the exact pinned 117-tool listing and
all 234 schemas passed Draft 2020-12 validation. Desktop refresh is pending.
Verify a fresh ChatGPT session lists all 117 including `create_group`,
`get_user_profile`, `update_expense` and `create_poll` without invoking writes.

**Authorisation.** The private grant covers only `groups expenses`. Discovery
does not establish five-scope consent. Verify `groups_manage`, `expenses_manage`
and `account` separately during the authorised QA reconnect below.

- [x] Update the listing, three prompts, five positive and three negative cases
  and release notes. Keep bulk deletion unsupported. Include confirmed edits,
  polls and account reads. Retain the older regression scenarios separately.
- [x] Build the [candidate](../docs/chatgpt-plugin.md#030-candidate-26-december-2026)
  with the shared builder and matching skill. Verify the five explicit scopes,
  four entries and checksum. The original archive checksum is unchanged.
- [x] Check production on 26 December. Revision `83981793f` includes the same
  117-tool contract as the builder checkout. Both discovery documents matched,
  and the MCP POST challenge was correct. Public home and support content and
  rendered English privacy and terms pages loaded. The shared package metadata,
  archive, tool contract and HTTP MCP suites passed serially (48 + 44 + 21 + 86).
- [ ] Record and host the [new walkthrough](../docs/chatgpt-plugin.md#030-walkthrough-and-reviewer-cases)
  with QA, then add its verified URL and rebuild. The current client exposes
  13 tools. All eight 0.3.0 cases await an authorised five-scope installation.
- [ ] Upload to the existing plugin when requested, stage the OAuth changes,
  reconnect QA and scan. Confirm the actual five permissions, tool inventory,
  listing, reviewer access, privacy assessment and release notes. Run the cases
  on the exact saved version. Record client limits, skill use and package,
  skill and server revisions separately before submitting for review.
- [ ] After approval and release authorisation, check both package and MCP
  selections, publication, reconnection, fresh install and mobile receipt flow.
