# Marketing site follow-ups

The redesign and both content releases have shipped. This tracker retains the
remaining work; completed implementation and verification records remain in Git
history. Design decisions, including the separate “restructure Dn” index, live in
[marketing-site-design.md](../docs/marketing-site-design.md). Translation rules
live in [i18n.md](../docs/i18n.md#translation-wording-and-review), with dated
review input in [fluent-review-notes.md](../docs/fluent-review-notes.md).

## Product screenshots

- [ ] Complete P35 using the app project's supported capture tooling and seeded
  fictional scenarios. Recheck that dependency before implementation rather
  than inventing a capture pipeline here. This site owns the
  [shot inventory and asset requirements](../docs/marketing-site-design.md#shot-list),
  optimization and placement. On 12 December 2026, all S01–S21 entries in
  `src/data/screenshots.ts` were still marked `missing`. English placeholders
  remain English-only; localized pages must not substitute them.

## Search and conversion measurement

- [ ] Confirm Search Console access and the domain property, sitemap submission
  and baseline exports. Check current homepage and pricing snippets; request
  recrawling if the old perpetual-free wording remains. Google chooses the
  timing and snippet text.
- [ ] Confirm read access to the edge launch-counter data in Loki. Review search
  and launches at four, eight and twelve weeks after the relevant release,
  recording which release and date windows each comparison uses. Include
  `/go/app/` counts by `from`, and returning-phone sign-ins using `cta=header`
  and `cta=menu`. The old `cta=hero-sign-in` link was removed on 21 November.
- [ ] From **18 December 2026**, compare four weeks before and after the
  20 November receipt-hero release using `/go/register/` with
  `from=home&cta=hero`. The 21 November redesign is part of that same observation
  window. Segment the later change to the hero and calculator navigation
  by actual deployment time. Compare `cta=tool-result` and `cta=footer-cta`
  for each calculator alongside home launches. These are clicks, not completed
  registrations. A change in clicks is a signal, not proof of causation.
- [ ] Record production PageSpeed Insights and available CrUX field data against
  p75 LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1. Keep lab results separate from
  field evidence and record when field data is unavailable.

## Release quality and maintenance

- [ ] Validate calculator messages and locale at the browser boundary in
  `src/components/tools/{rent,split}-calculator.ts`. Both currently accept
  missing JSON as `{}`, assert its type and default a missing locale to English.
  Check the required fields against the Astro producers before binding controls.
  Apply the same check to the position template in `SceneWorlds.astro`.
  Cover missing and malformed markup with focused tests. In `rent-engine.ts`,
  pass validated numbers to the calculation instead of parsing twice and
  casting the second result. Preserve field errors for invalid user input.

- [ ] Arrange fluent human reviews for priority markets before a marketing
  drive, beginning with locales receiving at least 50 monthly Search Console
  clicks. Review each locale's published pages in one pass using the durable
  review notes. Only a named fluent human can assign `reviewed`; agent
  back-checking is not human approval.
- [ ] Complete real-device homepage acceptance for iOS toolbar behavior and
  VoiceOver. Automated viewport and axe checks do not establish that acceptance.
- [ ] Recheck the Splitwise comparison against its primary sources by
  **22 February 2027**, then update its `asOf` and evidence. The page promises a
  quarterly review; do not infer features absent from a competitor's own pages.
- [ ] Verify Jenkins commit-status publication and the current `main` branch
  protection requirements. Require the current full verification status once
  available, rather than obsolete TeamCity checks. Shared CI administration
  belongs to the infrastructure project; [docs/ci.md](../docs/ci.md) describes
  the current deployment gate.

## Related work and dependencies

- API/MCP/plugin documentation and discovery work belongs to
  [ai-discovery-and-integration-docs.md](./ai-discovery-and-integration-docs.md).
  ChatGPT review and publication belong to
  [chatgpt-plugin-delivery.md](./chatgpt-plugin-delivery.md).
- Translated, legally reviewed policies belong to the app project. Until those
  versions exist, localized marketing policy pages retain the translated
  English-only notice and render the authoritative English policy.
