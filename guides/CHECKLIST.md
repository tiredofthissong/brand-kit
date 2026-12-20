# Before you call it done

Run every line. In your hand-off, say which ones you checked and which you could not.

## Brand
- [ ] The compass mark is the file from `marks/`, not redrawn. Colours unchanged.
- [ ] The name lockup links home: 36px mark, 0.5rem gap, Space Grotesk 600.
- [ ] Two fonts only (Space Grotesk, Inter). One accent (Signal). Sketchpad tone on every site but benbreaux.com.
- [ ] Every colour, space, radius and duration comes from the tokens.
- [ ] Buttons and chips are pills.
- [ ] Copy follows "Voice" in `brand/BRAND.md`. New copy about Ben is marked for his review.

## Pages and site
- [ ] Icons at the site root: `favicon.ico`, `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`.
- [ ] `theme-color` set for light and dark.
- [ ] A made-up path shows the brand 404 with HTTP status 404.
- [ ] Title and description set on every page. Private pages carry `noindex`.
- [ ] No secrets, personal data, account IDs or internal hostnames in code, commits or pages.

## Accessibility
- [ ] Text contrast 4.5:1 or more, control edges and focus 3:1 or more, in light and dark (`tools/check_contrast.py`).
- [ ] Keyboard only: every control reachable, focus visible, sensible order, Escape closes overlays.
- [ ] Touch targets 44px or more.
- [ ] Images have alt text (or `alt=""` when decorative). The mark beside the name is `aria-hidden`; the link has an `aria-label`.
- [ ] Reduced motion: the page shows the finished state, still.

## Look
- [ ] Rendered in a real browser at 375, 768 and 1280px wide, light and dark.
- [ ] No horizontal scroll on a phone.
- [ ] Walked the "generic AI look" list in `guides/UI-RULES.md` section 2.
- [ ] Motion plays once, `transform` and `opacity` only, no `transition: all`.

## Ship
- [ ] Ben said yes to making it live.
- [ ] Checked live in a browser after deploy.
- [ ] Links-page entry added, or included in the hand-off.
