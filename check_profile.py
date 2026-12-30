"""Run python3 check_profile.py to check the profile's public image references offline."""

from html.parser import HTMLParser
from pathlib import Path
import re


HEADING = "## Daily arXiv word cloud and GitHub activity"
ASSETS = {
    "arXiv word cloud": "voidful/voidful/word-cloud/wordcloud/wordcloud.png",
    "GitHub activity": "voidful/github-status/main/generated/status.gif",
}


class VisibleImages(HTMLParser):
    """Collect images outside collapsed details, without fetching any images."""

    def __init__(self):
        super().__init__()
        self.expanded = []
        self.images = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "details":
            self.expanded.append("open" in attrs)
        if tag == "img" and all(self.expanded) and "hidden" not in attrs:
            self.images[attrs.get("src")] = (attrs.get("alt") or "").strip()

    def handle_endtag(self, tag):
        if tag == "details" and self.expanded:
            self.expanded.pop()


def check(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    blocks = re.split(r"(?m)^" + re.escape(HEADING) + r"[ \t]*$", text)
    if len(blocks) != 2:
        raise ValueError("Expected one section named " + HEADING)
    parser = VisibleImages()
    parser.feed(blocks[0])
    parser.images.clear()
    parser.feed(re.split(r"(?m)^#{1,2} ", blocks[1], maxsplit=1)[0])
    parser.close()
    for label, path in ASSETS.items():
        url = "https://raw.githubusercontent.com/" + path
        if not parser.images.get(url):
            raise ValueError(f"{label} needs a visible image and alt text. Expected {url}")


if __name__ == "__main__":
    try:
        check(Path(__file__).with_name("README.md").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
    print("Both profile image references and their alt text are present. No network checks.")
