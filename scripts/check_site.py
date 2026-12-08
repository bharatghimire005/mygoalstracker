"""Checks the website files. Standard library only, nothing to install.

Usage (from the repo root): python3 -I scripts/check_site.py .
Exit code 0 when every check passes, 1 otherwise.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path

SITE_URL = "https://bharatghimire005.github.io/"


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
        self.details = 0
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
        if tag in ("title", "summary", "script"):
            self._capture, self._buf = tag, []
            if tag == "script":
                self._script_attrs = a

    def handle_endtag(self, tag):
        if tag != self._capture:
            return
        text = " ".join("".join(self._buf).split())
        if tag == "title":
            self.title = text
        elif tag == "summary":
            self.summaries.append(text)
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
    page = load(root, "index.html")
    refs = page.anchors + [i.get("src", "") for i in page.imgs]
    refs += [l.get("href", "") for l in page.links]
    for ref in refs:
        if is_local(ref):
            path = ref.split("#")[0].split("?")[0].lstrip("/")
            target = root / (path or "index.html")
            if target.is_dir():
                target = target / "index.html"
            assert target.is_file(), f"broken local reference: {ref}"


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


CHECKS = [check_head, check_one_h1, check_play_links, check_privacy_link,
          check_images, check_local_files_exist, check_questions,
          check_no_external_code]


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
