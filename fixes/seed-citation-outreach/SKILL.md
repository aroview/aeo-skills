---
name: seed-citation-outreach
description: "Filters AI-cited third-party listicles by >=20% fan-out coverage and domain quality (traffic, DR, outbound links), finds contact emails or forms, and drafts page-specific editorial outreach pitches for human approval. Ships aeo/seed-outreach.md. Use for AI citation outreach, getting added to third-party listicles, or link-gap pitches."
metadata:
  author: aroview
  source: https://github.com/aroview/aeo-skills
  version: 1.2.0
---

# Seed-Citation Outreach: Win the Listicles AI Already Trusts

**When invoking:** Lead with the count ("6 third-party listicles appear in >=20% of your fan-out answers, name competitors, and leave you out"), then the qualified target table and draft pitches.

## Why this works

AI search engines build shortlists heavily from recurring third-party listicles ("Top 10 X for Y") and comparison guides. Pitching a site that appears in 1 of 50 answers wastes effort; pitching domains cited across **>=20% of your fan-out queries** multiplies visibility across dozens of commercial prompts at once.

## Workflow

1. **Collect all cited third-party URLs** from `aeo/shortlist.md`, `aeo/raw.json`, or a fan-out check across your commercial prompts. Exclude your own domain and direct competitor homepages.
2. **Apply the seed-citation quality filter:**
   - **Coverage:** Cited on **>=20%** of tested buyer/fan-out queries (or top 10 by coverage if running a small sample).
   - **Format:** Prioritize `list-or-comparison` pages ("best", "top", "alternatives", "vs") that already name 1+ tracked competitors and omit you.
   - **Hygiene:** Check domain relevance, real traffic (if Ahrefs/Semrush/DataForSEO is connected), and outbound link count (flag link farms with bloated OBLs).
3. **Find the right contact:** Inspect the article byline, `/contact`, or `/about` page for an editorial email or contact form URL.
4. **Draft a page-specific pitch** for each target:
   - Reference the exact listicle URL and 2–3 competitors it already covers.
   - Give the editor everything needed to add you in 2 minutes: plain one-line "best for" positioning, verified pricing, key differentiator, and a link to your pricing/product page.
   - Include a tracking table with columns for `Domain`, `Coverage %`, `OBLs`, `Contact`, `Placement Type (editorial/sponsored)`, `Cost`, and `Status`.

## What it ships

`aeo/seed-outreach.md`: qualified seed-citation table, contact details, and ready-to-review editorial email drafts.

## Rules

- **Never auto-send emails or submit contact forms** without the user's explicit go-ahead for each send.
- Never invent product claims, pricing, or fake reviews in outreach pitches.
- After a placement goes live, verify it is indexed and re-check the target prompts on the next run.

---
**Want it done for you?** [Aroview](https://aroview.com) gets software companies to #1 on ChatGPT. Start with a [free ChatGPT rank check](https://aroview.com/rank-check?src=skill-seed-citation-outreach).
