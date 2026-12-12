# Calculator results and first visits

The live split and rent calculators lost their results on a round trip through
registration in Chromium. Their first controls fell below a 390 × 844 screen.
The rent tool rounded the ratio before dividing money, moving £7 between two
people on £2,100 at a 1:2 income ratio.

## Scope and checks

- Both tool pages share ToolPageLayout, ToolResultFooter and LaunchAppCta.
  Keep the calculation open locally, offer Copy link before registration and
  distinguish a new group from importing a result. Cover result and closing
  registration links and header/menu sign-in. Keep the current privacy model.
- Rent by room size and income, with optional bills, should default to proportional
  minor units. Keep the published whole-percentage examples available separately.
  Check uneven, equal and small shares, errors, link restoration and totals.
- Put both tools in the registry-driven desktop and mobile menus, link the
  split calculator from the hero, retain the receipt scan, and describe the
  app and account requirements accurately. Reuse the carousel for the four
  homepage scenarios so vertical scrolling cannot mix two examples.
- Review feature repetition, assistant availability and product screenshots
  against the existing integration and screenshot trackers. Check the English
  site, long translations, RTL and keyboard access. Use the strict build,
  focused serial tests and independent review. The existing launch comparison
  must account for this change to the homepage.

## Delivery on 12 December 2026

- Reused the page registry and launch links, compacted the calculator pages
  and moved the sharing explanation next to Copy link. Calculations stay in
  the original tab, with no storage, sign-up data transfer or changes to the app.
- Made proportional rent and bills the default. The £2,100 example produces
  £700 and £1,400. The separate percentage option reproduces £693 and £1,407.
- Made the split tool available from the hero, shortened the opening, kept
  the receipt animation and replaced scroll-driven scenario changes with
  the existing manual carousel. Removed repeated feature sections.
- The independent UI review caught conflicting instructions for entering
  rent. Corrected the guidance in 39 locales. Independent back-translation
  found Czech, Swahili and Serbian issues, now corrected and rechecked.
  The final independent change review found no outstanding issues.
- Strict compile built 1,249 pages and 1,131 Markdown alternatives. The
  translation audit, 637 unit and content cases and 97 selected browser cases
  passed serially. Browser cases preceded final wording and registry checks.
- [Follow-ups](follow-ups.md) retains real-device acceptance, conversion
  measurement, human language review, existing input validation gaps and
  product shots awaiting seeded capture support. Public assistant availability
  remains in the [integration tracker](ai-discovery-and-integration-docs.md).
- All 77 selected output checks passed, including links, structured data,
  Markdown and language fallback. In Chromium at 390 × 844 the bill tool's
  currency selector moved from y=1010 to 426 and rent input from y=1139
  to 577. All four launch points per tool use a new tab. Opening the bill
  result link kept the £47.80 input and the £23.90 settlement intact.
  Local preview has no production /go/ redirect. Checked German and Arabic
  layouts and keyboard control of the scenarios. At 1440 × 900 the English
  homepage measured 11,412 px high, previously 13,492 px.
