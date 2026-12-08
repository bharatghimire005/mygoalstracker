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


CHECKS = [check_head]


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
