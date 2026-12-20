# Changelog

## 2.0 (2026-12-20)
- Palette v2.1 "Chart & Compass": Anthropic-style warm neutrals, Signal `#D97757` accent, Rust `#A8502F` accent text, Ocean `#6A9BCC` and Deep Ocean `#3E6D99` as extra hues. Replaces the v1 terracotta palette (old values kept in `brand/BRAND.md`).
- Two tones: core (`tokens/brand.css`, benbreaux.com only) and the lighter sketchpad tone (`tokens/sketchpad.css`, every other site).
- Mark and icon exports redrawn in the new colours; the shapes are unchanged.
- Light focus ring is Rust, because Signal on paper is just under 3:1.
- The kit site, its 404, `components/` and the starter use the sketchpad tone.

## 1.0 (2026-12-07)
- First public kit, from the approved brand as it runs on benbreaux.com.
- Mark: the compass (four cardinal ticks, two-tone needle), full colour and one colour, with ICO, PNG and Home Screen exports.
- Tokens: base 0.1 and brand 1.0, light and dark. All text pairs pass WCAG AA.
- Components: head block and name lockup, 404 page (v7), starter page.
- Guides: UI rules, site build, checklist.
- Site: served at kit.bromo.cc from this repo (Cloudflare Worker static assets), with llms.txt and kit.json.

## Brand history
- 2026-12-06: two font families only. The serif italic accent was removed from benbreaux.com. Every entrance animation plays once.
- 2026-12-05: redirect domains keep the path, so missing pages land on the brand 404.
- 2026-12-04: the compass chosen as the mark ("the user is lost, Ben Breaux is the compass"). A second, detailed compass in the 404 scene was tried and removed as too much.
