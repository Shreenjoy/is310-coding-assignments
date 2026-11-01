# AI Chat Log: GETting Culture Across APIs

**Tool used:** Claude Code (Claude Opus 5.5), in the terminal, 2026-11-01

**My prompts:**

> can you go through [my Canvas assignment list] on canvas in brave and then go to each assinment and create a workflow to do them

Claude read each assignment on the course site and wrote a step-by-step plan. I then pasted that plan back to it, which it took as a request to do the assignments.

**What Claude did:**

- Picked TheSportsDB as the second API and Wikipedia's MediaWiki API as the first, using the 10 players from my group project.
- Wrote getting_culture.py with status checks, error handling, a 2.5 second delay and Rich output, saving 3 JSON files of item data.
- Debugging: plain 'Alexander Shevchenko' on Wikipedia is a disambiguation page, so the first run counted the wrong page. It added a disambiguation check and a title override.
- Checked the TheSportsDB docs (30 requests a minute free, 'crowd-sourced', v2 premium only) and the MediaWiki etiquette page, then wrote the comparison. It verified the Acker and Kreisberg and the Freelon citations on Crossref.

**What I need to know:** Claude wrote this, so I'm responsible for understanding and testing it before I submit it.
