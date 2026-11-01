"""GETting Culture Across APIs homework.

API 1: the English Wikipedia MediaWiki Action API. For each tennis player
from my group project, get the language editions that have an article on
them (langlinks) and their Wikidata ID.

API 2: TheSportsDB (free key 123). Look up the same player and get the
single nationality value it stores.

Connection: compare TheSportsDB's one nationality with the country I have
for each player in my project, and check whether the Wikipedia editions
of both the old and new country cover the player.
"""

import json
import time
from pathlib import Path

import requests
from rich.console import Console
from rich.table import Table

console = Console()

HEADERS = {"User-Agent": "is310-course-scraper/1.0 (student project; joys3@illinois.edu)"}
WIKI_API = "https://en.wikipedia.org/w/api.php"
SPORTSDB_API = "https://www.thesportsdb.com/api/v1/json/123/searchplayers.php"
DELAY = 2.5  # TheSportsDB free tier allows 30 requests a minute; MediaWiki asks for requests in series
OUT_DIR = Path(__file__).parent

# From players.csv in my group project: who they used to play for and who they play for now.
# The language codes are the Wikipedia editions for those countries' main languages.
PLAYERS = [
    {"player": "Elena Rybakina", "from_nation": "RUS", "to_nation": "KAZ", "wikis": ["ru", "kk"]},
    {"player": "Alexander Bublik", "from_nation": "RUS", "to_nation": "KAZ", "wikis": ["ru", "kk"]},
    {"player": "Yulia Putintseva", "from_nation": "RUS", "to_nation": "KAZ", "wikis": ["ru", "kk"]},
    {"player": "Mikhail Kukushkin", "from_nation": "RUS", "to_nation": "KAZ", "wikis": ["ru", "kk"]},
    {"player": "Andrey Golubev", "from_nation": "RUS", "to_nation": "KAZ", "wikis": ["ru", "kk"]},
    # Plain "Alexander Shevchenko" is a disambiguation page on English Wikipedia
    {"player": "Alexander Shevchenko", "wiki_title": "Alexander Shevchenko (tennis)",
     "from_nation": "RUS", "to_nation": "KAZ", "wikis": ["ru", "kk"]},
    {"player": "Daria Kasatkina", "from_nation": "RUS", "to_nation": "AUS", "wikis": ["ru", "en"]},
    {"player": "Natela Dzalamidze", "from_nation": "RUS", "to_nation": "GEO", "wikis": ["ru", "ka"]},
    {"player": "Andrey Rublev", "from_nation": "RUS", "to_nation": "NEUTRAL", "wikis": ["ru"]},
    {"player": "Aryna Sabalenka", "from_nation": "BLR", "to_nation": "NEUTRAL", "wikis": ["be", "ru"]},
]

# How TheSportsDB writes the countries I use codes for
COUNTRY_NAMES = {"RUS": "Russia", "KAZ": "Kazakhstan", "AUS": "Australia", "GEO": "Georgia", "BLR": "Belarus"}


def get_json(url, params):
    """GET a URL and return parsed JSON, or None on a bad status or bad JSON."""
    try:
        response = requests.get(url, params=params, headers=HEADERS, timeout=20)
    except requests.RequestException as error:
        console.print(f"[red]Request failed:[/red] {error}")
        return None
    if response.status_code != 200:
        console.print(f"[red]{url} returned {response.status_code}[/red]")
        return None
    try:
        return response.json()
    except ValueError:
        console.print(f"[red]{url} did not return JSON[/red]")
        return None


def wikipedia_lookup(name):
    """Return the Wikipedia title, Wikidata ID and language editions for a player."""
    params = {
        "action": "query",
        "titles": name,
        "prop": "langlinks|pageprops",
        "lllimit": "max",
        "redirects": 1,
        "format": "json",
        "formatversion": 2,
    }
    data = get_json(WIKI_API, params)
    if not data:
        return None
    page = data["query"]["pages"][0]
    if page.get("missing"):
        return None
    if "disambiguation" in page.get("pageprops", {}):
        console.print(f"[yellow]{page['title']} is a disambiguation page, not a player[/yellow]")
        return None
    return {
        "title": page["title"],
        "wikidata_id": page.get("pageprops", {}).get("wikibase_item", ""),
        "languages": sorted(link["lang"] for link in page.get("langlinks", [])),
    }


def sportsdb_lookup(name):
    """Return TheSportsDB's record for a tennis player with this name, if there is one."""
    data = get_json(SPORTSDB_API, {"p": name.replace(" ", "_")})
    if not data or not data.get("player"):
        return None
    tennis = [p for p in data["player"] if p.get("strSport") == "Tennis"]
    if not tennis:
        return None
    p = tennis[0]
    return {
        "id": p.get("idPlayer"),
        "name": p.get("strPlayer"),
        "nationality": p.get("strNationality"),
        "born": p.get("dateBorn"),
        "team": p.get("strTeam"),
        "matches_found": len(tennis),
    }


def main():
    wiki_rows, sportsdb_rows, compared = [], [], []

    for entry in PLAYERS:
        name = entry["player"]
        console.rule(name)

        wiki = wikipedia_lookup(entry.get("wiki_title", name))
        console.print("[bold]Wikipedia:[/bold]", wiki)
        time.sleep(DELAY)

        sdb = sportsdb_lookup(name)
        console.print("[bold]TheSportsDB:[/bold]", sdb)
        time.sleep(DELAY)

        if wiki:
            wiki_rows.append({"player": name, **wiki, "language_count": len(wiki["languages"])})
        if sdb:
            sportsdb_rows.append({"player": name, **sdb})

        # English is the wiki we query, so it always "has" the article
        langs = set(wiki["languages"]) | {"en"} if wiki else set()
        expected = COUNTRY_NAMES.get(entry["to_nation"], entry["to_nation"])
        sdb_nat = sdb["nationality"] if sdb else None
        if sdb_nat is None:
            match = "not found in TheSportsDB"
        elif sdb_nat == expected:
            match = "matches current flag"
        elif sdb_nat == COUNTRY_NAMES.get(entry["from_nation"]):
            match = "matches OLD country"
        else:
            match = "different"
        compared.append({
            "player": name,
            "project_from": entry["from_nation"],
            "project_to": entry["to_nation"],
            "sportsdb_nationality": sdb_nat or "",
            "nationality_check": match,
            "wikipedia_languages": len(langs),
            "covered_in": "; ".join(f"{w}:{'yes' if w in langs else 'no'}" for w in entry["wikis"]),
        })

    table = Table(title="One nationality field vs. a player's story")
    for col in ["Player", "Project", "TheSportsDB", "Check", "Wiki langs", "Old/new country wikis"]:
        table.add_column(col)
    for row in compared:
        table.add_row(row["player"], f"{row['project_from']} to {row['project_to']}", row["sportsdb_nationality"],
                      row["nationality_check"], str(row["wikipedia_languages"]), row["covered_in"])
    console.print(table)

    outputs = {
        "wikipedia_langlinks_players.json": wiki_rows,
        "thesportsdb_players.json": sportsdb_rows,
        "wikipedia_vs_thesportsdb_comparison.json": compared,
    }
    for filename, rows in outputs.items():
        path = OUT_DIR / filename
        path.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
        console.print(f"Saved {len(rows)} rows to {path.resolve()}")


if __name__ == "__main__":
    main()
