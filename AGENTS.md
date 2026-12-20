# AGENTS.md: building for Ben Breaux

You are an AI agent (or a person) about to build or change a website, app or page for Ben Breaux. This folder is everything you need. You need no other context.

## Read in this order

1. This file.
2. `brand/BRAND.md`: the mark, name, colour, type, motion and voice.
3. `guides/UI-RULES.md`: how to build any interface well (accessibility, states, layout, motion, dark mode).
4. `guides/SITE-BUILD.md`: how his sites are hosted and wired (domains, 404, icons, redirects, private apps).
5. `guides/CHECKLIST.md`: run it before you call anything done.

Then copy what you need:
- `tokens/base.css`, then `tokens/brand.css`, then `tokens/sketchpad.css` for any site other than benbreaux.com (load in that order), or `tokens/tokens.json` for non-CSS tools.
- `marks/`: the compass mark and its icon exports.
- `components/`: the head block and lockup, the 404 page, a starter page.

## Rules that don't bend

1. **Use the files, don't redraw them.** Copy the mark, tokens and components. Never redraw the compass or pick colours by eye.
2. **Tokens only.** No stray hex codes, pixel gaps, radii or durations in components. A missing value becomes a token, with the owner's OK.
3. **Two fonts, one accent.** Space Grotesk and Inter. Signal (warm orange) is the only accent. benbreaux.com uses the core tone; every other site also loads `tokens/sketchpad.css`.
4. **WCAG 2.2 AA.** 4.5:1 for text, 3:1 for control edges and focus, visible focus, full keyboard use, reduced motion honoured, 44px touch targets.
5. **Light and dark.** Every page follows the system theme. Check both.
6. **Motion plays once.** `transform` and `opacity` only. Never `transition: all`. No loops.
7. **Every domain gets the 404.** Serve `components/404.html` for any missing path.
8. **Every new site or important page goes on the links page.** Ben keeps one private page that lists all his sites and landing pages. When something goes live, add it there; if you can't, put the entry in your hand-off (see "Hand-off" below).
9. **Nothing private, ever.** Don't put a home address, phone number, personal email, account ID, API key, token, password or internal hostname in code, commits, pages or docs. Secrets go in the host's secret store, never in the repo.
10. **Ask before you ship, spend or change DNS.** Building drafts is fine. Making something live, buying anything, changing DNS or email routing, or making a repo public needs Ben's yes.
11. **Don't add what wasn't asked for.** No extra pages, sections, trackers or features.
12. **Never overwrite history.** Archive old versions (git history counts). No force-push.

## How to start a new page or site

1. Write one sentence: what this is, who uses it, the one action that matters.
2. Copy `components/starter.html` as `index.html`.
3. Copy the four icon files from `marks/` to the site root: `favicon.ico`, `favicon.svg` (a copy of `compass-mark.svg`), `favicon-32.png`, `apple-touch-icon.png`.
4. Copy `components/404.html` to the site root as `404.html` (or wire it as the host's not-found page; see `guides/SITE-BUILD.md`).
5. Build with the tokens. Follow `guides/UI-RULES.md`.
6. Run `guides/CHECKLIST.md`.
7. Hand off (below).

## Hand-off

When you finish, report to Ben:
- what changed and where (repo, branch, files);
- what is live and what is waiting for his yes;
- what you checked and what you could not check;
- for anything new that goes live, one links-page entry: **name**, **one-line purpose**, **URL**, and **access** (public, or private behind sign-in).

## Precedence

If a project has its own `DESIGN.md`, follow it where it is stricter. If anything here conflicts with Ben's direct instruction, his instruction wins.
