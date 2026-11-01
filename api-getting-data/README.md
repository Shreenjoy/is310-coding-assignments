# GETting Culture Across APIs

Shreenjoy (Joy) Sengupta | IS310 Fall 2026

## What I did

`getting_culture.py` looks up the 10 tennis players from my group project strand (players who switched the country they represent, plus two who were made neutral in 2022) in two APIs:

1. **MediaWiki Action API (English Wikipedia).** For each player: the `langlinks` (which other language Wikipedias have an article on them) and their Wikidata ID.
2. **TheSportsDB** (free key `123`). For each player: the one `strNationality` value it stores, plus birth date and team.

**The connection:** I compared TheSportsDB's single nationality with the country each player actually represents now (from my project's `players.csv`), and checked whether the Wikipedia editions in the languages of the old and new country both cover the player.

Run it with:

```bash
python -m pip install requests rich
python getting_culture.py
```

Saved data (item data only, no raw responses, and no keys since the free key is public and in the URL):
- `wikipedia_langlinks_players.json`
- `thesportsdb_players.json`
- `wikipedia_vs_thesportsdb_comparison.json`

## What came back

| Player | Switch | TheSportsDB says | Wikipedia languages | Old / new country wikis |
| --- | --- | --- | --- | --- |
| Elena Rybakina | RUS to KAZ | Kazakhstan | 51 | ru yes, kk yes |
| Alexander Bublik | RUS to KAZ | Kazakhstan | 24 | ru yes, **kk no** |
| Yulia Putintseva | RUS to KAZ | Kazakhstan | 31 | ru yes, kk yes |
| Mikhail Kukushkin | RUS to KAZ | Kazakhstan | 28 | ru yes, kk yes |
| Andrey Golubev | RUS to KAZ | Kazakhstan | 23 | ru yes, kk yes |
| Alexander Shevchenko | RUS to KAZ | **not in TheSportsDB** | 13 | ru yes, **kk no** |
| Daria Kasatkina | RUS to AUS | **Russia** | 38 | ru yes, en yes |
| Natela Dzalamidze | RUS to GEO | **Russia** | 14 | ru yes, **ka no** |
| Andrey Rublev | RUS to neutral | Russia | 37 | ru yes |
| Aryna Sabalenka | BLR to neutral | Belarus | 51 | be yes, ru yes |

Findings:
- **TheSportsDB has two players under their old country.** Kasatkina has played for Australia since March 2025 and Dzalamidze for Georgia since June 2022, but both still show "Russia". The field doesn't say whether it means passport, birthplace or the flag they play under, so there's no way to tell if it's out of date or just measuring something else.
- **There's no "neutral" option.** Rublev and Sabalenka have played without a flag since 2022, but the field just says Russia and Belarus. That's the same problem I found in the Sackmann data for my project.
- **Shevchenko isn't in TheSportsDB at all.** Searching "Shevchenko" only returns a Ukrainian soccer player.
- **The name match on Wikipedia failed too, but in a different way.** "Alexander Shevchenko" on English Wikipedia is a disambiguation page, so my first run counted the languages of the wrong page (6 instead of 13). I had to add a check for disambiguation pages and look up "Alexander Shevchenko (tennis)" instead. Name searching is the weak point of both APIs.
- **The Kazakh Wikipedia doesn't cover everyone Kazakhstan recruited.** Bublik has played for Kazakhstan since 2016 and has no Kazakh article, and neither does Shevchenko. Dzalamidze has no Georgian article either. The Russian Wikipedia covers all 10 players, including the ones who left.

## Comparing the two APIs

**What they asked of me.** Wikipedia asked for nothing but good behavior: no key and no account, but its etiquette page says to send an informative User-Agent with contact info and to make requests one at a time, or you "may be IP-blocked without notice." TheSportsDB wants a key, but the free one is literally `123`, printed in the docs and put right in the URL. Wikipedia expects to be talking to anyone, including bots and researchers, as long as they identify themselves. TheSportsDB expects app developers, and the free key is basically a demo to get you to upgrade.

**Rate limits.** MediaWiki has "no hard speed limit on read requests," just a request not to take the site down. TheSportsDB gives free users 30 requests a minute (Premium gets 100, Business 120) and sends a 429 error if you go over. Its docs say the free API used to have no limits "but sadly it became too popular." Wikipedia is built for huge scale. TheSportsDB plans for a small app checking a few scores, and if you want more you pay. My 10-player script was fine on both, but a study of every WTA player would hit TheSportsDB's limit fast.

**How the data is shaped.** Both returned clean JSON. TheSportsDB is easy for one player at a time with one flat record and fields like `strNationality`, but there's no way to ask "everyone who used to play for Russia." Wikipedia's langlinks are easy to get for many pages at once, but they only tell you that an article exists, not what it says. TheSportsDB's structure makes "what country is this player?" easy to ask and makes "when did they change and why?" impossible to ask, because there's only one slot.

**Who runs them.** The MediaWiki API on Wikipedia is run by the Wikimedia Foundation, a nonprofit funded mostly by donations, and the content is written by volunteers. TheSportsDB describes itself as "an open, crowd-sourced sports database" and funds itself with paid tiers. Version 2 of its API is premium only and "will be the only version developed going forward." If TheSportsDB started charging for everything, a project like mine would lose the free tier. Wikipedia feels more stable, but it depends on volunteers deciding a player is worth writing about, which is exactly what's missing for Bublik in Kazakh.

**What's missing.** Both are tilted toward big, English-speaking audiences. TheSportsDB's records come from contributors who are mostly tracking popular leagues, so a mid-ranked player like Shevchenko doesn't exist there. On Wikipedia, the Russian edition covers players better than the editions of the countries they now play for, so if you used Wikipedia coverage to measure who a country claims as its own, you'd get the opposite of the real flags. This is what Acker and Kreisberg (2019) point out about API-driven archives: what you can get is shaped by what the platform's designers expected users to want, and researchers aren't who it was built for. Freelon (2018) says researchers in the "post-API age" can't count on APIs being stable or complete. I felt that here. Neither API was made to answer my research question, and I had to work around a single nationality slot and name searches that broke on a common name.

## References

Acker, A., & Kreisberg, A. (2019). Social media data archives in an API-driven world. *Archival Science, 20*(2), 105–123. https://doi.org/10.1007/s10502-019-09325-9

Freelon, D. (2018). Computational research in the post-API age. *Political Communication, 35*(4), 665–668. https://doi.org/10.1080/10584609.2018.1477506

## AI use

I used Claude to write the script and this README. See `ai-chat-log.md`.
