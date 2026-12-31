---
name: content-pruning-cwv
description: "Audits your site for thin pages, keyword cannibalization, Core Web Vitals problems and link-magnet opportunities using Search Console data and crawl metrics. Ships aeo/prune-and-cwv.md. Use for content pruning, traffic dips, cannibalization merges, Core Web Vitals, or planning a free tool."
metadata:
  author: aroview
  source: https://github.com/aroview/aeo-skills
  version: 1.2.0
---

# Content Pruning, Core Web Vitals & Link Magnets

**When invoking:** Lead with the bucket counts ("Keep: 42 · Improve: 18 · Merge (cannibalized): 6 · Noindex: 9 · Review for 410: 5") and the homepage's mobile and desktop Core Web Vitals, then the cleanup plan in priority order.

## Why this matters

Google's [spam policies](https://developers.google.com/search/docs/essentials/spam-policies#scaled-content) treat pages made at scale mainly to rank as scaled content abuse, and a site full of thin pages gives Google and AI search less reason to read the good ones. A smaller site of deeper pages that load fast usually serves buyers better than a long tail of near-empty posts, and one useful free tool can earn links that a hundred thin pages won't.

## Workflow

1. **Bucket every URL** from your sitemap or codebase routes against a Google Search Console export (`Pages.csv` and `Queries.csv`). Without that export you can't tell a thin page from a page nobody has measured, so stop and get it first.
   - **Keep:** pages with clicks or a top-3 ranking, plus every page that earns leads or trust (pricing, demo, contact, about, tools, legal), which you judge by enquiries rather than search clicks.
   - **Improve:** pages at positions 4 to 30, or with high impressions and under 1% click-through. Refresh them with an answer-first opening and sections for the related questions buyers ask.
   - **Merge (301):** two or more URLs after the same intent. Move the best facts into the stronger URL, redirect the weaker one to it and update internal links.
   - **Noindex:** utility and archive pages (`/tag/`, `/author/`, `/page/N/`, `?s=`, attachment pages). Add `<meta name="robots" content="noindex, follow">` and drop them from the sitemap, but don't block them in `robots.txt`, or Google never sees the noindex.
   - **Review for 410:** pages with zero clicks, fewer than 15 impressions, under 350 words, no ranking in the top 30 and no backlinks.
2. **Check Core Web Vitals on mobile and desktop.** Measure LCP (under 2.5s), CLS (under 0.1) and INP (under 200ms) on the homepage and the main commercial page with PageSpeed Insights or Lighthouse, and name what slows each one down, such as a render-blocking script or an oversized hero image.
3. **Propose one or two link magnets.** Pick a free calculator or template that fits the buyer's path and gives something back, such as a qualified lead or an email, never a gimmick with no return.

## What it ships

`aeo/prune-and-cwv.md`: the URL bucket tables with the exact action for each (redirect target, noindex list, refresh list), Core Web Vitals figures with the code fixes they need, and a short spec for each proposed free tool.

## Rules

- Never suggest a 410 for a page that ranks or has backlinks. Redirect it to the closest relevant page instead.
- Never suggest removing anything when no Search Console data has been imported, because every page then reads as zero clicks.
- Check backlinks and the page's search history in Search Console, Semrush or Ahrefs before deleting or noindexing any URL.
- Never publish redirects or deletions to production without the user's approval.

---
**Want it done for you?** [Aroview](https://aroview.com) gets software companies to #1 on ChatGPT. Start with a [free ChatGPT rank check](https://aroview.com/rank-check?src=skill-content-pruning-cwv).
