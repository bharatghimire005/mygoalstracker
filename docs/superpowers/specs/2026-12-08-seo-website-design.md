# My Goals Tracker website — design

## Intent

A public website that brings Android users to My Goals Tracker from Google search.
People find it by searching for the *problem* ("how to stick to a 30-day challenge"),
not the app's name, so the site is a home page plus guide articles. Each guide is
useful on its own and leads to the Play Store listing. Success = installs that come
from the site's Play links.

## Goals

- Home page that explains the app and sends people to Play.
- Guides: one article per problem search, drafted by Claude in Markdown and reviewed
  by the owner before it goes live. Easy to add more over time.
- Search basics done right: titles, descriptions, canonical URLs, sitemap, RSS,
  structured data (SoftwareApplication on home, BlogPosting + FAQPage on guides).
- `app-ads.txt` at the domain root for AdMob.

## Non-goals

- No analytics, cookies, consent banner, accounts, comments or newsletter.
- No web version of the app.
- No custom domain (decided: free GitHub address).

## Anti-goals

- Thin pages written for robots. A guide that is not useful to someone who never
  installs the app does not ship.
- A site that looks unrelated to the app.

## Constraints

- Lives in its own repo, separate from the Android project (decided 2026-12-08).
- Address: `https://bharatghimire005.github.io/` — GitHub user site, so the repo must be
  named `bharatghimire005.github.io`.
- Built by GitHub Pages itself (Jekyll + its allowed plugins only), so publishing is
  "merge to main".
- The existing privacy page `https://bharatghimire005.github.io/mygoalstracker-privacy/`
  stays where it is; the Play listing already points to it. The site links to it.
- Play listing: `https://play.google.com/store/apps/details?id=com.devgarage.mygoalstracker`.
- Look: the app's "Bevel" tokens (see the Android repo's DESIGN.md / CLAUDE.md):
  Paper White canvas, Cloud Card #EBF0F8 panels with no border, Ink #222326 text,
  supporting #5F6166, Charcoal #1F2025 pill buttons with Cloud Card labels, 24px
  cards, system sans at 400/500/600 with -0.03em tracking on headings. Result colours
  (#E53935 … #3DBB5C) appear only as dots, never as button or background fills.
- Accessibility: body 18px (17px on phones), measure under ~70 characters, visible
  focus ring, 44–48px targets, colour always paired with a text label, no motion
  under `prefers-reduced-motion`.

## Approaches

1. **Jekyll on GitHub Pages (picked).** GitHub builds it; Markdown posts; official
   sitemap/SEO/feed plugins. Lowest upkeep: merge and it is live. Less control over
   image processing.
2. Astro. Fastest pages and image tooling, but Node dependencies and a build Action
   to maintain.
3. Hugo. Fast single binary, but needs an Action and its templates are the hardest to
   change later.

Plain hand-written HTML was dropped: no Markdown articles, which breaks the
draft-and-review flow.

## Decided with the owner

- Problem-search content site, Claude drafts / owner reviews.
- Free GitHub address. Jekyll. Separate project.
- Layout as in the approved hi-fi mockup: sky-gradient hero with a drawn lock-screen
  dot grid, How it works (3 cards with real screenshots), What the colours mean,
  Private by design (Charcoal block), latest guides, final call to install, footer.
  Guide page: breadcrumb, h1, read time + updated date, "In short" box, contents list
  on desktop, one app card mid-article, FAQ, end card, "Keep reading". Slim install
  bar at the bottom on phones.

## Builder's calls (marked as such)

- **First batch is 3 guides**, not 8–10, so the owner can set the voice before the
  rest are written.
- Play button is a Charcoal text pill ("Get it on Google Play") without Google's logo.
  Swapping in the official badge is a later change.
- Play links carry a `referrer` (`utm_source=website`, `utm_medium=<placement>`) so
  installs from the site show up in Play Console.
- Screenshots copied from the Android repo, resized to 720px wide.
- A small Python (stdlib only) check script runs against the built site and is the
  test suite.
