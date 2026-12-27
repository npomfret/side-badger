# Withdraw the public API documentation links

**Status:** Implementation and local verification complete. Production acceptance pending. Written 27 December 2026 from the `wl-bill-splitter` work.
**Must be live before** the next `wl-bill-splitter` production release, which removes the page these links point to.

## Problem

Our website tells AI agents that they may use our REST API. Our terms say they may not.

- Every page with a Markdown version carries hidden guidance for agents. It links to
  `https://app.sidebadger.me/api/docs` and says "Use each operation's documented authentication and
  permissions". That reads as permission.
- The live terms already ban direct API use. The next version (Section 7.5 of
  `config/policies/terms-and-conditions.md` in `wl-bill-splitter`) says so more plainly.
- `wl-bill-splitter` has removed `/api/docs` from its code (`fff0875ea`). On 27 December staging answers 404
  and production still answers 200. After the next production release, every link to it breaks.

## What the owner decided (December 2026)

- **Connected assistants are allowed:** ChatGPT and Claude may connect over MCP, through a plugin or connection
  we support. A Claude plugin will follow once the ChatGPT one has settled.
- **No other software** may use the MCP endpoint.
- **Direct API access is not offered.** It is planned as a Pro feature. Pro is not announced, so public copy must
  not mention it.

## Inventory

The scope below also includes the preview-only fixture `src/__tests__/fixtures/reference-document.ts`,
the eligibility check in `hasMarkdownAlternate` and the schema union. The shared policy helpers stay.
The app's Section 7.5 limits use to supported ChatGPT and Claude connections.

## Result and verification

Removed the public API guidance, tags and frontmatter field, the unpublished reference and both
launch-link exceptions. Retained the supported MCP workflow and deferred the API pages in the
discovery plan. The restriction on Pro applies to Side Badger. The comparison still names Splitwise Pro.

The new output check caught both tags in the old build. `npm run verify` passed with 1,246 unit tests,
187 output tests and four deployment tests. Astro reported no errors or warnings. The dependency audit
reported two high and three moderate findings below the critical gate. The strict build produced 1,249
HTML pages and 1,131 Markdown representations. Neither strict nor preview output contained the old
API links or tags. The preview build omitted the retired route. All 380 launch-link cases in
`e2e/site.spec.ts` passed. All local suites ran serially with one worker.
Independent UI review found no substantive issues. Clarified the remaining assistant setup note.
Verify production and notify the app work only after the push-triggered Jenkins deployment succeeds.

## What to change

### 1. Agent guidance: required before the release

In `src/seo/agent-guidance.ts`:

- Remove the "REST API documentation (OpenAPI 3.1)" sentence and the `documentation` URL.
- Keep the MCP endpoint and the `tools/list` advice, and say who may use them. Suggested wording:

  > MCP endpoint: https://app.sidebadger.me/api/mcp (Streamable HTTP; OAuth account linking required). It is
  > available through ChatGPT and Claude only. Direct API access is not offered.

Then remove what depended on that URL:

- `src/components/layout/SeoHead.astro`: the `service-desc` link and the `agent:documentation` meta tag.
- `src/__site_tests__/markdown.test.ts`: the expected guidance text, and the checks for those two tags. Check
  instead that neither tag appears.
- `docs/markdown-representations.md`: the description of the API link, both tags and the frontmatter example.

The Markdown converter (`scripts/markdown/index.mjs`) already leaves out a missing `agent:documentation` tag. Remove
its `documentation` field too, with the matching case in `src/__tests__/markdown.test.ts`, as nothing else sets it.

### 2. The unpublished `/developers/api/` preview

It loads `/api/docs` in the browser, so it stops working at the same release.

**Recommended: remove it.** It has nothing to show, and Git keeps it for when API access is offered. The
alternative is to leave it unpublished and broken, which keeps code and tests for a contract that no longer exists.

Removing it covers:

- `src/pages/[...locale]/developers/api.astro` and `src/components/api-reference/`
- `src/content/pages/api-reference/en.yaml`, and the `api-reference` entries in `src/content/schemas.ts` and
  `src/site/pages.ts`
- `isDocumentationSourceLink` in `src/seo/agent-guidance.ts`, and its uses in
  `src/__site_tests__/rules/r15-launch-links.ts`, `src/__site_tests__/rule15-launch-links.test.ts` and
  `e2e/pages/siteAudit.ts`
- `e2e/api-reference.spec.ts`, `e2e/pages/apiReferencePage.ts` and `e2e/pages/referenceApi.ts`
- the `api-reference` cases in `src/__site_tests__/markdown.test.ts`, `src/__site_tests__/rules/r11-jsonld.ts` and
  `src/__tests__/site-structure.test.ts`
- the "API reference preview" section of `docs/site-structure.md`

Shared helpers it borrows, such as the policy DOM builder and `policy-source.boundedRequest`, stay.

### 3. The related task

`tasks/ai-discovery-and-integration-docs.md` still says the OpenAPI contract is public and plans to publish the
reference. Update its status and the affected items: the contract is withdrawn, and the API pages wait until API
access is offered. Its decision that the API will be a Pro feature still stands.

## Done when

- `git grep -nE "api/docs|service-desc|agent:documentation"` finds nothing that ships to visitors. OpenAI's own
  `developers.openai.com/api/docs` links are fine.
- The hidden guidance names ChatGPT and Claude, and says direct API access is not offered.
- No public page mentions Pro or invites direct API use.
- `npm run verify` and the affected browser tests pass.
- It is deployed, and a live page's HTML and its Markdown version both show the new guidance.

## Order of release

1. Deploy this change to the website. It is safe on its own: MCP keeps working and `/api/docs` is still there.
2. Tell the `wl-bill-splitter` work it is live. That release can then go to production.

Publishing the new terms is a separate step in `wl-bill-splitter`. It asks everyone to accept the terms again.

## Not part of this

The ChatGPT 0.3.0 update (`tasks/chatgpt-plugin-delivery.md`), the Claude plugin, and any page announcing Pro.
