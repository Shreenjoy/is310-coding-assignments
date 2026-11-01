"""Community Wikis and Web Scraping homework.

Question: which real-world places does Bulbapedia say inspired each core
series Pokemon region, and how much of each region's article is about
that real-world inspiration?

Level 1: the Region page, to get the list of core series regions.
Level 2: each region's own article, to pull its "Design concept" section.
"""

import csv
import re
import time
import unicodedata
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE = "https://bulbapedia.bulbagarden.net"
START_URL = BASE + "/wiki/Region"
HEADERS = {"User-Agent": "is310-course-scraper/1.0 (student project; joys3@illinois.edu)"}
DELAY = 5  # robots.txt asks for Crawl-delay: 5
OUTPUT = Path(__file__).parent / "pokemon_region_inspirations.csv"

# Real places to look for in each Design concept section
PLACES = [
    "Japan", "Hokkaido", "Kyushu", "Kansai", "Kanto region", "Tokyo", "Osaka", "Kyoto", "Okinawa",
    "United States", "New York", "Hawaii",
    "France", "Paris", "United Kingdom", "Great Britain", "England", "Scotland",
    "Spain", "Portugal", "Iberian",
]


def get_page(url):
    """Fetch a page and return its content area, or None if it isn't a 200."""
    response = requests.get(url, headers=HEADERS, timeout=20)
    if response.status_code != 200:
        print(f"Skipping {url}: status {response.status_code}")
        return None
    soup = BeautifulSoup(response.text, "html.parser")
    return soup.select_one("#mw-content-text .mw-parser-output")


def core_region_links(content):
    """Read the navbox on the Region page and return (name, url) for each core series region."""
    for header in content.find_all(["th", "td"]):
        if header.get_text(strip=True) != "Core series":
            continue
        cell = header.find_next_sibling(["td", "th"])
        links = []
        depth = 0
        # Sub-areas like Sevii Islands come in parentheses after each region, so skip
        # any link that sits inside an open bracket
        for node in cell.children:
            if isinstance(node, str):
                depth += node.count("(") - node.count(")")
            elif node.name == "a" and depth == 0:
                links.append((node.get_text(strip=True), urljoin(BASE, node["href"])))
        return links
    return []


def section_text(content, heading_text):
    """Return the text under a heading, up to the next heading of the same or higher level."""
    for heading in content.find_all(["h2", "h3"]):
        if heading.get_text(strip=True) == heading_text:
            level = heading.name
            # Newer MediaWiki wraps headings in a div, so walk from the wrapper if there is one
            start = heading.parent if "mw-heading" in (heading.parent.get("class") or []) else heading
            parts = []
            for sib in start.find_next_siblings():
                inner = sib if sib.name in ("h2", "h3") else sib.find(["h2", "h3"])
                if inner is not None and inner.name <= level:
                    break
                parts.append(sib.get_text(" ", strip=True))
            return " ".join(parts)
    return ""


def strip_accents(text):
    """Turn Kantō into Kanto and Hokkaidō into Hokkaido so the place list still matches."""
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def word_count(text):
    return len(re.findall(r"\b\w+\b", text))


def main():
    content = get_page(START_URL)
    if content is None:
        return
    regions = core_region_links(content)
    print(f"Found {len(regions)} core series regions: {', '.join(name for name, _ in regions)}")

    rows = []
    for name, url in regions:
        time.sleep(DELAY)
        page = get_page(url)
        if page is None:
            continue
        # Most regions have a "Design concept" subsection; Kanto and Johto only have the combined heading
        concept = section_text(page, "Design concept") or section_text(page, "Etymology and design concept")
        article_words = word_count(page.get_text(" ", strip=True))
        concept_words = word_count(concept)
        plain = strip_accents(concept)
        places = [p for p in PLACES if re.search(r"\b" + re.escape(p) + r"\b", plain)]
        rows.append({
            "region": name,
            "url": url,
            "article_words": article_words,
            "design_concept_words": concept_words,
            "design_concept_share": round(concept_words / article_words, 3) if article_words else "",
            "places_mentioned": "; ".join(places),
            "design_concept_start": concept[:200],
        })
        print(f"{name}: {concept_words} of {article_words} words, places: {', '.join(places) or 'none found'}")

    with OUTPUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} rows to {OUTPUT.resolve()}")


if __name__ == "__main__":
    main()
