from html.parser import HTMLParser
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://faridbarahimi.github.io"


def test_homepage_has_single_primary_heading_and_accessibility_navigation():
    text = (ROOT / "index.html").read_text(encoding="utf-8")
    assert text.count("<h1") == 1
    assert 'class="skip-link"' in text and 'href="#main-content"' in text
    assert 'aria-label="Main navigation"' in text
    assert 'href="./docs/"' in text
    assert 'href="https://aicp-chat-clean.aicp-farid.workers.dev/tools/"' in text


def test_homepage_metadata_and_no_fake_live_counts():
    text = (ROOT / "index.html").read_text(encoding="utf-8")
    for token in ['rel="canonical" href="' + BASE + '/"', 'name="twitter:card"', 'property="og:url"', 'name="description"']:
        assert token in text
    assert "AICP SYSTEM CONCEPT · ILLUSTRATIVE" in text
    for label in ["Workers Active", "Tasks Running", "Evidence Verified", "Models Online"]:
        assert label not in text


def test_docs_has_canonical_social_metadata_and_webpage_schema():
    text = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
    assert 'rel="canonical" href="' + BASE + '/docs/"' in text
    assert 'property="og:title"' in text and 'name="twitter:card"' in text
    match = re.search(r'<script type="application/ld\+json">(.*?)</script>', text)
    assert match
    data = json.loads(match.group(1))
    assert data["@type"] == "WebPage" and data["url"] == BASE + "/docs/"
    assert 'id="main-content"' in text
    assert 'aria-label="Primary navigation"' in text


def test_sitemap_is_valid_and_lists_indexable_pages():
    root = ET.parse(ROOT / "sitemap.xml").getroot()
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [x.text for x in root.findall("s:url/s:loc", ns)]
    assert urls == [BASE + "/", BASE + "/docs/"]


def test_favicon_is_valid_svg_and_has_accessible_title():
    text = (ROOT / "favicon.svg").read_text(encoding="utf-8")
    assert text.startswith("<svg") and "viewBox=\"0 0 64 64\"" in text
    ET.fromstring(text)
    assert "<title" in text


def test_404_is_noindex_and_has_recovery_link():
    text = (ROOT / "404.html").read_text(encoding="utf-8")
    assert 'name="robots" content="noindex,follow"' in text
    assert 'href="/"' in text


def test_stylesheet_includes_keyboard_focus_and_reduced_motion_support():
    text = (ROOT / "style.css").read_text(encoding="utf-8")
    assert ":focus-visible" in text and ".skip-link:focus" in text
    assert "prefers-reduced-motion:reduce" in text
