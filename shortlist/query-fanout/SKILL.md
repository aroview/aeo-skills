---
name: query-fanout
description: "Expands your money keywords into the fan-out sub-queries ChatGPT Search, Google AI Mode and Perplexity run behind the scenes, maps gaps against your existing H2/H3s and GSC query spikes, and ships aeo/fanout-map.md plus a refresh checklist. Use for query fan-out, AI search sub-queries, SERP header mapping, or refreshing pages from GSC spikes."
metadata:
  author: aroview
  source: https://github.com/aroview/aeo-skills
  version: 1.2.0
---

# Query Fan-Out: Cover Every Sub-Query AI Runs Behind the Scenes

**When invoking:** Start with the coverage line ("12 of 48 fan-out sub-queries covered on existing pages; 36 gaps ready to layer into 5 money pages"), then the priority gap table.

## Why this works

ChatGPT Search and Google AI Mode rarely search the exact prompt a buyer types. They decompose one buying prompt into multiple sub-queries (pricing, small-team vs enterprise fit, integrations, alternatives, pitfalls). Pages that answer those fan-out facets in clear H2/H3 sections win recommendations for dozens of prompts beyond the head term.

## Workflow

1. **Pick 5–10 money keywords / buyer prompts** from `aeo/prompts.txt` (focus on `choose`, `compare`, and `cost` intents).
2. **Generate 7–15 fan-out sub-queries per seed** across six facets:
   - `segment` (e.g., "for 10-person agencies", "for regulated healthcare teams")
   - `cost` (pricing tiers, hidden fees, annual vs monthly)
   - `compare` (head-to-head criteria, feature matrices)
   - `alternative` ("affordable alternative to [category leader]")
   - `integration` (Slack, HubSpot, Stripe, native API workflows)
   - `problem` (migration pain, setup time, common pitfalls)
   Include any real `searchQueries` already observed in `aeo/raw.json` or Bing Webmaster Tools → AI Performance.
3. **Inspect live SERP format & headers** for the top 3–5 results per seed: note whether winners are guides, pricing pages, product pages, or comparisons, and list recurring H2/H3 topics.
4. **Map against the client's existing pages & GSC query spikes:**
   - Check existing titles, H1s, and H2/H3s in the repo or sitemap.
   - If a GSC export exists, pull queries at positions 4–30 with 20+ impressions that lack a dedicated heading.
5. **Layer into existing pages first:** Assign each uncovered fan-out sub-query to an existing money page as an H2/H3 section (answer-first, 40–80 words directly under the heading) before creating any new URL.

## Refresh loop

Re-run this skill weekly (or every 48–72 hours on high-velocity sites) after exporting new GSC queries or checking AI answers to layer newly emerging fan-out sub-queries into existing pages.

## What it ships

`aeo/fanout-map.md`: seed list, fan-out coverage score, uncovered sub-queries mapped to target URLs and exact H2/H3 headings to add, plus a PR updating the top 1–3 pages if asked.

## Rules

- Layer sub-queries into existing pages before spawning thin standalone pages.
- Never invent product features, integrations, or pricing to fill a fan-out heading; mark missing details `[NEEDS FACT]`.

---
**Want the fixes?** Finding the gap is free and closing it is what we sell. Our [price and facts check](https://aroview.com/price-check?src=skill-query-fanout) costs $290: we ask ChatGPT and Google AI Mode 48 times what you charge and send you each wrong price with the page it came from and the wording we'd use to correct it. For the whole job, [Aroview](https://aroview.com/?src=skill-query-fanout) does it for you.
