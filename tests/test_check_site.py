import tempfile
import unittest
from pathlib import Path
from scripts.check_site import check


def html(body):
    return '<html lang="zh-CN"><title>笔记</title><h1>笔记</h1>' + body + '</html>'


class SiteChecks(unittest.TestCase):
    def run_site(self, files, required=None):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name, content in files.items():
                p = root / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(content, encoding="utf-8")
            return check(root, required if required is not None else {"index.html"})

    def test_valid_subpath_and_external(self):
        files = {"index.html": html('<a href="/blog_try/notes/a#%E7%AC%94">笔记</a>'),
                 "notes/a.html": html('<p id="笔">好</p><img src="../assets/a.png" alt="">'
                                      '<a href="/blog_try/">首页</a><a href="https://example.org/">外站</a>'),
                 "assets/a.png": "fixture"}
        self.assertEqual(self.run_site(files), (2, 3, []))

    def test_outside_base(self):
        result = self.run_site({"index.html": html('<img src="/assets/a.png" alt="图">')})
        self.assertIn("outside deployment base", str(result[2]))

    def test_missing_local_file(self):
        result = self.run_site({"index.html": html('<a href="missing">旧链接</a>')})
        self.assertIn("missing target", str(result[2]))

    def test_missing_fragment(self):
        result = self.run_site({"index.html": html('<a href="#old">标题</a>')})
        self.assertIn("missing fragment", str(result[2]))

    def test_page_metadata_and_image(self):
        _, _, errors = self.run_site({"index.html": '<html lang="en"><img src="https://example.org/a"></html>'})
        self.assertEqual(len(errors), 3)

    def test_legacy_route_cannot_disappear(self):
        result = self.run_site({"index.html": html("")}, {"index.html", "txt/menu.html"})
        self.assertEqual(result[2], ["missing route: txt/menu.html"])

    def test_escaped_parent_path(self):
        result = self.run_site({"index.html": html('<a href="/blog_try/%2e%2e/other.html">外部路径</a>')})
        self.assertIn("outside build directory", str(result[2]))

    def test_missing_build(self):
        self.assertIn("no HTML output", self.run_site({})[2])
