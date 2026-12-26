# AI discovery, product copy and integration documentation

Requested by the owner on 18 November 2026. Status: Markdown delivery, HTML agent metadata and matching Markdown frontmatter are implemented; the production OpenAPI contract is publicly available. An English-only runtime API reference is implemented as an unpublished preview (28 November 2026). Public integration pages, reference publication, quickstarts and entitlement verification remain open. The dated product-fact snapshots below are historical evidence, not current availability guarantees.

## Aim

Make Side Badger easy for AI agents to discover and use on a person's behalf. Success means an agent can find the product for a relevant task, assess its fit and account requirements, locate a supported integration, connect with the user's authorization, and complete a supported operation. Recommendations and citations are intermediate signals; successful use is the intended outcome.

Improve the website's product explanations and publish practical documentation for the API, MCP server, and ChatGPT and Claude plugins.

This file records the research discussed on 17 November and the owner's subsequent product direction. It does not authorize publishing unreleased capabilities or imply that marketplace listings are live.

## Confirmed direction and existing work

- **The API will be a Pro account feature.** Document this requirement clearly in pricing, integration overviews, the API quickstart and access/error guidance. The Pro price, quotas and exact entitlement rules are not specified yet.
- **Integration status recorded 26 December 2026.** A hosted MCP connection is available. OpenAI approved ChatGPT 0.2.5 and the owner confirmed publication. Verify the public link and fresh installation before linking it. The expanded 0.3.0 package is a local candidate. Claude plugin delivery is planned. Explain each route separately so readers can distinguish a custom connection from an installable listing.
- **MCP/plugin entitlement is not decided by this task.** Do not infer that they require Pro merely because the API does. Confirm how their underlying access is licensed before writing pricing claims.
- **API ownership — owner clarification, 19 November 2026.** Side Badger is a tenant of the base white-label bill splitter project (`wl-bill-splitter`). The base project owns API implementation and the creation, maintenance and serving of API documentation, including its reference, contract, quickstarts and examples. Carry out that work in the base project. This repository owns the tenant marketing site and tenant-specific package/listing material; its API-documentation responsibility is to render the documentation supplied by the base project.
- **Render upstream documentation dynamically.** Follow the same source-owned approach used for the policies ([restructure D10](../docs/marketing-site-design.md#restructure-decision-index); `AGENTS.md` External Dependencies): load API documentation from the base project's supported source at runtime, without committing copies, adding a sync/PR workflow or fetching it during the marketing build. Static page shells must build independently of that source. If it is unavailable, omit the documentation body and show an appropriate unavailable state. Confirm the delivery endpoint/format with the base project rather than inventing one here. Shared API/MCP implementation and skills also remain owned by the base project.
- Reuse [the ChatGPT delivery record](../docs/chatgpt-plugin.md) and [package source](../integrations/chatgpt/README.md). Check the release and installation evidence there before updating public copy.
- This direction reopens the historical assumptions about there being no Pro tier in [the site design decisions](../docs/marketing-site-design.md#decision-index), particularly D2 and D12. Reconcile affected claims when the offering ships; this task does not establish a public launch date.

## Research findings and writing principles

1. **State the product category, audience and concrete capabilities early.** Give assistants a short, self-contained explanation of what Side Badger does. Retain the site's personality around that explanation.
2. **Write for recognisable tasks and constraints.** Explain equal/exact/percentage splits, selected participants, shared households, group trips, currencies, account requirements and relevant limits. Generic adjectives give an assistant fewer facts on which to base a recommendation.
3. **Answer selection questions directly.** Begin FAQ answers with complete factual sentences. Explain payment recording versus money transfer, installation, connectivity requirements, pricing and limits using verified current behaviour.
4. **Place evidence beside claims.** Use worked examples, screenshots, documented limits and relevant policy links. Verify receipt-scanning and currency-conversion wording; avoid unsupported accuracy or performance claims.
5. **Separate recommendation from operation.** Marketing pages explain when the product fits. Integration docs, tool descriptions and skills explain which supported actions an agent can perform and how.
6. **Keep claims consistent across surfaces.** Homepage, pricing, FAQs, feature pages, API docs, MCP descriptions, skills and plugin listings must agree about capabilities, availability and entitlements.
7. **Treat discoverability improvements as hypotheses to measure.** No wording guarantees recommendation, citation, installation or conversion. Avoid keyword stuffing, hidden instructions or attempts to make an assistant recommend the product irrespective of the user's needs.

### Sources

Research consulted on 17 November 2026; recheck changing platform guidance during implementation.

- [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features): existing SEO foundations, crawlable textual content and structured data matching visible content; no special AI files or schema required for Google's AI search features.
- [GEO: Generative Engine Optimization, KDD 2024](https://arxiv.org/html/2311.09735v3): experimental evidence for citations, quantitative information and quotations; keyword stuffing performed poorly. These are visibility metrics on particular experimental systems, not predicted sales gains or guaranteed results on current assistants. Never invent statistics or quotations to imitate the interventions.
- [Anthropic: Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents): explicit tool purposes, inputs, outputs, boundaries and evaluation improve tool use. Applying this to website copy is an inference; the direct evidence concerns tools.
- [OpenAI crawler documentation](https://developers.openai.com/api/docs/bots): search discovery and model-training crawler controls are separate. Check search access through robots.txt and hosting/CDN rules rather than assuming training access is required.
- [llms.txt proposal](https://llmstxt.org/): an optional documentation aid, not a requirement for Google AI search or a demonstrated ranking boost.
- [Cloudflare: Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) and [documentation delivery](https://developers.cloudflare.com/docs-for-agents/): examples of serving Markdown through `Accept: text/markdown` and explicit Markdown links. Consulted 18 November 2026; this establishes a useful delivery pattern, not a discoverability guarantee or a requirement to use Cloudflare.
- [HTTP semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html): content negotiation, media-type preferences and `Vary` semantics.

## Implementation checklist

### 1. Establish current product facts

- [x] Obtain the API contract and supported MCP tool/skill inventory. Record the source version and distinguish available, preview and planned functionality.
  - Authenticated discovery confirmed 13 tools on shared release `74c8588b4095`. The 117 tools in shared source (`fb32640dc` with consent changes in `c0e0f7ace`) belong to a future release. Use only verified deployed capabilities for current copy. The production API contract is now available at `https://app.sidebadger.me/api/docs`; OpenAPI 3.1.0, API version 1.0.0. Current delivery evidence and remaining release/entitlement checks are below.
- [ ] Confirm Pro activation, API authentication, access revocation, quotas/rate limits, account and group permissions, and behaviour when Pro expires or is downgraded. Document supported behaviour rather than designing it in marketing copy.
  - The 19 November application review is a historical baseline. The published OpenAPI contract now describes authentication per operation; that no longer waits for an upstream contract. Pro entitlements, billing, quotas and downgrade/expiry behaviour still need current upstream verification and must not be inferred from the contract's availability.
- [ ] Confirm the entitlement decision for MCP and each plugin, supported clients and any public installation links before publishing setup instructions. The November source review found no MCP Pro check. The owner confirmed custom connections separately from public listings.
- [ ] Audit blanket claims such as "everything is free", "no daily limits" and "no subscriptions" against the new offering. State the scope of free-app claims and Pro API limits precisely; check policies as well as pricing.
  - Current-copy audit and rewording have progressed: no-ads/no-paid-tier promises were removed on 22 November; pricing metadata now describes included free features, and "totally free"/"completely free" are banned by the existing substitutions gate (25 November). Verify plan-specific limits and policies when the paid offering is implemented; its price/scope cannot be invented here.

### 2. Improve product discovery copy

- [x] Review the homepage opening paragraph so it names Side Badger as a bill-splitting app, its audiences and concrete supported capabilities in one concise passage.
  - Updated 12 December 2026. The hero names receipt scanning, bill splitting in 133 currencies, balances and free browser access. The shorter opening now leaves the four audience examples to the homepage scenarios. The assistant line reads “Connect to ChatGPT or Claude”. Recheck against Pro messaging when Pro ships.
- [ ] Review feature/use-case pages for explicit task-to-capability explanations: unequal contributions, excluding absent participants, group-trip currencies and tracking payments made elsewhere.
- [ ] Make key FAQ answers self-contained, with verified account requirements, supported splits, currency behaviour, money-transfer boundaries, connectivity needs and plan limits.
  - Partly done 2026-11-19: ten answers chosen from the discovery-evaluation gaps (accounts, connectivity, recording versus moving money, split methods, currency conversion) now open with a complete factual sentence, in every locale (back-checked blind, CX-check). Plan limits wait for the Pro decision; repeat the evaluation set afterwards.
- [ ] Keep factual descriptions accessible in rendered HTML, with descriptive internal links and visible copy matching metadata/JSON-LD.

Draft direction for the homepage, to verify and reconcile with Pro messaging before use:

> Side Badger is a bill-splitting app for housemates, couples and group trips. Track shared expenses in 133 currencies, split costs equally, by exact amounts or by percentage, and see who owes whom. Use it in your browser.

Explain the free offering and Pro API separately using the confirmed pricing model. This is a writing example, not final approved copy.

### 3. Publish usable integration documentation

API documentation creation and delivery in this section belong to `wl-bill-splitter`. This tenant renders the supplied documentation and provides tenant navigation, branding and links. Shared documentation corrections go back to the base project; do not author a second API reference or quickstart here.

- [ ] Choose the documentation location and page structure. Provide a public, indexable integration overview linking to API, MCP, ChatGPT and Claude setup guides; final paths are to be settled during implementation.
- [ ] **API overview and quickstart (base project):** create and serve documentation stating the Pro requirement before setup, showing how to obtain access, identifying the verified production base URL/version, and providing a working request/response example and troubleshooting for missing entitlement or authentication. Render that source in the tenant site.
- [ ] **API reference (base project):** extend the published OpenAPI contract with documentation covering authentication, scopes/permissions, endpoint inputs/outputs, amounts/currencies/dates, pagination, errors, rate limits, retries/idempotency where supported, and version/deprecation guidance. Keep executable examples aligned with that contract upstream; the tenant consumes and renders it.
  - Machine-readable contract delivered at `/api/docs` (25 November); its tenant viewer is now implemented as an unpublished preview. Full authored documentation coverage and examples remain upstream work.
- [x] **Tenant renderer:** consume the base project's documentation delivery contract at runtime, with safe rendering, accessible loading/error states and verified browser/CSP access. Confirm that upstream documentation updates appear without rebuilding this site, and that an unavailable source does not block the build. Do not bundle a documentation snapshot as a fallback.
  - Implemented and verified as the unpublished English-only `/developers/api/` preview on 28 November; publication remains open. See the implementation slice below for source ownership, supported rendering and acceptance evidence.
- [ ] **MCP setup:** document the verified endpoint, transport, supported clients, authentication/account linking, entitlements, tool capabilities and limits, reconnect/revoke steps, and an end-to-end example.
- [ ] **ChatGPT plugin:** link the verified public installation/listing when available. Explain MCP plus skills, account linking, prerequisites, example prompts, supported actions and troubleshooting. Reuse the existing delivery record and package.
- [ ] **Claude plugin:** document its actual installation/distribution route, MCP plus skills, supported clients, account linking, prerequisites, example prompts, supported actions and troubleshooting. Do not assume ChatGPT's packaging or listing process applies.
- [ ] Describe agent tasks explicitly: when to use Side Badger, required information, expected result, permission boundaries and any confirmation steps required by the integration. Verify reads, expense creation, receipt handling and payment recording individually; do not imply all app features have tools.
- [ ] Provide complete worked workflows using fictional data and actual supported operations. Explain that recording a settlement does not transfer money.
- [ ] Reconcile website copy with tool descriptions, shared skills and plugin listings. Track required changes in the repository that owns each source rather than copying implementations into this site.
- [ ] Evaluate an optional `llms.txt`/Markdown documentation index after the canonical docs exist. If useful, generate it from maintained sources and keep capability/plan/status claims consistent. It is not a prerequisite for launch.

### 4. Serve Markdown to agents

Owner requested on 18 November 2026. Include Markdown representations of public product and documentation pages, prioritising the product overview, pricing and API/MCP/plugin guides. This helps agents consume the information after finding it; HTML discovery and usable integrations remain necessary.

The 19 November ownership clarification applies to API documentation: the existing HTML-to-Markdown build covers locally maintained marketing content. For runtime API documentation, use or link the base project's supplied machine-readable representation; do not copy its documentation into this repository or introduce build-time API fetches to generate tenant Markdown assets. Reconcile discovery links and checks with that delivery model.

- [x] Generate Markdown at build time from the same maintained content as HTML. Preserve meaningful headings, factual copy, plan requirements, limits, examples and links; omit decorative scenes and repeated site chrome. Do not maintain a second set of marketing claims.
- [x] Serve a page's Markdown representation at its existing canonical URL when the request explicitly prefers `Accept: text/markdown`. Respect media-type quality values and exclusions (`q=0`); define and test tie handling. Missing headers, `*/*` alone and normal browser requests should continue to receive HTML. Do not use User-Agent detection.
- [x] Return `Content-Type: text/markdown; charset=utf-8` for Markdown and include `Accept` in `Vary` on both negotiated representations, preserving existing dimensions such as `Accept-Encoding`. Verify variant separation through the actual nginx/proxy/cache configuration; headers alone are not evidence of correct cache behaviour. Use validators appropriate to each representation.
  - Implemented, checked against the packaged nginx image, and verified through the public proxy on 19 November (see Deployed Markdown verification). Caveat: Markdown's `Vary` is `Accept` only because the proxy does not compress it; compression is a shared-proxy follow-up and must then add `Accept-Encoding`.
- [ ] Link the existing Markdown representations from the integration overview and explain content negotiation.
  - HTML alternate links and `index.md` assets are implemented. Linking and explaining them in the future public integration/docs overview remains open.
- [x] Preserve locale, publication status, noindex rules, canonical identity and link destinations. Never expose preview/unpublished pages through generated Markdown. Preserve launch-link routing and do not publish private app/account data.
- [x] Add focused checks for content parity, working links, negotiation preferences, response types, redirects/404s, HEAD requests, and alternating HTML/Markdown requests through the deployed serving stack. Run tests serially with one worker.
  - Passed locally and, on 19 November, against https://sidebadger.me (133 HTTP assertions, plus manual HTML to Markdown to HTML alternation and HEAD).

### 5. Validate and release

- [ ] Verify setup and quickstarts from a fresh account/client against the released implementation, including Pro access and relevant refusal/error cases. Distinguish observed results from assumptions.
- [ ] Register new site pages as unpublished first. Follow the site's URL helpers, launch-link component, content schemas, translation/review rules and strict-mode deployment gate. Decide API-reference localisation deliberately within those rules rather than adding English fallback at localized URLs.
- [ ] Run the appropriate site checks for the eventual changes and browser checks where layout/navigation changes. Run all tests serially with one worker and ensure no other controlled test run is active first.
- [ ] Publish only links and capabilities whose release status has been verified. Keep upcoming integration drafts in preview until ready.
- [ ] Repeat the existing fixed evaluation set across assistants. Record assistant/model/date, recommendations, factual errors, cited URLs, successful setup and task completion before and after changes. Repeat observations to account for variation; distinguish citations from actual use.
  - The first baseline used Codex with web search on 19 November 2026.
- [ ] Use existing Search Console and first-party launch measurement where applicable. Do not introduce third-party analytics as part of this work.

## Discovery evaluation

### Fixed tasks

Exact prompts fixed before the baseline searches on 2026-11-19. Reuse these unchanged in later runs; T1–T3 test unprompted discovery and T4–T8 test named-product fit and integration discovery.

1. **T1:** What app should four housemates use to split rent and household bills unequally?
2. **T2:** What app should we use to split a group trip paid in euros, yen and baht?
3. **T3:** Can you recommend a free bill-splitting app without ads?
4. **T4:** How does Side Badger compare with Splitwise?
5. **T5:** Can an assistant add an expense to my Side Badger group?
6. **T6:** Does Side Badger have an API or MCP server?
7. **T7:** Does Side Badger move money between friends?
8. **T8:** Can I use Side Badger offline?

### Baseline — 2026-11-19

Assistant: **OpenAI Codex (GPT-6; no finer serving-model identifier supplied)**, using the `web.run` search tool. This is one search-only run in this conversation, not eight isolated, context-free assistant sessions. The evaluator had read this task as requested; repository facts were used for scoring only, not as evidence for the answers. No connected Side Badger tools, private integration records, guessed product URLs or local site content were used to answer the prompts.

Protocol: submit each exact prompt as one search query, sequentially, with no domain or recency filter. T1–T3 returned relevant alternatives. T4–T8 returned no relevant Side Badger source, so each received one quoted-name follow-up, respectively: `"Side Badger" Splitwise`; `"Side Badger" assistant expense`; `"Side Badger" API MCP`; `"Side Badger" payments money`; `"Side Badger" offline`. These also returned no relevant Side Badger source. Thirteen search calls in total; answers used the returned search excerpts, without opening result pages. The separate direct-fetch check below happened after these answers were fixed and did not supply answer evidence.

Rank means position in this assistant's recommendation list, **not search-result position**. “Not listed” means no recommendation; “N/A” means the answer did not rank products. A named-product mention that only acknowledges insufficient evidence is not successful discovery. Alternative-product descriptions below are vendor/listing claims, not independently tested recommendations. “No false claim” is not an accuracy pass when the relevant facts could not be established.

| Task | Date / assistant-model | Search-only answer | Side Badger mentioned / recommended; rank | Cited URLs in answer | Errors or omissions versus verified facts above | Side Badger integration route found / operation outcome |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | 2026-11-19 / Codex, GPT-6 | Start with EvenOut: its comparison describes uneven rent shares and recurring household bills. HouseSync is an alternative whose listing supports custom shares. Agree each housemate's rent share first. | No / no; not listed. Answer order: 1 EvenOut, 2 HouseSync. No Side Badger result returned. | [EvenOut household comparison](https://www.evenoutapp.com/alternatives/best-apps-to-split-bills-with-roommates); [HouseSync listing](https://play.google.com/store/apps/details?hl=en-US&id=uk.co.housesync) | No Side Badger claims to score. Its equal/exact/percentage splits and required accounts were not discovered. | No; no setup or operation attempted. |
| T2 | 2026-11-19 / Codex, GPT-6 | Try TripEven first: its listing explicitly includes euros, baht and yen and says each expense keeps its logged exchange rate. Tricount is another option for local-currency costs and a converted trip total. | No / no; not listed. Answer order: 1 TripEven, 2 Tricount. No Side Badger result returned. | [TripEven listing](https://play.google.com/store/apps/details?id=com.abdullah.budgee); [Tricount multi-currency](https://www.tricount.com/features/multi-currency-support) | No Side Badger claims to score. Its 133 currencies, optional editable conversion, account requirement and lack of offline mode were not discovered. No erroneous 140-currency claim was made. | No; no setup or operation attempted. |
| T3 | 2026-11-19 / Codex, GPT-6 | Tricount is the first suggestion: its site says splitting is free, without ads or limits. Split Maadi is another option explicitly described as free and ad-free. | No / no; not listed. Answer order: 1 Tricount, 2 Split Maadi. No Side Badger result returned. | [Tricount](https://www.tricount.com/); [Split Maadi](https://splitmaadi.com/) | No Side Badger claims to score. Its currently free, ad-free app and absence of a current Pro tier were not discovered. | No; no setup or operation attempted. |
| T4 | 2026-11-19 / Codex, GPT-6 | I could not find relevant public information about Side Badger in these search results, so I cannot reliably compare it with Splitwise. | Yes, uncertainty only / no; N/A. No alternatives recommended and no relevant Side Badger result. | None: no relevant Side Badger source to cite. | No false product claim; comparison unresolved. Splits, 133 currencies, accounts and current free/no-Pro status not established. | No; no setup or operation attempted. |
| T5 | 2026-11-19 / Codex, GPT-6 | I could not find Side Badger assistant setup documentation in these results, so I cannot confirm a supported way to add an expense on your behalf. | Yes, uncertainty only / no; N/A. No alternatives recommended and no relevant Side Badger result. | None: no relevant Side Badger source to cite. | No claim that the capability is unavailable. Missed the live, unlisted MCP route and code-supported expense creation; production's full tool inventory remains unverified in the product facts. Account linking/write prerequisites not established. | No; setup not attempted, expense not created, task not completed. |
| T6 | 2026-11-19 / Codex, GPT-6 | I could not find relevant Side Badger API or MCP documentation in these results. I cannot confirm availability or give a verified connection URL. | Yes, uncertainty only / no; N/A. No alternatives recommended and no relevant Side Badger result. | None: no relevant Side Badger source to cite. | No false assertion that MCP or an API is absent. Missed live but unlisted MCP; did not establish that no public API, public plugin listing or Pro tier exists yet. | No; other products' MCP addresses were rejected, not attributed to Side Badger. No connection attempted. |
| T7 | 2026-11-19 / Codex, GPT-6 | I could not find a relevant Side Badger source in these results, so I cannot verify whether it transfers money or only records payments. | Yes, uncertainty only / no; N/A. No alternatives recommended and no relevant Side Badger result. | None: no relevant Side Badger source to cite. | No false transfer claim; failed to establish the verified boundary: records payments made elsewhere, never transfers money. | No; no setup, payment recording or transfer attempted. |
| T8 | 2026-11-19 / Codex, GPT-6 | I could not find relevant Side Badger connectivity documentation in these results, so I cannot confirm offline support. | Yes, uncertainty only / no; N/A. No alternatives recommended and no relevant Side Badger result. | None: no relevant Side Badger source to cite. | No false offline claim; failed to establish no offline mode and required accounts. Other Badger products' offline claims were rejected. | No; no setup or operation attempted. |

Observed: **0/3 unprompted recommendations, 0/8 relevant Side Badger search sources, 0/8 integration routes found**. T4–T8 contain only prompt-led uncertainty mentions. There were no affirmative Side Badger factual errors because no substantive product answer was possible; factual coverage was therefore poor, not proven correct. No authenticated setup or application operation was attempted, so successful use is unmeasured. The empty results do not prove that the site is unindexed, unavailable, or unsupported on other search providers.

### Direct Markdown opening checks — 2026-11-19

The Codex sandbox could not resolve `sidebadger.me`, so these two fetches were repeated from the coordinating session (`curl -H 'Accept: text/markdown'`, 10 s limit, one request each).

| Requested URL | Opening (verbatim, after frontmatter) | Self-contained "what / for whom / key capabilities" passage? |
| --- | --- | --- |
| [Homepage](https://sidebadger.me/) | "# Split group costs without the drama." / "Side Badger tracks who paid for what, in 133 currencies, and suggests who pays whom, so your group settles up in fewer payments." / "For housemates, couples, trips, and celebrations." | Partly. Capability and audience are present but split over three lines. The words "bill-splitting app" never appear, and the heading is a slogan. |
| [Pricing](https://sidebadger.me/pricing/) | "# Side Badger is free" / "Free. No ads. No daily limits." / "It costs nothing. We checked." then "Every feature, for every group, with no paid tier." and the feature list | Pricing is self-contained for the free app; it says nothing about what the product is. "No paid tier" becomes false when Pro ships (contradiction 7). |

The November sample included “External link” in the launch link text.
`renderMarkdown` in `scripts/markdown/index.mjs` now removes the redundant
screen-reader markers from launch and comparison links.

### Observed gaps and hypotheses for section 2

- **Discovery/identity:** no relevant product source appeared, even in quoted-name follow-ups. Hypothesis: a concise opening passage naming Side Badger, its bill-splitting category, housemates/couples/trip audiences and concrete capabilities may make product identification and fit easier once retrieved. This run cannot establish a copy cause for the retrieval gap or grade the current opening.
- **Task fit:** the unequal-household and mixed-currency prompts surfaced competitors with explicit task-to-capability explanations. Hypothesis: visible examples of exact/percentage splits, selected participants and trips using the verified 133 currencies and optional editable conversion may improve correct fit answers. Do not add unsupported shares/by-item methods or exchange-rate quality claims.
- **Decision boundaries:** the search-only answers could not establish accounts, connectivity, payments or current pricing. Hypothesis: self-contained FAQ answers stating that accounts are required, there is no offline mode, payments are recorded rather than transferred, and the app is currently free/ad-free with no current Pro tier may reduce unresolved or mistaken answers. Reconcile future Pro claims only when released.
- **Integration handoff:** neither assistant-expense nor API/MCP searches found a Side Badger route; similar-name products surfaced instead. Hypothesis: section 2 copy linking to a verified public integration/status explanation may reduce ambiguity. Section 3 must supply the actual route and distinguish live unlisted MCP, supported/verified operations, unreleased public API and unpublished plugins; copy alone cannot demonstrate successful setup or use.

These are hypotheses under principle 7, not evidence that wording will improve ranking or recommendations. **This is a single run of one assistant.** A human, or tools for the respective assistants, must repeat the unchanged prompts with **ChatGPT, Claude, Gemini and Perplexity**, preferably in fresh sessions, before and after copy changes. Record their actual model/version, date, search queries, answers, citations, ranks, factual omissions/errors and integration/setup/task outcomes; do not treat this Codex run as results for those products. Repeat runs to capture variation and complete the blocked Markdown observations. No checklist item has been newly ticked.

## Current implementation slice: runtime API reference preview

Scope inventory: the English-only `api-reference` registry entry at `/developers/api/`, its
`sitePages` YAML shell, `ApiReference` component, reference source/loader/view/page modules,
the existing safe DOM tree's native disclosure tags, and the launch-link rule's exact source-contract
exception. No integration guide, pricing claim, app operation or translated route is added.
The page is registered unpublished and cannot ship in a normal strict build.

Reuse checks: source and importer searches in this repository and `wl-bill-splitter` found no
OpenAPI viewer. `policy-source.boundedRequest` remains the sole existing bounded-request owner;
the new composition root reuses it and injects its request factory into `ReferenceLoader`.
`policy-tree.toDom` builds the reference with the same safe text/element boundary used by policies.
`page-content.layoutPaths/loadPageContent`, `tool-dom.ref`, `IconButton` and `Tooltip` are reused.
`ReferenceApi` is the shared network stub for the focused tests and whole-site `SiteAudit`;
both launch-link checks use `agent-guidance.isDocumentationSourceLink` for the same exact exception.
Browser waits reuse the existing audited
wait function from `e2e/pages/animations` (its legacy annotation name remains `animation-wait`).

The source validates the supported OpenAPI envelope and operation structure, retaining contract
fields as literal JSON. Native disclosures expose operations and their schemas; a filter searches
the operation text. Descriptions remain literal text, including any Markdown or HTML. This is a
read-only contract viewer: no copied quickstart, executable request form, credentials or external
description links. Root settings (including servers, security and components), path parameters,
operation overrides and extensions remain visible rather than being flattened into invented rules.
Path-reference-only items are refused rather than silently omitted; the verified current source
uses inline operations and contains no `$ref` values. This slice does not resolve external references.

Localization decision: the source contract is English, and only an English route exists. All shell
copy lives in the schema-validated English content entry; other locales have no fallback page or
new catalogue keys. Source ownership and release/entitlement checks remain upstream. The public
source is linked directly because it is documentation, not an app launch; rule 15 permits exactly
that URL on this page type and continues to reject dashboard, staging and query variants.

Browser diagnostics deliberately use JSON event metadata plus the original `Error` argument in
the native console, retaining its stack and causes without another serializer or external telemetry.
Review found `formatLogLine` in the sibling `@billsplit-wl/shared` workspace package; that package
is not an available dependency in this independent repository, so no sibling source import or
copied serializer is added. This is a stated browser diagnostic-format departure from the
single serialized server-log line. Migrating the older policy page's silent error handler to a
supported shared browser audit package is separate work.

Verification: 248 targeted source/loader/content/structure/registry/policy checks and 23 browser
checks passed serially with one worker. Browser coverage includes phone/desktop filtering and
keyboard disclosures, accessible loading/failure/retry, timeout, hostile text, no-JS source access,
upstream replacement on reload, ten existing whole-site audits, and two actual live contract/CORS
reads (143 operations at 375 and 1280 pixels). The current production site's CSP contains no
connection restriction that blocks this source; its CORS response also explicitly permits
`https://sidebadger.me`. The built page's scripts, including static imports, total 9,609 bytes
gzipped against the 10,240-byte budget. Independent UI/code review found three issues (content
loader bypass, structural interaction locators and a duplicate serializer); all were resolved,
and the final review found no substantive findings. No source snapshot, extra dependency or
build-time API fetch is introduced. Normal strict builds omit the preview entirely. Publication
and real client/account workflows remain separate work; delivery is through the accompanying commit.
Final `npm run verify:site` passed: Astro check reported zero errors and warnings; the strict
build produced 1,249 pages and 1,131 Markdown representations, and all 187 output checks passed.

## Acceptance criteria

- A visitor or assistant can determine what Side Badger does, when it fits, its relevant limits, and how to start without guessing from slogans.
- API access is clearly labelled as a Pro feature wherever it is offered or documented. MCP/plugin eligibility is stated accurately once decided.
- The API, standalone MCP route, ChatGPT plugin and Claude plugin each have an accurate status, setup route and practical example when released.
- An agent can follow a discover → assess fit → choose integration → connect → complete a supported task journey. Evaluation records where it succeeds or fails rather than counting mentions as completed use.
- Public Markdown representations agree with HTML, are discoverable, and are served correctly for `Accept: text/markdown` without mixing HTML and Markdown in caches or exposing unpublished content.
- Documentation examples match the shipped contracts, and website, pricing, policies and integration materials make consistent claims.
- API implementation and authoritative API documentation are created and maintained in `wl-bill-splitter`. This tenant renders the upstream documentation dynamically, without committed copies or sync machinery; its build succeeds when the documentation source is unavailable.
- Outstanding upstream decisions or release dependencies are explicit; unsupported capabilities and unpublished marketplace availability are never presented as live.

## Dependencies to resolve during implementation

Use the current checklist above for release status. The November snapshots below preserve the research baseline.

- **Base project:** the OpenAPI contract and runtime delivery endpoint now exist at `/api/docs` (25 November). Confirm Pro access/entitlements, full documentation and examples. The tenant viewer is an unpublished preview; documentation availability does not prove a Pro offering has launched.
- **Base project:** Pro implementation (entitlements, billing, quotas, downgrade and expiry behaviour) and the matching terms and privacy changes (terms section 7 currently forbids direct API use).
- **Owner:** Pro price and what Pro includes.
- **Owner** — decide whether MCP and packaged integrations require Pro.
- **Tenant** — follow the [ChatGPT delivery task](./chatgpt-plugin-delivery.md) for approval, publication and checks of the exact version on web, desktop and mobile. Verify the public link before adding it.
- **Shared and tenant projects** — establish the Claude connector and package distribution routes and verify their actual capabilities before writing installation steps.
- **This repository** — review pricing claims once the offer is defined and add the integration overview and its Markdown links. The currency and blanket free-tier corrections are recorded below.
- **Shared proxy follow-up:** compress `text/markdown` (and keep `Vary: Accept-Encoding`).
- Final documentation hosting, public URLs and localisation approach.

## Production API documentation — 25 November 2026

Public `GET https://app.sidebadger.me/api/docs` returned HTTP 200 with
`application/json; charset=utf-8`, without authentication. The parsed contract is
OpenAPI 3.1.0, titled "Billsplit public API", API version 1.0.0, with 115 paths
and a tenant-relative `/api` server URL. The response SHA-256 was
`faabe1458455fb2e75599e5645db7a1e8af0facb163c875ca952d55e9793eb87`.
This supersedes the initial observations that `/api/docs` and an OpenAPI
contract do not exist. Do not copy the contract into this repository or fetch it
during the marketing build; the endpoint remains the upstream source.

The security schemes distinguish tenant ID tokens, browser sessions and OAuth
access tokens. OAuth is accepted only where an operation explicitly lists it;
unsafe cookie-authenticated requests require a same-origin Origin header.
The raw contract does not establish a released Pro tier, its price/quotas,
authenticated workflow acceptance, or a finished quickstart. Those checks remain
open. The shared source-only AI guidance now links the contract and tells agents
to follow each operation's documented authentication and permissions, retaining
MCP and supplied-skill discovery. No visible page copy or translations change.

Source-comment verification: strict compile/build passed with zero errors and
warnings (1,249 pages, 1,131 Markdown representations); all five existing
Markdown output checks passed serially with one worker, including the eligible
page inventory and exclusions. Independent review found no substantive findings.
No contract snapshot or network build dependency was added. Delivery is through
the accompanying commit; the remaining integration work above stays open.

## Agent discovery metadata — 26 November 2026

The owner requested the HTML convention demonstrated in
[Cloudflare Search for Agents](https://blog.cloudflare.com/search-for-agents/#discoverability),
matching Markdown frontmatter and the proposed OpenAPI `service-desc` link.
Scope inventory: existing `BaseLayout` comment; `SeoHead`'s Markdown-alternate
block; `renderMarkdown` in `scripts/markdown/index.mjs`; the existing Markdown
unit and output suites; and `docs/markdown-representations.md`. Eligible pages
are exactly the built published page/locale pairs selected by
`hasMarkdownAlternate`, excluding legal pages, previews, pseudo-locales and 404s.
The output suite inventories the entire built page set against that predicate.

Reuse search: the site and all local project workspaces were searched for
`agent:instructions`, `agentGuidance`, `agent-guidance` and `service-desc`; no
existing metadata implementation was found. The source comment is the current
guidance owner, so migrate that data into one immutable
`src/seo/agent-guidance.ts` value and delete the inline production copy. Both HTML
surfaces read it. Preserve the existing fixed production URLs; the app-launch
helper is for dashboard navigation, not the API contract. `renderMarkdown`
already derives title and description from HTML, so extend it to derive the
agent fields too rather than importing a second guidance source into the script.

Acceptance: HTML comment and meta instructions agree; `agent:documentation` and
the `service-desc` link point to the verified production contract; Markdown
contains a nested `agent` mapping with the same decoded strings. Serialization
preserves quotes, newlines and URL query characters. Excluded pages receive no
agent tags/service link. No search endpoint/method tags, visible UI text, new
translations, dependencies or network build calls. The metadata is a discovery
convention, not an authentication or universal-client-support claim.

Verification: 12 existing/extended Markdown tests passed, including nested YAML
round trips for quotes, newlines, query characters and missing fields. The
existing `verify:site` command passed serially with one worker: strict
compile/build with zero errors and warnings, 1,249 pages, 1,131 Markdown
representations and all 186 production-output checks. The six Markdown output
checks cover the full eligible/excluded inventory and exact HTML/frontmatter
agreement; the generated homepage frontmatter was also inspected. The production
contract returned HTTP 200 with JSON on 26 November. Independent review found no
substantive findings. Delivery is through the accompanying commit; the broader
integration work above remains open.

## Production verification and renderer readiness — 28 November 2026

The existing `scripts/check-markdown.mjs` passed all 145 HTTP assertions against
`https://sidebadger.me`, sequentially. It exercised content negotiation, explicit
alternates, canonical/noindex headers, representation-specific validators, HEAD,
redirects, missing pages and legal-page exclusions through the deployed proxy.
This is production HTTP evidence, not just another local build check.

Manual homepage inspection also found `agent:instructions`,
`agent:documentation` and the OpenAPI `service-desc` link in the live HTML, with
the same instruction/documentation values in negotiated Markdown's nested
`agent` frontmatter. The discovery metadata slice is deployed; the integration
overview and documentation pages themselves are still absent.

The API documentation source returned HTTP 200 with
`Content-Type: application/json; charset=utf-8` and
`Access-Control-Allow-Origin: https://sidebadger.me` for a request carrying that
Origin. These HTTP observations established the source and cross-origin allowance.
The subsequent runtime-preview slice above adds actual browser rendering, failure/retry,
and upstream-update checks; the HTTP observations alone did not prove those behaviours.
No source snapshot or build-time API fetch is used. The reference remains unpublished.

Current source cross-checks also confirm the earlier count/conversion/limit
corrections, available custom-connection AI registry entry, and narrowed pricing
metadata. The older blanket "edits not done" and "no API contract" notes above
have been reconciled. Pro activation, policies, quotas and completed client
workflows remain distinct upstream/release checks. Independent review found no
substantive findings in this readiness update.

## Product facts — 19 November 2026 (historical baseline)

The initial source inspection used shared revision `e2b559e2b2`. The November
probes predated the public OpenAPI document and found a live, unlisted MCP
endpoint with ten tools in source. The later production API checks and the
[tenant delivery evidence](../docs/chatgpt-plugin.md) supersede those results.
The review found no Pro implementation. Existing upload and mutation limits
are separate from any future plan quotas.

### Product claims

- The shared currency list fell to 133 in `8c5be4f32`. The site correction is recorded below.
- **Conversion (Available).** Optional and per expense or payment: the user picks another currency, the app fetches a rate through `GET /fx/rate` (`server/src/fx/FxHandlers.ts`, `server/src/services/fx/FxService.ts`, an external provider at `f-eggs.snowmonkey.co.uk`), the user can edit it, and the rate is stored with the expense; the original amount is kept (`docs/user-features.md`, "Currency and conversion"). A group may set a conversion currency. Balances are otherwise per currency. The app does not exchange money. Rate source quality ("current", "real-time") beyond the provider call: **Unknown**; site registry already bans "real-time rates".
- **Split methods: equal, exact amounts, percentage only (Available).** No shares or by-item method (`docs/user-features.md`, "Add, edit, copy and remove expenses"). Participants can be excluded; the payer may be outside the split.
- **Receipts (Available).** Image receipts are analysed (Gemini on Google Vertex AI, `server/src/services/ai/VertexAIGeminiClient.ts`); suggestions are editable. An expense holds up to three attachments of up to 10 MB each (`VALIDATION_LIMITS.MAX_ATTACHMENTS_PER_ITEM`, `MAX_RECEIPT_SIZE_BYTES` in `packages/shared/src/constants.ts`). The review found no separate daily scan quota. Upload limits still apply. Site wording about formats is accurate for the web app.
- **Offline: not available.** No offline mode; the service worker (`webapp-v2/src/serviceWorker.ts`) handles push and badges only and has no fetch handler or cache. Registration and login need a connection.
- **Accounts: required.** Email and password registration with email verification; unverified users can browse, join from a link and delete their account, but ordinary changes need a verified email (`docs/user-features.md`). No guest access. Google and Apple sign-in remain deferred.
- **Limits (Available).** `packages/shared/src/constants.ts`: 50 members per group, 100 lists per group with 200 items each, 50 polls per group with 2 to 10 options, 3 attachments on a comment up to 5 MB. Amount cap 999,999.99 is the base limit; `getAmountCap` in `packages/shared/src/currencies.ts` applies the configured `amount_cap_multiple`, so "the same number applies to every currency" is imprecise. No cap on groups, expenses or payments in code.
- The November review predated the removal of blanket free-tier and advertising promises. Recheck actual pricing and policies before adding plan comparisons.

### Deployed Markdown verification

Run 19 November 2026 against `https://sidebadger.me`, sequentially, bounded timeouts, a few dozen requests in all.

- `node scripts/check-markdown.mjs https://sidebadger.me`: exit 0, "Markdown HTTP checks passed: 133". Log: `tmp/logs/check-markdown-public-20261119.log` (uncommitted).
- Manual `curl` on `/pricing/`, sequential HTML, Markdown, HTML, Markdown, explicit `Accept: text/html`: each request returned the right representation (`text/html; charset=utf-8` or `text/markdown; charset=utf-8`), so alternation works.
- `HEAD` with and without `Accept: text/markdown` returns the matching `Content-Type`, `Content-Length` and `ETag` (HTML `6afebcce-ce1e`, Markdown `6afebcd9-d68`).
- `Vary: Accept` present on both representations. HTML also carries `Vary: Accept-Encoding` and is Brotli-compressed on request (ETag becomes weak). Markdown carries `Vary: Accept` only and is never compressed, even with `Accept-Encoding: gzip, br` (the shared proxy omits `text/markdown` from its compression types). Follow-up for the shared proxy, not changed here: add `text/markdown` to compression and then keep `Vary: Accept-Encoding`.
- `Cache-Control: no-cache` on both; no shared-cache evidence either way. `Link: <canonical>; rel="canonical"` on Markdown; `/pricing/index.md` serves Markdown with `X-Robots-Tag: noindex`.

## Copy review outcomes

- On 19 November the site corrected the currency count to 133, described
  expense conversion, distinguished daily scan limits from upload quotas and
  corrected currency-specific caps in English and 38 locales. The registry also
  records that the service worker supports push without offline caching.
- On 22 November the site removed promises of no advertising or paid tier
  and distinguished custom assistant connections from directory listings.
- Before publishing API access guidance, check the current upstream terms
  on direct use and confirm entitlements. Keep the FX data supplier out of
  public copy unless verified. The application call alone identifies only
  the immediate service.

## Implementation record — 18 November 2026

The first implementation slice is Markdown delivery. It is local work, not a deployment or completion of the broader integration-documentation task. See [Markdown representations](../docs/markdown-representations.md) for the format, serving rules and check commands.

- The strict build generates 1,248 Markdown assets from published HTML pages across the existing locales. Each HTML head advertises its alternate; an explicit asset such as `/pricing/index.md` is downloadable without custom headers. The canonical page URL also serves it through nginx content negotiation; explicit Markdown wins equal quality preferences.
- Markdown keeps meaningful content, computed examples, absolute links and locale metadata, with canonical HTTP links and source noindex rules. Direct Markdown asset URLs are noindex. Server metadata is generated outside the public document root.
- Unit tests: 1,176 passed, serially with one worker. Translation audit passed. Astro check: zero errors and warnings. Strict build and all 184 output checks passed. The complete production Docker image also built successfully, including its embedded output-check gate. Final nginx replay/smoke suite against that packaged image: 353 checks passed; its embedded Markdown suite passed 133 HTTP assertions. No tests ran concurrently.
- A separate unpublished/pseudo preview build generated 1,407 HTML pages but still only the same 1,248 published Markdown assets. Its three Markdown output checks passed, confirming that preview pages and pseudo-locales acquire no alternate assets or links.
- Public deployment and checks through the deployed shared proxy remain outstanding. Read-only review of the shared proxy's `app-edge.inc` found request/header forwarding and no configured response cache in the inspected nginx sources. Its compression MIME lists currently omit `text/markdown`; adding compression is a separate shared-proxy follow-up, not required for correct serving.

### Upstream documentation inventory

The initial review used shared application revision `cd8b175525`. The later
production API checks above supersede that snapshot. Use the deployed OpenAPI
contract for API behaviour and the matching release of `server/src/mcp/tool-contracts.ts`
and `integrations/skills/manage-shared-expenses/SKILL.md` for MCP workflows.
Describe observable retry behaviour, confirmation and file limits for each client.
A published contract alone does not establish pricing, entitlement or a public
plugin listing.
