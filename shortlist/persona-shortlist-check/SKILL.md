---
name: persona-shortlist-check
description: "Tests how AI recommendations change across buyer segments (industry, budget, team size, stack) compared with a neutral Temporary Chat, and reports product Recommended % separately from source Cited %. Ships aeo/persona-shortlist.md. Use when measuring ChatGPT personalization or when you need recommendations kept apart from citations."
metadata:
  author: aroview
  source: https://github.com/aroview/aeo-skills
  version: 1.2.0
---

# Persona Shortlist Check: Neutral vs Segmented AI Answers

**When invoking:** Open with both numbers kept apart ("Neutral: recommended 1/8 (13%), cited 3/8 (38%). SMB segment: recommended 4/8 (50%). Enterprise: 0/8 (0%)"), then the segment comparison table.

## Why this matters

Being linked as a source is a different result from being named on the buyer's shortlist, so track **Recommended %** (the product is named as an option) apart from **Cited %** (your domain appears among the sources), because a site can be cited often and still never be recommended.

ChatGPT can draw on a user's memory and custom instructions when it answers, so two buyers asking the same question may see different shortlists. Running the questions in a Temporary Chat, which doesn't use memory, gives you a neutral baseline to compare the segments against.

A single generic "best X" page rarely wins every kind of buyer. Splitting the check by the buyer's situation shows which segments you already win and which competitor takes each of the others.

## Workflow

1. **Define 3 to 5 real buyer segments** from the product's actual customers, for example `10-person agency, $200/mo budget, HubSpot + Slack` or `500-person enterprise, SOC 2 required`.
2. **Run the neutral baseline first** with `aeo/prompts.txt` in a Temporary Chat, or through the API with no persona context, and record `Recommended` (yes or no, with rank) and `Cited` (yes or no, with URL) in separate columns.
3. **Run the same prompts again with each segment's context put in front**, keeping the brand name out of the prompt. An example prefix: *"Context: I run a 12-person B2B SaaS marketing team in the US with a $300/month budget using HubSpot and Slack."*
4. **For each segment, record** who leads the shortlist, which third-party articles are cited and whether the product's own site has a page written for that kind of buyer.

## What it ships

`aeo/persona-shortlist.md`: a table of Recommended % and Cited % for the neutral run and each segment, with the leading competitor and most-cited articles for each one. It ends with the segment pages or "best for" lines worth adding.

## Rules

- Never blend citations and recommendations into one headline figure, and always show both.
- Never put the brand name in the prompt or the persona context.
- One run is a sample, so confirm a shift across repeat runs on separate days before calling it a win.

---
**Want the fixes?** Finding the gap is free and closing it is what we sell. Our [price and facts check](https://aroview.com/price-check?src=skill-persona-shortlist-check) costs $290: we ask ChatGPT and Google AI Mode 48 times what you charge and send you each wrong price with the page it came from and the wording we'd use to correct it. For the whole job, [Aroview](https://aroview.com/?src=skill-persona-shortlist-check) does it for you.
