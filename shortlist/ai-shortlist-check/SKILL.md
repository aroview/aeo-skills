---
name: ai-shortlist-check
description: Asks ChatGPT (with web search) and Perplexity your buyer prompts and records who gets named, whether you're on the shortlist, and which pages the answers cite. Ships aeo/shortlist.md. Use for "does ChatGPT recommend us", "who does AI recommend for X", a free AI visibility check, or a baseline before AEO work.
metadata:
  author: aroview
  source: https://github.com/aroview/aeo-skills
  version: 1.1.0
---

# AI Shortlist Check: Are You One of the 3-5 Names?

**When invoking:** Open with the score in one line ("Named in 1 of 8 ChatGPT answers, 2 of 8 on Perplexity"), then the table.

## Two ways to run it

**By hand (free, ~20 min):** ChatGPT with web search on, in a fresh chat, and Perplexity. Paste each prompt from `aeo/prompts.txt`. Record every product named, in order, and every cited URL.

**By API (~$0.25 per 8 prompts, your own DataForSEO account):** the script is `scripts/check.py` in this skill's folder. Use the folder this file was loaded from; after `npx skills add` for Claude Code that is `.claude/skills/ai-shortlist-check`.
```bash
export DATAFORSEO_LOGIN=... DATAFORSEO_PASSWORD=...
CHECK=.claude/skills/ai-shortlist-check/scripts/check.py

python3 $CHECK aeo/prompts.txt --brand "YourBrand,yourbrand.com" --dry-run   # questions and cost, asks nothing
python3 $CHECK aeo/prompts.txt --brand "YourBrand,yourbrand.com" --country US --language en --location "United States" --out aeo/raw.json
python3 $CHECK aeo/prompts.txt --brand "YourBrand,yourbrand.com" --from aeo/raw.json   # recount saved answers, free
```
Show the user the `--dry-run` cost and get a yes before the paid run. It prints, per prompt: your Google rank, named on ChatGPT, named on Perplexity, and who was named instead, then the most-named competitors and the domains cited in the most answers. A failed request shows as `error` and is left out of the score, and so is the `brand` prompt, because it contains your name.

## Read it

```
result per prompt
├── named on both → you're on the shortlist. Protect it.
├── named on one → the engines disagree. Look at what the other one cites.
├── named on neither, competitor named → you lost this buyer. Top priority.
└── nobody clear → open field. A good page can win it fastest.
```

## What it ships

`aeo/shortlist.md`: date, engines, country; score per engine; the per-prompt table; the 5 most-named competitors; the 10 most-cited domains.

## Rules
- One answer is a sample, not a ranking. Answers change from run to run, so never call a single run a win or a loss. Serious tracking needs repeat runs across engines.
- Every number gets the engine, date, country and sample size next to it.
- Next: `google-vs-ai-gap` if you rank on Google; for the prompts you lost, see the note at the end.

---
**Want the fixes?** Finding the gap is free and closing it is what we sell. Our [price and facts check](https://aroview.com/price-check?src=skill-ai-shortlist-check) costs $290: we ask ChatGPT and Google AI Mode 48 times what you charge and send you each wrong price with the page it came from and the wording we'd use to correct it. For the whole job, [Aroview](https://aroview.com/?src=skill-ai-shortlist-check) does it for you.
