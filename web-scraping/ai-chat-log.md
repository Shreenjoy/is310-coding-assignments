# AI Chat Log: Community Wikis and Web Scraping

**Tool used:** Claude Code (Claude Opus 5.5), in the terminal, 2026-11-01

**My prompts:**

> can you go through [my Canvas assignment list] on canvas in brave and then go to each assinment and create a workflow to do them

Claude read each assignment on the course site and wrote a step-by-step plan. I then pasted that plan back to it, which it took as a request to do the assignments.

**What Claude did:**

- Tested Bulbapedia, Tolkien Gateway and Minecraft Wiki with the course snippet (all returned 200), then read Bulbapedia's robots.txt (Crawl-delay 5) and license (CC BY-NC-SA 2.5).
- Wrote wiki_scraping.py to read the Region page's navbox (level 1) and then each region article's Design concept section (level 2).
- Debugging: the first run found 0 regions because the navbox header is a td, not a th, and sub-areas sit in parentheses. Later Kanto and Johto had 0 words because they only have a combined 'Etymology and design concept' heading. Place names with macrons (Kantō) didn't match until accents were stripped.
- Wrote the README, including the gap between word and keyword counts and what they're standing in for.

**What I need to know:** Claude wrote this, so I'm responsible for understanding and testing it before I submit it.
