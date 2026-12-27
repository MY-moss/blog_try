"""Check VitePress's compiled pages without contacting an external service."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import sys

BASE = "/blog_try/"
ORIGIN = "https://preview.invalid"
# Public URLs in the original site, independent of the current source tree.
LEGACY = set("""index.html 404.html api-examples.html markdown-examples.html
txt/menu.html txt/essay/txt1.html txt/essay/txt2.html txt/tech/txt1.html
txt/tech/txt2.html txt/match/CTF/txt1.html txt/match/CTF/txt2.html
txt/match/practice/txt1.html txt/match/practice/txt2.html""".split())


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.refs = set(), []
        self.lang = ""
        self.heading = self.missing_alt = 0
        self.in_title = False
        self.title = ""

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "html":
            self.lang = attrs.get("lang", "")
        if tag == "title":
            self.in_title = True
        if tag == "h1":
            self.heading += 1
        if tag == "img" and "alt" not in attrs:
            self.missing_alt += 1
        for key in ("href", "src"):
            if attrs.get(key):
                self.refs.append(attrs[key])

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def check(root, required=LEGACY):
    root = Path(root).resolve()
    docs, issues = {}, []
    for path in sorted(root.rglob("*.html")):
        page = Document()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        docs[path.relative_to(root).as_posix()] = page
    issues.extend("missing route: " + route for route in sorted(required - docs.keys()))
    if not docs:
        issues.append("no HTML output")
    refs_checked = 0
    for name, doc in docs.items():
        if doc.lang.lower() != "zh-cn":
            issues.append(f"{name}: missing or wrong site language")
        if not doc.title.strip() or not doc.heading:
            issues.append(f"{name}: expected a title and main heading")
        if doc.missing_alt:
            issues.append(f"{name}: {doc.missing_alt} image(s) without an alt attribute")

        for ref in doc.refs:
            target = urlsplit(urljoin(ORIGIN + BASE + name, ref))
            if target.scheme not in ("https", "http") or target.netloc != "preview.invalid":
                continue
            refs_checked += 1
            route = unquote(target.path)
            if not route.startswith(BASE):
                issues.append(f"{name}: outside deployment base: {ref}")
                continue
            dest = (root / route[len(BASE):]).resolve()
            if not dest.is_relative_to(root):
                issues.append(f"{name}: outside build directory: {ref}")
                continue
            if dest.is_dir() or route.endswith("/"):
                dest /= "index.html"
            elif not dest.is_file() and not dest.suffix:
                dest = dest.with_suffix(".html")
            if not dest.is_file():
                issues.append(f"{name}: missing target: {ref}")
                continue
            dest_page = docs.get(dest.relative_to(root).as_posix())
            fragment = unquote(target.fragment)
            if fragment and dest_page and fragment not in dest_page.ids:
                issues.append(f"{name}: missing fragment: {ref}")
    return len(docs), refs_checked, sorted(set(issues))


if __name__ == "__main__":
    pages, links, errors = check(Path("docs/.vitepress/dist"))
    print(f"{pages} HTML pages; {links} local references checked; {len(errors)} errors")
    for error in errors:
        print(error, file=sys.stderr)
    sys.exit(bool(errors))
