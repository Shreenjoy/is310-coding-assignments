# Community Wikis and Web Scraping

Shreenjoy (Joy) Sengupta | IS310 Fall 2026

## The wiki and my question

**Wiki:** Bulbapedia, the fan-run Pokémon encyclopedia (https://bulbapedia.bulbagarden.net)

**Question:** Which real-world places does Bulbapedia say inspired each core series Pokémon region, and how much of each region's article is spent on that real-world side?

My group project is about how sports become national culture, and my own strand is about athletes who switch the country they represent. Pokémon regions are a fun version of the same thing: a Japanese company building fictional places out of real countries (Kalos is France, Galar is Britain, Alola is Hawaii). Fans then decide how to write that connection down. For a researcher, Bulbapedia is a record of how a fan community talks about which nations and places get turned into game worlds, and how much attention each one gets compared to the in-game lore.

## Rules check

**robots.txt:** https://bulbapedia.bulbagarden.net/robots.txt

- **Allowed:** everything under `/wiki/` for all user agents. That's the normal article pages I scraped.
- **Forbidden:** search pages (`Special:Search`), random page (`Special:Randompage`), `Shipping:` pages, and page history and old revisions (`action=history`, `oldid=`).
- **Crawl-delay: 5.** So my script waits 5 seconds between requests instead of the usual 1 or 2.

**License and policies:** the footer says text is under Creative Commons BY-NC-SA 2.5, with details at https://bulbapedia.bulbagarden.net/wiki/Bulbapedia:Copyrights. That allows non-commercial reuse with attribution, which covers a class project. I only save counts, place names and the first 200 characters of each section, not full articles.

I tested the site with the course snippet first and got a 200 with a real page, not a Cloudflare challenge.

## The scraper

`wiki_scraping.py` uses `requests` and `BeautifulSoup`.

- Sends an honest User-Agent: `is310-course-scraper/1.0 (student project; joys3@illinois.edu)`
- Waits 5 seconds between requests (`time.sleep(DELAY)`)
- Checks `status_code` and skips any page that isn't a 200
- **Two levels of pages:**
  1. the **Region** page, where it reads the navigation box to get the 9 core series regions
  2. each **region article**, where it pulls the "Design concept" section (or "Etymology and design concept" for Kanto and Johto, which don't split it)

For each region it saves the article word count, the design concept word count, the share of the article that section takes up, which real places from my list show up in it and the first 200 characters.

Run it with:

```bash
python -m pip install requests beautifulsoup4
python wiki_scraping.py
```

Output: `pokemon_region_inspirations.csv`

## What I found

| Region | Design concept words | Share of article | Places mentioned |
| --- | --- | --- | --- |
| Kanto | 250 | 4.1% | Japan, Kansai, Kanto region, Tokyo |
| Johto | 192 | 3.0% | Japan, Kansai, Osaka, Kyoto |
| Hoenn | 75 | 1.4% | Kyushu |
| Sinnoh | 684 | 6.9% | Japan, Hokkaido |
| Unova | 358 | 4.8% | Hokkaido, Kyushu, Kansai, United States, New York |
| Kalos | 60 | 1.0% | France |
| Alola | 178 | 2.3% | United States, Hawaii |
| Galar | 395 | 7.8% | United Kingdom, Great Britain, England, Scotland |
| Paldea | 460 | 7.2% | Japan, Spain, Portugal, Iberian |

The first four regions are based on parts of Japan, and the later ones move out to the US, France, Britain and Spain. Galar and Paldea get the most space on their real-world inspiration, while Kalos (France) gets only 60 words, which surprised me since France is about as recognizable as it gets.

## What I actually measured

Word counts and keyword matches are stand-ins for what I care about, which is how much the real-world connection matters to fans and to the games. They aren't the same thing.

- **Word count measures how much someone wrote, not how important it is.** Kalos having 60 words probably says more about whether a Bulbapedia editor got around to that section than about how French Kalos feels. Sinnoh's 684 words could be one dedicated editor.
- **A place showing up isn't the same as a place being the inspiration.** Unova matched Hokkaido, Kyushu and Kansai, but only because one sentence explains that the composer held concerts in the places the first four regions are based on. Kanto matched Kansai because the article compares it to Johto. My keyword match can't tell "based on" from "mentioned next to."
- **My place list is my own choice.** I only search for places I already expected, so anything I didn't think of (a specific city, a region outside my list) won't show up at all.
- **It's a snapshot.** Wiki pages change all the time, so running this next month could give different counts.

Someone would be wrong to conclude from this data that Game Freak cared more about Britain than France, or that Kalos is "less based on" a real place. All it really shows is how much Bulbapedia editors have written in one section of each article right now.

## AI use

I used Claude to write the scraper and this README. See `ai-chat-log.md`.
