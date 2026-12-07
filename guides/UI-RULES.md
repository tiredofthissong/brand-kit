# UI rules

How to build any interface for Ben Breaux: a page, a site, a dashboard, a small app. The brand (`brand/BRAND.md`) decides the look; these rules decide the quality. Values come from `tokens/base.css` and `tokens/brand.css`.

## 1. Decide before you style

- **Name the job.** One sentence: what this is, who uses it, the one action that matters. A dashboard, a landing page and a form need different density and layout.
- **Check the six words.** Calm, guiding, crafted; not cartoonish, alarming, generic.
- **One signature detail per project.** One memorable move, not five. On most brand pages the compass mark is that detail.
- **Write decisions down.** For anything bigger than one page, keep a short `DESIGN.md` in the project: the job, any token overrides, and why.

## 2. Avoid the generic AI look

These are the defaults models reach for. Don't use them by reflex:
- purple or indigo gradients, gradient text on headings or numbers;
- hero, three icon cards, testimonials and a closing call-to-action band as the whole page;
- an icon tile above every card heading, a coloured side border on every card;
- a hairline border and a drop shadow on the same element;
- big radius on small cards (over 16px), glass effects, glowing blobs, grid-line backgrounds;
- every section fading up the same way, bounce or elastic easing, pulsing dots on data that isn't live;
- small tracked capital "eyebrow" labels above every heading, copy that narrates the page ("Here you'll find...").

Strip the styling and look at the bare structure. If it is still the template, change the layout, not the colours.

## 3. Type

- Space Grotesk for headings, Inter for everything else. Use the scale steps only.
- One clearly dominant element per screen.
- Headings: `text-wrap: balance`. Text: `text-wrap: pretty`, max width `--measure` (68ch).
- Numbers that change or line up (tables, counters, prices, timers): `font-variant-numeric: tabular-nums`. Right-align numeric columns.
- Form labels are real `<label>` elements, never placeholder text.

## 4. Colour

- Design the hierarchy in greyscale first, then add terracotta last and sparingly.
- Buttons are ranked by importance (primary ink pill, secondary outline pill, quiet text link), not coloured by meaning. Red is only for destructive actions.
- Never use colour alone: pair success, error, selected and required states with an icon, text or shape.
- Charts: use ink, muted ink and terracotta first; add more series colours only when the data needs them, and check each one for contrast in both themes.

## 5. Layout and spacing

- Spacing from the 4px scale (`--space-*`): tight inside a group, looser between items, loosest between sections.
- Siblings sit in a flex or grid container with one `gap`. Don't nudge single elements.
- Items in a row share an alignment line; labels in a form share one left edge.
- Padding is at least the largest gap inside a container.
- Mobile first, 16px side gutter, no horizontal scroll. Check 375px, 768px and 1280px wide.

## 6. Surfaces

- Concentric radius: outer radius = inner radius + the padding between them.
- Shadow for elevation, border for structure. In dark mode, depth comes from lighter surfaces.
- Images get a 1px outline at 10% black (light) or 10% white (dark): `--image-outline`.

## 7. Interaction

- Design every state: default, hover, focus, active, disabled, loading, error, and selected where it applies. Lists and data views also need empty, loading and error states.
- Hit area at least 44px on touch (40px in dense desktop UI, never under 24px).
- Focus is always visible (`:focus-visible` ring). Never remove an outline without a replacement.
- Press feedback: `transform: scale(var(--press-scale))`, never smaller than 0.95.
- Hover effects go inside `@media (hover: hover)`. Nothing is reachable only by hover.
- Icons: one set, one stroke weight (about 1.5px beside regular text, 2px beside semibold), coloured with `currentColor`.

## 8. Motion

- Motion explains a change (something opened, moved or appeared). Decoration is the exception.
- Most UI motion is 300ms or less. Enter with `--ease-out`; use `--ease-exit` only for things leaving the screen.
- Animate `transform` and `opacity` only. List the properties; never `transition: all`.
- Transitions for state changes; keyframes only for one-off sequences.
- Stagger only rare entrances, 30 to 100ms apart.
- No animation on page load unless the entrance is the point. Brand entrances play once.
- Wrap motion in `@media (prefers-reduced-motion: no-preference)`.

## 9. Dark mode

- Designed, not inverted: the dark tokens in `brand.css` already do this.
- No animation when the theme switches.
- Check both modes. A pair that passes in light can fail in dark.

## 10. Words on screen

- Say what a control does, verb first ("Save draft", not "Submit").
- Don't repeat a label in its description, or a fact twice on one screen.
- Errors say what happened and how to fix it, next to the field, and keep what was typed.
- See "Voice" in `brand/BRAND.md`.
