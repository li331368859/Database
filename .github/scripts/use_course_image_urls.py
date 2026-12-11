"""Use the course site's own image URLs in rendered posts."""
from pathlib import Path
import re
import sys


IMAGE_TAG = re.compile(r'<img\b[^>]*>', re.IGNORECASE)
CANONICAL = re.compile(r'\sdata-canonical-src="([^"]+)"', re.IGNORECASE)
IMAGE_SOURCE = re.compile(r'(\ssrc=")[^"]*(")', re.IGNORECASE)


def restore_source(match, asset_prefix):
    tag = match.group()
    canonical = CANONICAL.search(tag)
    if canonical and canonical[1].startswith(asset_prefix):
        return IMAGE_SOURCE.sub(
            lambda source: source[1] + canonical[1] + source[2], tag, count=1
        )
    return tag


posts = Path(sys.argv[1])
asset_prefix = sys.argv[2].rstrip("/") + "/assets/"
for page in posts.glob("*.html"):
    original = page.read_text(encoding="utf-8")
    updated = IMAGE_TAG.sub(lambda tag: restore_source(tag, asset_prefix), original)
    if updated != original:
        page.write_text(updated, encoding="utf-8")
