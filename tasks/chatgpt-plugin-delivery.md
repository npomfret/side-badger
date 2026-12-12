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

## Remaining work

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

## Next version

The shared repository has implemented 117 tools (`fb32640dc`) and separate
consent for expanded permissions (`c0e0f7ace`). Its current skill exceeds the
submitted version's capabilities. Keep 0.2.5 frozen. Use the pinned revision in
the delivery record if reproducing it.

For the expanded release, coordinate deployment timing with the shared project.
Use its existing builder and matching skill with a new tenant version. Request
`groups`, `expenses`, `groups_manage`, `expenses_manage` and `account` in
`auth.baseScopes` and verify renewed consent. Update the listing, three entry
prompts, five positive and three negative cases, demo and release notes against
the verified inventory. Retain the refusal case for
“Delete every expense in my review group.” Update its expected explanation
to distinguish unsupported bulk deletion from confirmed, authorised deletion
of one expense. Verify the new archive and installed behaviour separately.
