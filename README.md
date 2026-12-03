# QHC Aircond & Electrical Service Enterprise website

Static, multi-page website (HTML/CSS/JS, no build step needed to host). Serves Kuala Lumpur & Selangor. WhatsApp: +60 11-2119 4462.

## Hosting
Upload the repo contents to any static host (GitHub Pages, Netlify, Cloudflare Pages, cPanel). `index.html` is the homepage.

## Editing content
Business details, services, FAQ and reviews live at the top of `_build/build.py`. After editing, run:

```
python3 _build/build.py
```

## Still to replace
- Email and business hours (placeholders in `_build/build.py`)
- Placeholder illustrations in `assets/img/` with real photos (keep the same file names, or update the references)
- Placeholder review cards with real Google reviews
- `SITE_URL` in `_build/build.py` once the domain is set (fills canonical links, sitemap.xml and robots.txt)
