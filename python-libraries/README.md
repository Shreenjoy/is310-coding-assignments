# Command Line Data Curation

Shreenjoy (Joy) Sengupta | IS310 Fall 2026

## What it collects

Tennis players who switched the country they represent, which is the topic of my group project strand. Each record has:

| Field | Example |
| --- | --- |
| `player` | Elena Rybakina |
| `from_nation` | RUS |
| `to_nation` | KAZ (or NEUTRAL) |
| `switch_year` | 2018 |
| `source_url` | a link to an article reporting the switch |

The example rows the app shows first come from `players.csv` in my group project.

## How to run it

```bash
cd python-libraries
python3 -m venv .venv
source .venv/bin/activate          # PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python cli_data_entry.py
```

The app shows the example switches in a Rich table, then asks for each field. It checks the year is 4 digits and the source is a full link, shows your entry back in a table and asks if it's correct. If you say no, you re-enter it. Only confirmed records get saved, to `tennis_switches.json` in this folder, and it prints the full path when it's done.

`tennis_switches.json` is a sample file made by running the script (Bublik and Putintseva).

## Pathway 2: the HTML version

I used AI (Claude) to write the code, so I did Pathway 2. `data_entry.html` collects the same five fields in a browser. Open it by double clicking it. It blocks empty fields and bad codes, years and links, shows each record in a table where you can remove it and downloads everything as `tennis_switches.json`.

### Comparing the two

**What each one makes easier or harder.** The CLI is faster if you're already in the terminal and know the fields, but it's one question at a time with no going back. If you mistype field 4 you have to say "no" at the end and redo all 5. The HTML form shows every field at once, so you can fix one box and resubmit, and you can see all your records together and remove one.

**Did they lead to different choices?** Yes. In the CLI the "is this correct?" step is the main way to catch mistakes. In the HTML version a pop-up confirm turned out to be annoying, so the table itself became the review step: you look at it and hit Remove if something's wrong. The form also needed hints under the labels (like "3-letter code, e.g. RUS") because there's no prompt text the way the CLI has. Validation ended up the same in both: required fields, a 4-digit year and a link starting with http.

**What the AI did.** Claude wrote both versions and the sample data run. Things that changed during the build: the confirm pop-up was dropped from the HTML version, `requirements.txt` was trimmed down from a full `pip freeze` (which pulled in requests and bs4 from other assignments) to just Rich and its dependencies. Both versions also uppercase country codes automatically, so "rus" and "RUS" don't end up as different values. The prompts and responses are in `ai-chat-log.md`.

**Which fits my material better?** The HTML form. Switch records need a source link for every row, and those URLs are long and easy to mistype. Pasting into a box you can see and fix is much easier than in a terminal prompt. It's also something a non-coder in my group could actually use. The CLI is fine for me adding a couple of rows quickly.
