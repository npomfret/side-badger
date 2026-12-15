# Deliver the Side Badger ChatGPT plugin

**Awaiting OpenAI review.** The owner submitted **0.2.5** on 12 December 2026.
The company portal showed **In review**, MCP **Configured** and **Not published**.
Preserve this submission, its ZIP and the production connection. There is no
pending upload, domain verification, fixture setup or submission step.

## Release under review

- [Tenant package](../integrations/chatgpt/README.md) and [delivery record](../docs/chatgpt-plugin.md)
  identify the submitted version, publisher, archive checksum, portal entry,
  walkthrough, tool inventory and reviewer scenarios. The listing uses Side
  Badger branding, Pomocorp as publisher and all supported countries.
- Production at submission was `74c8588b4095` with 13 tools and the corrected
  receipt annotation. **Since 15 December 2026 production runs `81f8969e8` with
  117 tools**, so the submitted 0.2.5 connection now discovers all 117; calls
  outside its `groups expenses` grant are refused. If review raises the
  inventory, explain this rather than changing the ZIP. OAuth was authorised, the domain verified and the latest
  MCP scan had no findings. The automated privacy assessment was inconclusive.
- The private production web connection passed five positive and three negative
  cases, including readback of the saved receipt expense and settlement and
  exact retries without duplicates. The public draft preview returned “Plugin
  not found” even after configuration. The submitted version, native desktop
  and mobile receipt flow still lack direct acceptance evidence.

## Remaining work for 0.2.5

- [ ] Check the decision for the submitted version in the existing company
  project. If changes are requested, record the exact findings, route tool or
  OAuth issues to the shared project and fix tenant material here. Recheck the
  affected package, scans and cases before resubmission. Keep the existing
  reviewer fixtures available and their access details in secure fields.
- [ ] Confirm the publisher's assessment of the privacy disclosures for the
  actual integration. The delivery record identifies the relevant policy
  sections. If a change is needed, coordinate with the app policy owner and
  verify the rendered page.
- [ ] When the exact version is accessible, run the [reviewer cases](../docs/chatgpt-plugin.md#proposed-reviewer-cases)
  against the existing sample data. Check its current state first. Verify
  OAuth, visible skill use, reads, search, activity, clarification, access
  denial and unsupported actions. Compare both confirmed writes, attachment,
  balances and retries with the app. Recording a payment never moves money.
- [ ] After approval, confirm the intended version, branding, availability and
  release authorisation before publishing. Record the public listing URL and
  verify discovery and installation from a fresh account.
- [ ] Check ordinary Chat on web, native desktop and phone. Record the client,
  package and server versions and any availability restrictions. On mobile,
  try camera and photo-library input, verify draft review and confirmation,
  and check the saved attachment. Check manual entry when scanning is declined
  and ask only for missing details. Share sanitised download-host, format and
  size evidence with the shared project.

## Next version — production only

Side Badger ships one ChatGPT plugin against `https://app.sidebadger.me/api/mcp`.
The shared project's part is done: production runs the 117-tool server
(`81f8969e8`), and signed-in OAuth (consent with two and five scopes, tool
inventory, scope refusals, refresh, revocation) passed on staging with that
release ([record](https://github.com/npomfret/wl-bill-splitter/blob/163551ea1/tasks/chatgpt-claude-mcp-plugins.md#result-15-december-2026)).
Production's Turnstile refuses automated browsers, so the signed-in production
check is the QA reconnect below. No staging plugin update, installation or tenant
sign-off is required. Leave the existing private connection untouched.

- [ ] Reconcile the listing, three entry prompts, five positive and three
  negative cases, demo and release notes with verified capabilities. Keep
  “Delete every expense in my review group.” as a refusal. Distinguish bulk
  deletion from deleting one identified expense with permission and confirmation.
- [ ] Use the [shared builder](https://github.com/npomfret/wl-bill-splitter/blob/8c679c36c/docs/chatgpt-tenant-plugin-delivery.md)
  and matching skill for a new tenant version. Set `groups`, `expenses`,
  `groups_manage`, `expenses_manage` and `account` explicitly in
  `extensions["com.openai"].auth.baseScopes`. Verify the production resource,
  archive contents and checksum. Preserve the 0.2.5 archive and review entry.
- [ ] Before submitting the new version, confirm the production revision
  (`81f8969e8` or later), tool inventory and OAuth behaviour.
- [ ] When the exact new version is accessible, reconnect a production QA
  account, verify the five permissions and compare installed tools with the
  release inventory (117 tools on `81f8969e8`). This is also the shared
  project's signed-in production check. Record client limits, skill use, reviewer case results
  and the client, package, skill and server versions separately.
