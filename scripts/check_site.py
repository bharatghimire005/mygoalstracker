"""Checks the website files. Standard library only, nothing to install.

Usage (from the repo root): python3 -I scripts/check_site.py .
Exit code 0 when every check passes, 1 otherwise.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path

SITE_URL = "https://bharatghimire005.github.io/mygoalstracker/"
BASE_PATH = "/mygoalstracker/"  # where GitHub Pages serves this project site


class Page(HTMLParser):
    """Collects the parts of a page the checks look at."""

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.lang = None
        self.title = ""
        self.metas = {}
        self.links = []  # attribute dicts of <link>
        self.anchors = []  # href values
        self.imgs = []  # attribute dicts of <img>
        self.h1 = 0
        self.scripts = []  # (attrs, text)
        self.summaries = []
        self.answers = []  # text of the <p> inside each <details>
        self.details = 0
        self._in_details = False
        self._capture = None  # "title" | "summary" | "script"
        self._buf = []
        self._script_attrs = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.metas[key] = a.get("content", "")
        elif tag == "link":
            self.links.append(a)
        elif tag == "a" and "href" in a:
            self.anchors.append(a["href"])
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "h1":
            self.h1 += 1
        elif tag == "details":
            self.details += 1
            self._in_details = True
        if tag in ("title", "summary", "script") or (tag == "p" and self._in_details):
            self._capture, self._buf = tag, []
            if tag == "script":
                self._script_attrs = a

    def handle_endtag(self, tag):
        if tag == "details":
            self._in_details = False
        if tag != self._capture:
            return
        text = " ".join("".join(self._buf).split())
        if tag == "title":
            self.title = text
        elif tag == "summary":
            self.summaries.append(text)
        elif tag == "p":
            self.answers.append(text)
        else:
            self.scripts.append((self._script_attrs, "".join(self._buf)))
        self._capture = None

    def handle_data(self, data):
        if self._capture:
            self._buf.append(data)


def load(root, rel):
    path = root / rel
    if not path.is_file():
        raise AssertionError(f"missing {rel}")
    return Page(path.read_text(encoding="utf-8"))


# ---------- Task 1: page head ----------

def check_head(root):
    page = load(root, "index.html")
    assert page.lang == "en", f'<html lang> is {page.lang!r}'
    assert page.title, "empty <title>"
    assert page.metas.get("description", "").strip(), "no meta description"
    assert "viewport" in page.metas, "no viewport meta"
    canon = [l.get("href") for l in page.links if l.get("rel") == "canonical"]
    assert canon == [SITE_URL], f"canonical is {canon}"


# ---------- Task 2: home page ----------

PLAY_ID = "id=com.devgarage.mygoalstracker"
PRIVACY_URL = "https://bharatghimire005.github.io/mygoalstracker-privacy/"


def is_local(url):
    return url and not url.startswith(("http://", "https://", "mailto:", "#", "data:"))


def local_path(root, ref):
    """File a local href/src points to. Root-absolute refs must sit under BASE_PATH."""
    path = ref.split("#")[0].split("?")[0]
    if path.startswith("/"):
        assert path.startswith(BASE_PATH), f"absolute path outside {BASE_PATH}: {ref}"
        path = path[len(BASE_PATH):]
    target = root / (path or "index.html")
    if path in ("", "./") or target.is_dir():
        target = target / "index.html" if target.is_dir() else root / "index.html"
    return target


def check_one_h1(root):
    page = load(root, "index.html")
    assert page.h1 == 1, f"{page.h1} <h1> elements"


def check_play_links(root):
    page = load(root, "index.html")
    play = [h for h in page.anchors if h.startswith("https://play.google.com/")]
    assert len(play) >= 3, f"only {len(play)} Play links"
    for h in play:
        assert PLAY_ID in h, f"Play link without app id: {h}"
        assert "referrer=" in h, f"Play link without referrer: {h}"


def check_privacy_link(root):
    page = load(root, "index.html")
    assert PRIVACY_URL in page.anchors, "no link to the privacy policy"


def check_images(root):
    page = load(root, "index.html")
    assert page.imgs, "no images"
    for img in page.imgs:
        for attr in ("alt", "width", "height"):
            assert attr in img, f"<img src={img.get('src')}> has no {attr}"


def check_local_files_exist(root):
    for rel in ("index.html", "404.html"):
        page = load(root, rel)
        refs = page.anchors + [i.get("src", "") for i in page.imgs]
        refs += [l.get("href", "") for l in page.links]
        for ref in refs:
            if is_local(ref):
                if rel == "404.html":
                    # 404.html is served at any depth, so it must use absolute paths
                    assert ref.startswith(BASE_PATH), f"404.html ref is not absolute: {ref}"
                assert local_path(root, ref).is_file(), f"{rel}: broken local reference: {ref}"


def check_questions(root):
    page = load(root, "index.html")
    assert page.details >= 5, f"only {page.details} <details>"
    assert len(page.summaries) == page.details, "a <details> has no <summary>"
    assert all(page.summaries), "empty <summary>"


def check_no_external_code(root):
    page = load(root, "index.html")
    assert not [a for a, _ in page.scripts if a.get("src")], "page loads a script"
    sheets = [l["href"] for l in page.links if l.get("rel") == "stylesheet"]
    assert sheets, "no stylesheet"
    assert all(is_local(h) for h in sheets), f"external stylesheet: {sheets}"


# ---------- Task 3: search files and AdMob ----------

import json  # noqa: E402

PLAY_URL = "https://play.google.com/store/apps/details?id=com.devgarage.mygoalstracker"


def read(root, rel):
    path = root / rel
    if not path.is_file():
        raise AssertionError(f"missing {rel}")
    return path.read_text(encoding="utf-8")


def json_ld(page):
    found = {}
    for attrs, text in page.scripts:
        if attrs.get("type") == "application/ld+json":
            data = json.loads(text)
            for item in data if isinstance(data, list) else [data]:
                found[item.get("@type")] = item
    return found


def check_sitemap(root):
    text = read(root, "sitemap.xml")
    assert f"<loc>{SITE_URL}</loc>" in text, "sitemap.xml does not list the home page"


def check_404(root):
    page = load(root, "404.html")
    assert page.title, "404.html has no title"
    assert BASE_PATH in page.anchors, "404.html has no link home"
    assert page.metas.get("robots", "").startswith("noindex"), "404.html is indexable"


def check_app_data(root):
    app = json_ld(load(root, "index.html")).get("SoftwareApplication")
    assert app, "no SoftwareApplication JSON-LD"
    assert app.get("name") == "My Goals Tracker", f"name is {app.get('name')}"
    assert app.get("operatingSystem") == "ANDROID", "operatingSystem is not ANDROID"
    assert app.get("url") == PLAY_URL, f"url is {app.get('url')}"
    offers = app.get("offers", {})
    assert str(offers.get("price")) == "0", f"price is {offers.get('price')}"


def check_faq_data(root):
    page = load(root, "index.html")
    faq = json_ld(page).get("FAQPage")
    assert faq, "no FAQPage JSON-LD"
    asked = [q["name"] for q in faq.get("mainEntity", [])]
    assert asked == page.summaries, f"FAQ data {asked} != visible {page.summaries}"
    answered = [q["acceptedAnswer"]["text"] for q in faq["mainEntity"]]
    for data, shown in zip(answered, page.answers):
        assert data == shown, f"FAQ data answer differs from the page: {data!r} vs {shown!r}"
    assert len(answered) == len(page.answers), "FAQ answer count differs from the page"


def check_share_tags(root):
    page = load(root, "index.html")
    for key in ("og:title", "og:description", "og:image", "og:url", "twitter:card"):
        assert page.metas.get(key), f"no {key}"
    image = page.metas["og:image"]
    assert image.startswith(SITE_URL), f"og:image is not absolute: {image}"
    assert (root / image[len(SITE_URL):]).is_file(), f"og:image file missing: {image}"


def check_icons(root):
    page = load(root, "index.html")
    rels = {l.get("rel"): l.get("href") for l in page.links}
    for rel in ("icon", "apple-touch-icon"):
        assert rels.get(rel), f"no <link rel={rel}>"
        assert local_path(root, rels[rel]).is_file(), f"{rel} file missing"


# ---------- Final review: claims the app does not back up ----------

FALSE_CLAIMS = [
    "nothing sent anywhere",          # AdMob ad requests send device data to Google
    "Your data stays on your phone",  # same: only goals/tasks/answers stay on the phone
    "under a minute",                 # onboarding is several screens plus consent
]


def check_no_false_claims(root):
    text = read(root, "index.html")
    found = [c for c in FALSE_CLAIMS if c.lower() in text.lower()]
    assert not found, f"page makes claims the app does not back up: {found}"


CHECKS = [check_no_false_claims, check_head, check_one_h1, check_play_links, check_privacy_link,
          check_images, check_local_files_exist, check_questions,
          check_no_external_code, check_sitemap,
          check_404, check_app_data, check_faq_data, check_share_tags,
          check_icons]


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    failed = 0
    for check in CHECKS:
        try:
            check(root)
            print(f"PASS {check.__name__}")
        except AssertionError as e:
            failed += 1
            print(f"FAIL {check.__name__}: {e}")
    print(f"{len(CHECKS) - failed}/{len(CHECKS)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
