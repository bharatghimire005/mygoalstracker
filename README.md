# mygoalstracker

The website for **My Goals Tracker** (Android): one plain HTML page served by GitHub
Pages at https://bharatghimire005.github.io/mygoalstracker/. No build step and
nothing to install.

This is a GitHub Pages *project site*: the repo is `bharatghimire005/mygoalstracker`.
Files that only work at the root of the domain (`app-ads.txt`, `robots.txt`) live in
the separate repo `bharatghimire005/bharatghimire005.github.io`.

## Files

- `index.html` — the page, including search tags and structured data
- `assets/site.css` — all styles (the app's Bevel colours and type)
- `assets/img/` — icon, favicons, screenshots, share image
- `sitemap.xml`, `404.html`
- `scripts/check_site.py` — checks the files (links, images, search tags)

Links in `index.html` are relative (`assets/...`). `404.html` uses absolute
`/mygoalstracker/...` paths because GitHub serves it at any depth.

## Preview locally

The page's links are relative, so serve this folder directly:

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

Push to the `main` branch of `bharatghimire005/mygoalstracker`. In the repo on
GitHub: Settings > Pages > Deploy from a branch, `main`, `/ (root)`. It goes live
within a minute or two.

## Changing the page

- If you edit a question in the Questions section, update the matching entry in the
  `FAQPage` JSON-LD block in `<head>` too (the check fails if they differ).
- Change `<lastmod>` in `sitemap.xml` when the page content changes.
- Screenshots come from the Android repo's `docs/store/screenshots/`.

## After the first publish

1. Add the site to Google Search Console and submit
   `https://bharatghimire005.github.io/mygoalstracker/sitemap.xml`.
2. In Play Console, set the developer website to
   `https://bharatghimire005.github.io/mygoalstracker/`. AdMob then reads
   `https://bharatghimire005.github.io/app-ads.txt` from the root repo.
3. Optional: swap the "Get it on Google Play" pills for Google's official badge.
