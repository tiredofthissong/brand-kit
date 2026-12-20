# Site build guide

How Ben Breaux sites are built, hosted and wired. Follow the pattern that fits the job. Ask Ben before anything goes live, costs money or changes DNS.

## The domains

| Domain | Role |
|---|---|
| `benbreaux.com` | The main site. Every other personal domain points here. |
| `academy.benbreaux.com` | A public subsite on the main domain. |
| `kit.bromo.cc` | This kit, as a site (pattern B). |
| `benbreaux.co`, `yourbreaux.com`, `breaux.is` | Redirect domains. Each bare domain sends every path to the same path on `benbreaux.com`. |

New domains and subdomains follow the same rules. DNS for all of them is on Cloudflare.

## Pick a hosting pattern

| Job | Pattern | Why |
|---|---|---|
| A public static site (pages, images, no server code) | **A. GitHub Pages** | Free, versioned, merge to publish. `benbreaux.com` works this way. |
| A static site that needs headers, a private sign-in or a custom domain without a repo-wide Pages setup | **B. Cloudflare Worker with static assets** | Files served from Cloudflare, headers in one file, works with Cloudflare Access. |
| A small app with server code (an API, a dashboard that reads data) | **C. Cloudflare Worker with code** | One script, secrets in Cloudflare, the 404 page returned from code. |
| Something only Ben uses | **B or C behind Cloudflare Access** | Sign-in in front of the app; nothing public. |

Static first. Add server code only when the job needs it.

### A. GitHub Pages

1. Repo root holds `index.html`, `404.html` (a copy of `components/404.html`) and the four icon files (`favicon.ico`, `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`).
2. Pages serves `404.html` for any missing path automatically.
3. Custom domain: set it in the repo's Pages settings, then a Cloudflare DNS record pointing at GitHub Pages.
4. Work on a branch and open a pull request. Merging is the yes that publishes.

### B. Cloudflare Worker with static assets

`wrangler.jsonc`:

```jsonc
{
  "name": "my-site",
  "compatibility_date": "2026-12-01",
  "assets": { "directory": "./public", "not_found_handling": "404-page" },
  "routes": [{ "pattern": "my-site.example.com", "custom_domain": true }],
  "workers_dev": false,
  "preview_urls": false
}
```

- Put `index.html`, `404.html` and the icon files in `public/`. `not_found_handling: "404-page"` serves `public/404.html` for missing paths.
- Headers go in `public/_headers`. For a private page:

```
/*
  X-Robots-Tag: noindex, nofollow
  X-Content-Type-Options: nosniff
  Referrer-Policy: no-referrer
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=()
```

- `workers_dev: false` and `preview_urls: false` so the site is only reachable at its real address.
- Deploy with `npx wrangler deploy` from the project folder.

### C. Cloudflare Worker with code

- Keep the HTML in the Worker (a template string) or in static assets.
- Return the brand 404 for unknown paths, with status 404, `content-type: text/html; charset=utf-8`.
- A Worker page that can't serve icon files inlines the mark as an SVG data URI in `<link rel="icon">` (the 404 component shows how).
- Secrets: `npx wrangler secret put NAME`. Never in `wrangler.jsonc`, the code or the repo.

## Private apps (Cloudflare Access)

- Create the Access application **before** the first deploy, so the app is never public.
- One policy that allows only Ben's own identity. Session length to suit the app.
- The Access sign-in page is branded once for all apps: organisation name "Ben Breaux", logo `apple-touch-icon.png` from the main site, background `#FCFBF8` (sketchpad paper; v1 was `#FAF7F2`).
- Behind Access, a visitor without access sees the sign-in page, not a 404. That is expected.

## Redirect domains

One Cloudflare redirect rule per redirect domain (Rules > Redirect Rules, dynamic, 301). It keeps the path, so a missing path still lands on the brand 404:

```
concat("https://benbreaux.com", http.request.uri.path, "?via=", http.host, "&", http.request.uri.query)
```

The `via` value shows which domain sent the visitor.

## The 404 page (every domain)

- Use `components/404.html` as it is. Its home links use `/`; on a host where `/` is not the main site, change both links to `https://benbreaux.com/`.
- Serve it with HTTP status 404, not 200.
- Check it in a browser: visit a made-up path on the live domain.

## Icons and head (every page)

- Paste the `<head>` block from `components/head.html`.
- Icon files at the site root: `favicon.ico` (16 + 32), `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png` (180). All are in `marks/`.
- `theme-color` for light (`#FCFBF8`) and dark (`#232220`) on sketchpad sites; benbreaux.com uses `#FAF9F5` and `#141413`.

## Email

- Domain email is forwarding only (Cloudflare Email Routing to Ben's inbox). Don't add mailboxes, catch-alls or new addresses without his yes.
- Don't publish an email address on a page unless Ben asks for that exact address.

## The links page (workflow rule)

Ben keeps one private links page, saved to his phone's Home Screen, that lists every site and important landing page he has.
- Every new domain, subdomain or important page that goes live gets one entry: **name**, **one-line purpose**, **real URL**, **access** (public, or private behind sign-in).
- When something is retired, its entry comes off.
- Check that the link opens. Never guess an address.
- If you can't edit the links page, put the entry in your hand-off.

## Analytics and tracking

- No third-party trackers, pixels or chat widgets unless Ben asks for them.

## Git and deploys

- Branch, pull request, merge. No force-push, no history rewrites.
- Commit messages say what changed and why.
- Archive old versions (git history counts); don't delete them.
- Never commit secrets, `.env` files, personal data or local-only data files.
