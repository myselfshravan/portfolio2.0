#!/usr/bin/env python3
"""Fail if any page references a local file that doesn't exist.

Scans every *.html at the repo root for src/href/srcset/url(...) values and the CSS files for url(...),
ignoring external URLs, anchors, mailto/tel and javascript: links. Stdlib only.

    python3 scripts/check_links.py            # all pages
    python3 scripts/check_links.py index.html # just these
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
SKIP_SCHEMES = ("http:", "https:", "//", "mailto:", "tel:", "javascript:", "data:", "#")
CSS_URL = re.compile(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)")


def local_target(base: Path, ref: str):
    ref = ref.strip()
    if not ref or ref.lower().startswith(SKIP_SCHEMES) or "{{" in ref:
        return None
    path = unquote(urlsplit(ref).path)
    if not path:
        return None
    return (ROOT / path.lstrip("/")) if path.startswith("/") else (base / path)


class RefCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value is None:
                continue
            if name in ("src", "href", "data-src", "poster"):
                self.refs.append((self.getpos()[0], value))
            elif name in ("srcset", "data-srcset"):
                self.refs += [(self.getpos()[0], part.split()[0]) for part in value.split(",") if part.strip()]
            elif name == "style":
                self.refs += [(self.getpos()[0], u) for u in CSS_URL.findall(value)]


def check(files):
    missing = []
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        if f.suffix == ".css":
            refs = [(text.count("\n", 0, m.start()) + 1, m.group(1)) for m in CSS_URL.finditer(text)]
        else:
            p = RefCollector()
            p.feed(text)
            refs = p.refs
        for line, ref in refs:
            target = local_target(f.parent, ref)
            if target is not None and not target.exists():
                missing.append(f"{f.relative_to(ROOT)}:{line}: {ref}")
    return missing


def main(argv):
    if argv:
        files = [ROOT / a for a in argv]
    else:
        files = sorted(ROOT.glob("*.html")) + sorted((ROOT / "assets" / "css").glob("*.css"))
    missing = check(files)
    for m in missing:
        print(f"missing  {m}")
    print(f"{len(files)} files checked, {len(missing)} broken local reference(s)")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
