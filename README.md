# mygoalstracker.github.io

The website for **My Goals Tracker** (Android): one plain HTML page served by GitHub
Pages at https://mygoalstracker.github.io/. No build step and nothing to install.

## Files

- `index.html` — the page, including search tags and structured data
- `assets/site.css` — all styles (the app's Bevel colours and type)
- `assets/img/` — icon, favicons, screenshots, share image
- `app-ads.txt` — AdMob seller line; must stay at the site root
- `robots.txt`, `sitemap.xml`, `404.html`
- `scripts/check_site.py` — checks the files (links, images, search tags, app-ads.txt)

## Preview locally

```bash
python3 -m http.server 8765
```

Then open http://localhost:8765/.

## Check before publishing

```bash
python3 -I scripts/check_site.py .
```

Every line should say PASS.

## Publish

Push to the `main` branch of the repo `mygoalstracker.github.io` in the GitHub
organization `mygoalstracker` (the org name must match for the address to work).
GitHub Pages serves it within a minute or two (Settings > Pages: deploy from branch
`main`, folder `/`).

## Changing the page

- If you edit a question in the Questions section, update the matching entry in the
  `FAQPage` JSON-LD block in `<head>` too (the check fails if they differ).
- Change `<lastmod>` in `sitemap.xml` when the page content changes.
- Screenshots come from the Android repo's `docs/store/screenshots/`.

## After the first publish

1. Add the site to Google Search Console and submit `sitemap.xml`.
2. In Play Console, set the developer website to `https://mygoalstracker.github.io/`
   so AdMob can find `app-ads.txt`.
3. Optional: swap the "Get it on Google Play" pills for Google's official badge.
