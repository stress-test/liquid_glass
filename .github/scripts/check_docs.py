"""Check the repository's Markdown pages and published module links offline."""
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[2]
RAW = "https://github.com/stress-test/liquid_glass/raw/refs/heads/main/"
markdown = MarkdownIt("commonmark").enable("table")


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.anchors = set()
        self.heading = None
        self.source = path.read_text(encoding="utf-8")
        self.feed(markdown.render(self.source))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.heading = ""
        if tag == "img" and not attrs.get("alt", "").strip():
            raise ValueError(f"Missing image description: {attrs.get('src')}")
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if "srcset" in attrs:
            self.links.extend(item.split()[0] for item in attrs["srcset"].split(",") if item.strip())
        for key in ("id", "name"):
            if attrs.get(key):
                self.anchors.add(attrs[key])

    def handle_data(self, data):
        if self.heading is not None:
            self.heading += data

    def handle_endtag(self, tag):
        if self.heading is not None and re.fullmatch("h[1-6]", tag):
            # Simple Unicode headings used in these guides, including Vietnamese.
            slug = re.sub(r"[^\w -]", "", self.heading.lower()).replace(" ", "-")
            self.anchors.add(slug)
            self.heading = None


def main():
    paths = [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md")]
    pages = {path: Page(path) for path in paths}
    errors = []
    for path, page in pages.items():
        for link in page.links:
            target = urlsplit(link.removeprefix(RAW))
            if target.scheme or target.netloc:
                continue
            base = ROOT if link.startswith(RAW) else path.parent
            dest = (base / unquote(target.path)).resolve() if target.path else path
            if not dest.is_relative_to(ROOT) or not dest.exists():
                errors.append(f"{path.name}: missing file {link}")
            elif target.fragment and dest in pages and unquote(target.fragment) not in pages[dest].anchors:
                errors.append(f"{path.name}: missing heading {link}")
            elif path == ROOT / "docs/guide.md" and dest.name.endswith(".mochyymodule.zip"):
                if sha256(dest.read_bytes()).hexdigest() not in page.source:
                    errors.append(f"{path.name}: SHA-256 mismatch for {dest.name}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(pages)} pages, local links, image descriptions and release checksums.")


if __name__ == "__main__":
    main()
