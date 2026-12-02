# Web build

An installable, offline-capable web app (PWA) built from the single `index.html`.

```bash
node web/build-web.mjs        # → dist/  (no dependencies, Node 18+)
```

`dist/` contains everything a static host needs:

| File | Purpose |
|---|---|
| `index.html` | The app |
| `manifest.webmanifest`, `icons/`, `favicon.svg` | Install as an app on Android, Windows, macOS, ChromeOS (and *Add to Home Screen* on iOS) |
| `sw.js` | Offline cache. The build id is stamped in, so every new build replaces the old cache |
| `404.html` | Branded not-found page |
| `robots.txt` | Keeps the demo out of search engines |
| `_headers` | Security + cache headers for **Netlify** and **Cloudflare Pages** |
| `vercel.json` | Same headers for **Vercel** |
| `.htaccess` | Same headers for **Apache / cPanel** hosting |
| `.nojekyll` | Lets **GitHub Pages** serve every file |

## Deploy

| Host | How |
|---|---|
| **GitHub Pages** | *Settings → Pages → Source: GitHub Actions*. The included workflow (`.github/workflows/pages.yml`) builds and deploys on every push to `main`. |
| **Netlify** | Connect the repo — `netlify.toml` runs the build. Or drag the `dist/` folder onto app.netlify.com/drop. |
| **Cloudflare Pages** | Build command `node web/build-web.mjs`, output directory `dist`. |
| **Vercel** | `npx vercel deploy dist --prod` (or set output directory to `dist`). |
| **cPanel / Apache** | Upload the *contents* of `dist/` to `public_html/` (enable showing hidden files so `.htaccess` is uploaded). |
| **Own server / India region** | `docker build -f web/Dockerfile -t vision-bridge-eyecare-web . && docker run -p 8080:80 vision-bridge-eyecare-web`, then put HTTPS (e.g. Caddy, Nginx + Let's Encrypt, or a cloud load balancer) in front. |

> Service workers and installation need **HTTPS** (or `localhost`). Opening `index.html` from disk still works, just without offline install.

## Security headers

Every config applies the same policy: a Content-Security-Policy that only allows the app's own files (plus `https:` connections for the optional ERPNext link), `nosniff`, no framing, a strict referrer policy, camera / microphone / location / payment disabled, and `noindex`. `index.html`, `sw.js` and the manifest are served `no-cache` so updates reach users immediately; icons are cached for a week.

If you later load fonts or scripts from a CDN, add that host to the matching CSP directive in all four configs (`_headers`, `vercel.json`, `.htaccess`, `nginx.conf` + `vb-headers.conf`).

## Local preview

```bash
node web/build-web.mjs && npx serve dist      # or: python3 -m http.server -d dist 8080
```

## Data

The web build keeps demo data in the browser (`localStorage`) — per device and per browser. It is **not** a shared system yet; see `docs/roadmap.md` for the ERPNext backend.
