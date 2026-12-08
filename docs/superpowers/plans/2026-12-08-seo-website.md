# My Goals Tracker website — plan

Spec: `docs/superpowers/specs/2026-12-08-seo-website-design.md`

## Global constraints

- Jekyll with GitHub Pages' gem set only (`github-pages`). Plugins: jekyll-seo-tag,
  jekyll-sitemap, jekyll-feed.
- No JavaScript frameworks, no external fonts, no analytics.
- Ruby: `export PATH=/opt/homebrew/opt/ruby/bin:$PATH` before any `bundle` command.
- Test command (whole suite):
  `bundle exec jekyll build -q && python3 -I scripts/check_site.py _site`
- Each task adds its checks to `scripts/check_site.py` first, watches them fail, then
  builds the feature.

## Task 1: Scaffold and check script

Files: `_config.yml`, `scripts/check_site.py`, `index.md` (placeholder).

1. Write `scripts/check_site.py` with checks: `_site/index.html` exists; it has a
   non-empty `<title>`, `<meta name="description">`, `<link rel="canonical">` on
   `https://bharatghimire005.github.io/`, and a viewport meta.
   Run it with no `_site`. Expected: FAIL.
2. Add `_config.yml` (title, description, url, plugins, permalink for posts
   `/guides/:title/`, play URL) and a minimal `index.md` using `{% seo %}` via a
   bare layout. Expected: suite PASS.
3. Commit.

## Task 2: Layout, styles, home page

Files: `_layouts/default.html`, `_includes/nav.html`, `_includes/footer.html`,
`_includes/play-button.html`, `assets/css/site.css`, `assets/img/*`, `index.html`.

1. Add checks: home has a Play link with `id=com.devgarage.mygoalstracker` and a
   `referrer`; every `<img>` has an `alt` attribute; every internal `href`/`src`
   starting with `/` resolves to a file in `_site`; one `<h1>` per page.
   Expected: FAIL.
2. Build the layout and home page per the spec's mockup sections. Expected: PASS.
3. Commit.

## Task 3: Guides

Files: `_layouts/guide.html`, `_includes/app-card.html`, `guides/index.html`,
`_posts/*.md` (3 guides).

1. Add checks: `/guides/index.html` links to every guide; each guide page has one
   `<h1>`, BlogPosting JSON-LD, FAQPage JSON-LD whose questions match the page, and at
   least two Play links. Expected: FAIL.
2. Build the guide layout and write the 3 guides. Expected: PASS.
3. Commit.

## Task 4: Search extras

Files: `robots.txt`, `app-ads.txt`, `404.html`, home JSON-LD, `README.md`.

1. Add checks: `robots.txt` names the sitemap; `sitemap.xml` lists home, guides
   index and every guide; `app-ads.txt` is exactly the AdMob line; `404.html` exists;
   home has SoftwareApplication JSON-LD. Expected: FAIL.
2. Add the files and README (local preview, writing a guide, publishing).
   Expected: PASS.
3. Commit.

## Review focus

- Links that work locally but break on GitHub Pages (`baseurl`, trailing slashes).
- Structured data that Google would reject (FAQ text not on the page, missing fields).
- Contrast and focus on every interactive element; phone layout at 375px.
