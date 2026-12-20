# Ben Breaux brand and site-build kit

Everything an agent or a person needs to build a website, app or page in the Ben Breaux brand: the rules, the tokens, the mark, ready-made components and the way the sites are hosted.

**Agents: start at [AGENTS.md](AGENTS.md).**

Read it online at https://kit.bromo.cc (every file also opens as plain text at its own path, for example https://kit.bromo.cc/AGENTS.md and https://kit.bromo.cc/llms.txt), or clone this repo.

## What's here

```
AGENTS.md              Start here: read order, hard rules, how to start, hand-off
brand/BRAND.md         The brand: idea, mark, name lockup, colour, type, shape, motion, voice
tokens/
  base.css             Foundation: type scale, spacing, radius, motion, sizes (load first)
  brand.css            Brand layer: colours, fonts, mark colours, light and dark (load second)
  tokens.json          Hex mirror for slides, design apps, Python, email signatures
marks/
  compass-mark.svg     The mark, full colour
  compass-mark-mono.svg  The mark, one colour (currentColor)
  favicon.ico, favicon-16.png, favicon-32.png, apple-touch-icon.png
components/
  head.html            <head> lines (icons, theme colour, fonts) and the name lockup
  404.html             The page-not-found page, one file for every domain
  starter.html         A blank branded page to start from
  starter-demo.html    The starter page wired to ../tokens, for the kit site
guides/
  UI-RULES.md          How to build any interface well
  SITE-BUILD.md        Hosting patterns, domains, 404, redirects, private apps, the links-page rule
  CHECKLIST.md         Run before calling anything done
tools/
  check_contrast.py    WCAG contrast check for the brand colours
  build_manifest.py    Rebuilds kit.json after you add or remove a file
CHANGELOG.md           What changed, when
llms.txt               Plain index of the kit for agents

Site files (kit.bromo.cc): index.html (reads kit.json and the .md files),
404.html, favicon.*, apple-touch-icon.png, _headers, wrangler.jsonc, .assetsignore
```

## The brand in one minute

- **Idea:** the visitor is lost; Ben Breaux is the compass. Calm, guiding, crafted.
- **Mark:** a compass with a two-tone Signal (warm orange) needle. Same file everywhere.
- **Colour:** palette v2.1 "Chart & Compass": paper `#FAF9F5`, ink `#141413`, Signal `#D97757`, Rust `#A8502F` for accent text. benbreaux.com uses the core tone; every other site adds the lighter sketchpad tone (`tokens/sketchpad.css`). Designed dark mode.
- **Type:** Space Grotesk for headings, Inter for text. Two families only.
- **Shape:** pill buttons. **Motion:** plays once, then rests.

## Use

The tokens, components and guides are here so agents and people can build Ben Breaux pages. The name "Ben Breaux" and the compass mark identify Ben Breaux; don't use them for any other person, product or brand.

## Keeping the site in step

The site serves this repo as it is. After you add, move or remove a file, run `python3 tools/build_manifest.py` so the home page lists it, then add it to `llms.txt`.

## Questions

Changes to the brand itself (a new colour, face, mark or rule) need Ben's approval. Build drafts freely; ship on his yes.
