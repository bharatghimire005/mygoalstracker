# My Goals Tracker website — design (home page only)

Supersedes the earlier Jekyll/guides design (same date), which the owner cut back to
one page with the simplest possible tech.

## Intent

A public page that helps people find My Goals Tracker in Google and install it from
Google Play. Success = installs that come from the page's Play links.

## Goals

- One home page that explains the app and sends people to Play.
- Search basics: title, description, canonical URL, share-preview tags, app details
  in structured data, sitemap, robots.txt.
- `app-ads.txt` at the domain root for AdMob.

## Non-goals

- No articles or guides (decided by the owner 2026-12-08).
- No analytics, cookies, consent banner, accounts, forms or JavaScript.
- No custom domain.

## Anti-goals

- A page that says anything the app does not do.
- A page that looks unrelated to the app.

## Constraints

- Separate repo from the Android project: `mygoalstracker` under the `bharatghimire005` account (project
  site), served at `https://bharatghimire005.github.io/mygoalstracker/`.
- Plain HTML and CSS served as-is by GitHub Pages. No build step, no Ruby, no Node.
  Publishing = push to `main`.
- Privacy policy stays at `https://bharatghimire005.github.io/mygoalstracker-privacy/`
  (the Play listing points there). The page links to it.
- Play listing: `https://play.google.com/store/apps/details?id=com.devgarage.mygoalstracker`.
- Look: the app's "Bevel" tokens — Paper White canvas, Cloud Card #EBF0F8 panels with
  no border, Ink #222326 text, supporting #5F6166, Charcoal #1F2025 pill buttons with
  Cloud Card labels, 24px cards, system sans 400/500/600 with -0.03em heading
  tracking. Result colours (#E53935 … #3DBB5C) appear only as dots.
- Accessibility: 18px body on desktop, 17px on phones, colour always paired with a
  text label, visible focus ring, 44–48px targets, no motion under
  `prefers-reduced-motion`, skip link, one h1.

## Approaches

1. **Plain HTML + CSS (picked).** One page, nothing to build or keep updated.
2. Jekyll. GitHub builds it, but it only pays off with many Markdown pages; needs
   Ruby locally to preview.
3. Astro/Hugo. Build tooling and an Action for a single page — overkill.

## Decided with the owner

Layout as in the approved home-only mockup:

1. Floating capsule nav: icon + name, How it works, Questions, Privacy, "Get the app".
2. Hero on the Hero Sky gradient: eyebrow "Free goal tracker for Android", h1 "Your
   goal, one dot a day, on your lock screen.", lead text, "Get it on Google Play" +
   "See how it works", three ticks (No account · Works offline · Your data stays on
   your phone), drawn phone lock screen with a 30-day dot grid and the caption.
3. How it works: three cards (Pick one goal / Check in each day / Watch it add up)
   with the home, check-in and day-detail screenshots.
4. What the colours mean: Green / Yellow to orange / Red / Grey, each with words.
5. Private by design: Charcoal block with four facts.
6. Questions: seven `<details>` answers (free + ads, offline, no account, one goal,
   missed check-in turns red, wallpaper kept / own photo, no iPhone version).
7. Final card "Start your first dot today" + Play button.
8. Footer: name, Privacy policy, ©.
On phones: nav links hide (the "Get the app" pill stays) and a slim install bar sits
at the bottom.

## Builder's calls

- Play button is a Charcoal text pill without Google's logo; the official badge is a
  later swap.
- Play links carry `referrer=utm_source=website&utm_medium=<placement>` so installs
  from the page show up in Play Console.
- Share image = the Play feature graphic (1024×500). Icons and favicons are resized
  from the 512px Play icon; screenshots resized to 720px wide.
- FAQPage structured data mirrors the visible Questions word for word.
- `.nojekyll` so GitHub serves files as-is.
- A Python (stdlib only) check script tests the files; it needs nothing installed.
