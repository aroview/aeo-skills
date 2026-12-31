---
name: ai-brand-description
description: Asks ChatGPT and Perplexity how they describe your company and your top competitors, then flags wrong, vague or outdated facts. Ships aeo/brand-description.md. Use when AI gets a company's category, pricing or audience wrong, or before rewriting positioning.
metadata:
  author: aroview
  source: https://github.com/aroview/aeo-skills
  version: 1.1.0
---

# AI Brand Description: What Does ChatGPT Think You Are?

AI can't recommend what it can't classify. If ChatGPT thinks you're "a marketing platform" when you sell client reporting for agencies, you lose every "best reporting tool for agencies" prompt.

**When invoking:** Open with the biggest mismatch ("ChatGPT calls you an analytics platform for enterprises. Your site says reporting for small agencies.").

## Procedure
1. Ask both engines: "What is <brand>?", "Who is <brand> for?", "How much does <brand> cost?", "<brand> vs <top competitor>".
2. Compare each answer with your own homepage and pricing page. Mark each fact: correct, vague, wrong, missing.
3. For every wrong fact, find the cited page that states it (an old review, a directory, your own old page).
4. Do the same for your top 2 competitors: see what they're known for that you're not.

## What it ships
`aeo/brand-description.md`: a table of fact | your site | ChatGPT | Perplexity | source of the wrong version. Then correct each wrong fact on the page it came from.

---
**Want the fixes?** Finding the gap is free and closing it is what we sell. Our [price and facts check](https://aroview.com/price-check?src=skill-ai-brand-description) costs $290: we ask ChatGPT and Google AI Mode 48 times what you charge and send you each wrong price with the page it came from and the wording we'd use to correct it. For the whole job, [Aroview](https://aroview.com/?src=skill-ai-brand-description) does it for you.
