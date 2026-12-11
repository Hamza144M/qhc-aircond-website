# QHC Aircond Services Enterprise website

Static, multi-page website (HTML/CSS/JS, no build step needed to host) for an air-conditioning-only service business in Kuala Lumpur & Selangor. WhatsApp: +60 11-2119 4462. SSM: JR0196399-P.

Pages: Home, About Us, Aircond Services, Pricing, Gallery, Customer Reviews, FAQ, Contact.

## Hosting
Upload the repo contents to any static host (GitHub Pages, Netlify, Cloudflare Pages, cPanel). `index.html` is the homepage.

## Editing content
Business details, services, prices, FAQ and reviews live at the top of `_build/build.py`. After editing, run:

```
python3 _build/build.py        # rebuild all HTML, sitemap.xml and robots.txt
python3 _build/gen_images.py   # only if you change the illustration code
```

`assets/img/og-image.png` (social share image) is a PNG render of `og-image.svg` with `assets/img/logo.png` placed top-left. The logo files (`logo.webp`, `logo.png`, `favicon-32.png`, `apple-touch-icon.png`) come from the client logo in `_build/logo-original.jpg`; replace them with a larger or vector logo when available.

## Still to replace
- Email and business hours (placeholders in `_build/build.py`)
- Placeholder illustrations in `assets/img/` with real photos (keep the same file names, or update the references)
- Placeholder review cards with real Google reviews
- `SITE_URL` in `_build/build.py` once a custom domain is set (it fills canonical links, Open Graph URLs, schema, sitemap.xml and robots.txt). It currently points to the GitHub Pages address.
