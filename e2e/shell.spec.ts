import { test } from '@playwright/test';
import { SitePage } from './pages/SitePage';
import { SHELL_LOCALES } from './pages/strings';

/**
 * The site shell (restructure step 5): header, mobile menu, footer, breadcrumbs, language switcher
 * keyboard behaviour, accessibility and overflow, in English and the four pseudo-locales
 * (`xx-long`, `xx-ar`, `xx-ja`, `xx-hi`), at 1280x800 and 375x812. Screenshots go to
 * test-results/shell/ for review.
 */
const SHOTS = 'test-results/shell';

test.describe('Menu with its text visible at 560x812', () => {
  test.use({ viewport: { width: 560, height: 812 }, hasTouch: false });
  test('does not repeat the Menu label in a tooltip', async ({ page }) => {
    const site = await SitePage.navigateTo(page, 'en', 'pricing');
    await site.expectNoMenuTooltipWithVisibleLabel();
  });
});

test.describe('Arabic header at 375x812', () => {
  test.use({ viewport: { width: 375, height: 812 }, hasTouch: false });
  test('the icon-only header controls show Arabic tooltips', async ({ page }) => {
    const site = await SitePage.navigateTo(page, 'ar', 'pricing');
    await site.expectHeaderTooltipsOnHoverAndFocus();
    await site.expectNoHorizontalOverflow();
  });
});

for (const locale of SHELL_LOCALES) {
  test.describe(`${locale} at 1280x800`, () => {
    test.use({ viewport: { width: 1280, height: 800 } });

    test('header shows the published links, the launch link and an accurate --header-h', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.expectDesktopHeader();
      await site.expectHeaderLinks(['nav.features', 'nav.useCases', 'nav.howItWorks', 'nav.pricing', 'nav.splitBill', 'nav.splitRent']);
      await site.expectCurrentHeaderLink('nav.pricing');
      await site.expectLaunchLink();
      await site.expectHeaderHeightToken();
      await site.expectContentClearsHeader();
      await site.saveScreenshot(`${SHOTS}/${locale}-1280-header.png`, 'header');
    });

    test('the homepage and pricing headings start on the shared content column', async ({ page }) => {
      await (await SitePage.navigateTo(page, locale, '')).expectHeadingOnContentColumn();
      await (await SitePage.navigateTo(page, locale, 'pricing')).expectHeadingOnContentColumn();
    });

    test('every header control is reachable by keyboard in order', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.verifyDesktopKeyboardOrder(['nav.features', 'nav.useCases', 'nav.howItWorks', 'nav.pricing', 'nav.splitBill', 'nav.splitRent']);
    });

    test('the language switcher opens and moves with the arrow keys and closes on Escape', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.switchLanguageByKeyboard();
    });

    test('header controls show their text, so no tooltip repeats it', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.expectNoHeaderTooltips();
    });

    test('the language switcher search filters the languages', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.searchLanguages();
    });

    test('the footer groups come from the registry under h2 headings', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.expectFooterGroups(['footer.product', 'footer.useCases', 'footer.legal']);
      await site.expectFooterLinkTargets('footer.product', [
        'how-it-works',
        'features',
        'features/split-expenses',
        'features/settle-up',
        'features/multiple-currencies',
        'pricing',
        'support',
        'split-bill-calculator',
        'rent-split-calculator',
      ]);
      await site.expectFooterLinkTargets('footer.useCases', [
        'use-cases',
        'use-cases/group-trips',
        'use-cases/housemates',
        'use-cases/events-and-celebrations',
        'use-cases/couples',
        'guides',
      ]);
      await site.expectFooterLinks('footer.legal', ['footer.privacy', 'footer.terms', 'footer.cookies']);
      await site.expectFooterLegal();
      await site.saveScreenshot(`${SHOTS}/${locale}-1280-footer.png`, 'footer');
    });

    test('a page one level below Home has no breadcrumb', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.expectNoBreadcrumb();
    });

    test('nothing in the shell overflows, and axe finds nothing serious', async ({ page }) => {
      for (const route of ['', 'pricing', 'privacy'] as const) {
        const site = await SitePage.navigateTo(page, locale, route);
        await site.expectNoHorizontalOverflow();
        await site.expectNoSeriousAccessibilityViolations();
      }
    });

    test('axe finds nothing serious with the language dropdown open', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.openLanguageSwitcherForChecks();
      await site.expectNoSeriousAccessibilityViolations();
    });
  });

  test.describe(`${locale} at 375x812`, () => {
    test.use({ viewport: { width: 375, height: 812 }, hasTouch: false });

    test('header keeps the logo, switcher, launch link and Menu button, with an accurate --header-h', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.expectPhoneHeader();
      await site.expectLaunchLink();
      await site.expectHeaderHeightToken();
      await site.expectContentClearsHeader();
      await site.expectNoHorizontalOverflow();
      await site.saveScreenshot(`${SHOTS}/${locale}-375-header.png`, 'header');
    });

    test('the homepage and pricing headings start on the shared content column', async ({ page }) => {
      await (await SitePage.navigateTo(page, locale, '')).expectHeadingOnContentColumn();
      await (await SitePage.navigateTo(page, locale, 'pricing')).expectHeadingOnContentColumn();
    });

    test('every header control is reachable by keyboard in order', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.verifyPhoneKeyboardOrder();
    });

    test('the icon-only header controls show their names as tooltips on hover and focus; Escape closes them', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.expectHeaderTooltipsOnHoverAndFocus();
    });

    test('the language tooltip stays closed while its menu is open', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.expectLanguageTooltipClosedWhileMenuOpen();
    });

    test('the menu opens from its button, holds the same links, and closes three ways', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');

      let menu = await site.openMenu();
      await menu.expectLinks(['nav.features', 'nav.useCases', 'nav.howItWorks', 'nav.pricing', 'nav.splitBill', 'nav.splitRent']);
      await menu.expectCurrentLink('nav.pricing');
      await menu.saveScreenshot(`${SHOTS}/${locale}-375-menu.png`);
      const afterEscape = await menu.closeWithEscape();

      menu = await afterEscape.openMenu();
      const afterButton = await menu.closeWithButton();

      menu = await afterButton.openMenu();
      await menu.closeByClickingOutside();
    });

    test('axe finds nothing serious with the menu open', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      const menu = await site.openMenu();
      await menu.expectNoSeriousAccessibilityViolations();
    });

    test('the footer stacks and nothing overflows', async ({ page }) => {
      const site = await SitePage.navigateTo(page, locale, 'pricing');
      await site.expectFooterGroups(['footer.product', 'footer.useCases', 'footer.legal']);
      await site.expectNoHorizontalOverflow();
      await site.saveScreenshot(`${SHOTS}/${locale}-375-footer.png`, 'footer');
    });

    test('axe finds nothing serious on the phone layout', async ({ page }) => {
      for (const route of ['', 'pricing'] as const) {
        const site = await SitePage.navigateTo(page, locale, route);
        await site.expectNoSeriousAccessibilityViolations();
      }
    });
  });
}

/* Large browser text on narrow phones: the header's rem breakpoints follow the text size, so these
   are the cases where the bar had no room for its Menu button */
for (const { width, height, textSize } of [
  { width: 320, height: 568, textSize: 24 },
  { width: 390, height: 844, textSize: 20 },
]) {
  test.describe(`${width}x${height} with ${textSize}px text`, () => {
    test.use({ viewport: { width, height }, hasTouch: false });

    for (const locale of SHELL_LOCALES) {
      test(`${locale}: the header fits its bar and the menu carries Sign in`, async ({ page }) => {
        const site = await SitePage.navigateToWithTextSize(page, locale, 'pricing', textSize);
        await site.expectCompactHeaderFits();
        await site.expectNoHorizontalOverflow();
        const menu = await site.openMenu();
        await menu.expectSignInLinkReplacesTheBars();
      });
    }
  });
}

test.describe('a stored regional variant at 375x812', () => {
  test.use({ viewport: { width: 375, height: 812 }, hasTouch: false });
  test('the language tooltip names the variant the button shows', async ({ page }) => {
    // A visitor who chose English (American) before: the switcher shows it on English pages
    const site = await SitePage.navigateWithStoredLanguage(page, 'en', 'pricing', 'en-us');
    await site.expectLanguageTooltip('Change language: English American');
  });
});
