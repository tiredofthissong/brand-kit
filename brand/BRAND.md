# Ben Breaux brand

The brand for every Ben Breaux site and app. It is a thin layer on top of the base system in `tokens/base.css` and `guides/UI-RULES.md`. Those still apply. This file says what the brand changes.

## Idea

> The visitor is lost. Ben Breaux is the compass.

- It should feel: **calm, guiding, crafted**.
- It must not feel: **cartoonish, alarming, generic**.

Check every choice against those six words.

## The mark

A compass: ring and face, four cardinal ticks, a needle tilted 45 degrees and split along its axis, a hub.

| File | Use it for |
|---|---|
| `marks/compass-mark.svg` | Full colour. Tab icon, the mark beside the name, headers, app icons. |
| `marks/compass-mark-mono.svg` | One colour (`currentColor`). Print, stamps, email signatures, one-ink use, reversed on dark or on photos. |
| `marks/favicon.ico` (16 + 32), `favicon-16.png`, `favicon-32.png` | Tab icon fallbacks. |
| `marks/apple-touch-icon.png` (180) | Home Screen icon, sign-in page logos. |

Geometry (so you can rebuild it, never redraw it by eye):
- 64-unit grid, whole-number coordinates, explicit `viewBox="0 0 64 64"`, no width or height in the file.
- Ring r29, face r23, hub r4. Ticks 5 units long, 3 wide, square ends.
- Light comes from the top left.

Colours are **fixed in both themes**, so the mark on the page always matches the tab icon:

| Part | Hex |
|---|---|
| Ring, south shade | `#141413` |
| Face, hub | `#FAF9F5` |
| North, lit | `#D97757` |
| North, shade | `#A8502F` |
| South, lit | `#5E5D59` |

One-colour version: the north half is solid and the south half is an outline, so it still points the way.

Sizes: works from 16px (the ticks soften to dots at 16px; that is accepted). Beside the name it is **36px** (2.25rem).

Don't:
- recolour the full-colour mark;
- add a shadow, glow, gradient or outline to it;
- rotate the needle per page or animate the mark;
- put the full-colour mark on a busy photo (use the one-colour mark);
- add a second, more detailed compass to a page. One compass, the mark, is enough.

## The name lockup

- "Ben Breaux" in Space Grotesk 600, tracking -0.01em, 1.25rem.
- Mark (36px) on the left, 0.5rem gap, name on the right, centred on one line.
- The pair is one link to the home page, with at least a 44px hit area.
- Copy it from `components/head.html`.

## Colour

Palette v2.1 "Chart & Compass" (Dec 2026): Anthropic-style warm neutrals with a map and ocean theme. Two tones of the same hues:

- **Core** (`tokens/brand.css`): benbreaux.com only.
- **Sketchpad** (`tokens/sketchpad.css`, loaded after brand.css): every other site. Lighter: graphite on bright sketch paper, chalk on slate at night.

| Role | Core light | Core dark | Sketchpad light | Sketchpad dark |
|---|---|---|---|---|
| Background | `#FAF9F5` Paper | `#141413` Ink | `#FCFBF8` | `#232220` |
| Surface (cards) | `#FFFFFF` | `#1F1E1B` | `#FFFFFF` | `#2D2C29` |
| Text | `#141413` | `#FAF9F5` | `#2B2A27` graphite | `#EDEBE5` chalk |
| Muted text | `#5E5D59` | `#B0AEA5` | `#66655F` | `#B7B5AC` |
| Accent: lines, fills, icons | `#D97757` Signal | `#D97757` | `#D97757` | `#E89A7E` |
| Accent text and focus ring | `#A8502F` Rust | `#D97757` | `#A8502F` | `#E89A7E` |
| Button (pill) | `#141413`, white text | `#FAF9F5`, `#141413` text | `#2B2A27`, white text | `#EDEBE5`, `#232220` text |

Extra hues, use sparingly: Ocean `#6A9BCC` (decoration; text only on dark) and Deep Ocean `#3E6D99` (secondary links on light, 5.2:1).

- One accent hue: Signal. No gradients on text.
- Roughly 60% neutral, 30% surface and structure, 10% accent.
- Borders, sunken surfaces and success, warning and danger colours come from `tokens/base.css`.
- Every text pair passes WCAG 2.2 AA (4.5:1). Signal `#D97757` on light paper is about 3:1, so it is never text on light; use Rust `#A8502F` for accent text and the light focus ring.
- Earlier palette (v1, terracotta, Dec 2026): paper `#FAF7F2`, ink `#1B1917`, terracotta `#C2703D`, terracotta text `#9A5A2E`, dark `#201913`, dark accent `#E8A87C`. Kept here for undo.
- Dark mode is designed, not inverted. Every page supports both, following the system setting.

## Type

- Headings: **Space Grotesk 700**, tracking -0.035em, `text-wrap: balance`.
- Text: **Inter** 400, 500, 600. `text-wrap: pretty`, max 68 characters a line.
- Two families only. No serif accent, no third face.
- Load both from Google Fonts with `display=swap` (the URL is in `components/head.html`).

## Shape

- Buttons and chips: pill.
- Everything else: two radius steps from `base.css` (pick two of 6, 10 and 16px).
- Shadow for elevation or a border for structure, never both on one element.

## Motion

- Calm and deliberate. One entrance that plays once, then rests.
- No loops, no bounce, no pulsing, nothing that blinks forever.
- Animate `transform` and `opacity` only, with `--ease-out`. Scale from 0.9, never from 0.
- With reduced motion, show the finished state, still.

## Voice

The words on Ben Breaux pages are written by him, in the first person.
- Plain, warm, direct. Short sentences. Say what a thing does.
- Lead with the point; no filler, no hype words.
- Buttons start with a verb ("Go back home", "Email me").
- No emoji in page copy. No exclamation marks in headings.
- Example (the 404 page): heading "Page not found"; line "I'm usually good at finding the way, but this page isn't on the map."; button "Go back home".
- Don't write new copy about Ben, his work or his history without his review. Use placeholder text and flag it.

## Components

| File | What it is |
|---|---|
| `components/head.html` | The `<head>` lines (icons, theme colour, fonts) and the name lockup. Top of every page. |
| `components/404.html` | The page-not-found page. One self-contained file. A dotted course on a folded map runs into a dark hole burned through it. Plays once, about 1.25s. |
| `components/starter.html` | A blank page with the head, tokens, lockup, a heading, text and a pill button, light and dark. Start new pages from it. |

## What a new piece of brand work needs

- A new mark, lockup or icon: clean SVG on the 64-unit grid. It needs the owner's approval before it ships.
- A new colour or face: don't. Ask the owner. If he approves it, it goes in `tokens/brand.css`, then `tokens.json`, then gets a contrast check and a line in `CHANGELOG.md`.
- A block used on more than one site (header, footer, error or holding page): one self-contained HTML file in `components/`.
