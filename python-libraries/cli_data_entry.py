"""Command Line Data Curation homework.

A small Rich app for recording tennis players who switched the country
they represent. Shows a few example switches, asks for new ones, has the
user confirm each entry and saves the confirmed entries as JSON.
"""

import json
from pathlib import Path

from rich.console import Console
from rich.table import Table

console = Console()

OUTPUT_FILE = Path(__file__).parent / "tennis_switches.json"

# Example rows taken from players.csv in my group project
EXAMPLE_SWITCHES = [
    {"player": "Elena Rybakina", "from_nation": "RUS", "to_nation": "KAZ", "switch_year": "2018",
     "source_url": "https://www.tennis365.com/tennis-news/why-did-elena-rybakina-change-nationality"},
    {"player": "Natela Dzalamidze", "from_nation": "RUS", "to_nation": "GEO", "switch_year": "2022",
     "source_url": "https://www.cbssports.com/tennis/news/wimbledon-2022-natela-dzalamidze-changes-nationality-from-russian-to-georgian-in-order-to-play-in-tournament"},
    {"player": "Daria Kasatkina", "from_nation": "RUS", "to_nation": "AUS", "switch_year": "2025",
     "source_url": "https://aapnews.aap.com.au/news/russian-born-kasatkina-switches-allegiance-to-australia"},
]

FIELDS = [
    ("player", "Player name"),
    ("from_nation", "Country they used to represent (3-letter code, e.g. RUS)"),
    ("to_nation", "Country they represent now (3-letter code, or NEUTRAL)"),
    ("switch_year", "Year of the switch"),
    ("source_url", "Link to a source that reports the switch"),
]


def show_switches(rows, title):
    """Print a list of switch records as a Rich table."""
    table = Table(title=title)
    table.add_column("Player", style="magenta")
    table.add_column("From", style="cyan")
    table.add_column("To", style="cyan")
    table.add_column("Year", justify="right")
    table.add_column("Source", overflow="fold")
    for row in rows:
        table.add_row(row["player"], row["from_nation"], row["to_nation"], row["switch_year"], row["source_url"])
    console.print(table)


def ask_field(key, label):
    """Keep asking until the user types something valid for this field."""
    while True:
        value = console.input(f"[bold]{label}:[/bold] ").strip()
        if not value:
            console.print("[red]This field can't be empty.[/red]")
        elif key == "switch_year" and not (value.isdigit() and len(value) == 4):
            console.print("[red]Enter a 4-digit year, like 2018.[/red]")
        elif key == "source_url" and not value.startswith(("http://", "https://")):
            console.print("[red]The source should be a full link starting with http.[/red]")
        else:
            return value.upper() if key in ("from_nation", "to_nation") else value


def enter_switch():
    """Collect one record and only return it once the user confirms it."""
    while True:
        entry = {key: ask_field(key, label) for key, label in FIELDS}
        show_switches([entry], "Your entry")
        answer = console.input("Is this correct? [bold](y/n)[/bold] ").strip().lower()
        if answer in ("y", "yes"):
            return entry
        console.print("[yellow]No problem, let's enter it again.[/yellow]\n")


def save_switches(new_rows):
    """Add confirmed rows to the JSON file, keeping anything saved before."""
    existing = []
    if OUTPUT_FILE.exists():
        existing = json.loads(OUTPUT_FILE.read_text(encoding="utf-8"))
    OUTPUT_FILE.write_text(json.dumps(existing + new_rows, indent=2, ensure_ascii=False), encoding="utf-8")


def main():
    console.print("[bold cyan]Tennis players who switched countries[/bold cyan]")
    console.print("Here are some switches already recorded:\n")
    show_switches(EXAMPLE_SWITCHES, "Example switches")

    console.print("\n[bold cyan]Now add your own.[/bold cyan] Each one gets checked before it's saved.\n")
    new_rows = []
    while True:
        new_rows.append(enter_switch())
        more = console.input("Add another player? [bold](y/n)[/bold] ").strip().lower()
        if more not in ("y", "yes"):
            break

    save_switches(new_rows)
    console.print(f"\n[green]Saved {len(new_rows)} record(s) to:[/green] {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    main()
