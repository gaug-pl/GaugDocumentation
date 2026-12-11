# Gaug documentation

Static site, no build step. Each page is a folder with an `index.html`, so URLs are `/types/`, `/syntax/`, `/control-flow/` and so on.

Preview: `python -m http.server 8000` in this folder, then open http://localhost:8000/

Links are root-absolute, so deploy at the root of a domain (GitHub Pages user site, Netlify, Cloudflare Pages, Vercel). `404.html` is picked up automatically by those hosts. The gray icon is temporary: replace the inline SVG in each page header and the favicon data URI.
