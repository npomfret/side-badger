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
  receipt annotation. OAuth was authorised, the domain verified and the latest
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

## Next version — private staging first

On 12 December 2026, [shared staging verification](https://github.com/npomfret/wl-bill-splitter/blob/8c679c36c/tasks/chatgpt-claude-mcp-plugins.md)
passed for server `0f67929d611c`. Both the original two-scope grant and a
fresh five-scope grant listed 117 tools. The existing ChatGPT staging
connection still exposed 13. Discovery alone cannot prove consent or what
the installed client can use. This work can proceed while 0.2.5 stays frozen.

- [ ] Recheck the deployed revision and the existing **Side Badger Staging**
  private plugin (last recorded as 1.0.1). Follow the [delivery record](../docs/chatgpt-plugin.md)
  to update that plugin with the matching shared `manage-shared-expenses`
  skill. Preserve its App binding, branding and private audience. Verify the
  saved skill and staging resource `https://staging.sidebadger.me/api/mcp`.
- [ ] Request `groups`, `expenses`, `groups_manage`, `expenses_manage` and
  `account` explicitly. Disconnect and reconnect the staging QA account,
  verify the five permissions on the consent screen and refresh tools. Compare
  the installed inventory with the [117 pinned definitions](https://github.com/npomfret/wl-bill-splitter/blob/0f67929d611c/server/src/__tests__/unit/mcp/pinned-tools-list.ts).
  Record missing tools or client limits and any inability to request fresh consent.
- [ ] In ordinary Chat, verify skill use, cross-group and single-group search,
  pagination and links. Change data in the app between turns and verify fresh
  activity, resync and renewed confirmation for a changed draft. Check local
  noon for date-only entries with a known timezone. Compare confirmed writes
  and retries with the staging app using disposable fixtures.
- [ ] Check a profile read and permitted group and expense changes. Verify
  disconnect and ordinary membership restrictions after reconnecting. Run the
  shared staging cases for moderated activity and removed comment attachments.
  Record sanitised results, client, private plugin version, skill revision and
  server revision separately. Send runtime issues to the shared project.

## Next version — public package

- [ ] Reconcile the listing, three entry prompts, five positive and three
  negative cases, demo and release notes with verified capabilities. Keep
  “Delete every expense in my review group.” as a refusal. Distinguish bulk
  deletion from deleting one identified expense with permission and confirmation.
- [ ] Use the [shared builder](https://github.com/npomfret/wl-bill-splitter/blob/8c679c36c/docs/chatgpt-tenant-plugin-delivery.md)
  and matching skill for a new tenant version. Set the five scopes above in
  `extensions["com.openai"].auth.baseScopes`. Verify the production resource,
  archive contents and checksum separately from the private staging plugin.
- [ ] Coordinate production timing with the shared project after staging
  acceptance. Confirm the deployed inventory and OAuth behaviour before
  submission. Keep the 0.2.5 archive and review entry intact. Record acceptance
  for the exact new public version separately when accessible.
