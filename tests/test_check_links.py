import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_links  # noqa: E402


class LocalTargetTest(unittest.TestCase):
    def test_ignores_external_and_inline_refs(self):
        for ref in ("https://github.com/myselfshravan", "//cdn.example/x.js", "#about", "mailto:a@b.c",
                    "tel:+91", "javascript:void(0)", "data:image/png;base64,xx", ""):
            self.assertIsNone(check_links.local_target(check_links.ROOT, ref), ref)

    def test_resolves_relative_paths_and_strips_query(self):
        t = check_links.local_target(check_links.ROOT, "assets/css/style.css?v=2#x")
        self.assertEqual(t, check_links.ROOT / "assets/css/style.css")

    def test_index_has_no_broken_local_links(self):
        missing = check_links.check([check_links.ROOT / "index.html"])
        self.assertEqual(missing, [], "index.html must not reference missing local files")


if __name__ == "__main__":
    unittest.main()
