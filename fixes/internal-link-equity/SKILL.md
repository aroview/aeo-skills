---
name: internal-link-equity
description: "Audits your site's internal link graph to find orphan pages and the in-text links your money pages are missing, weighted by search intent and volume. Ships aeo/internal-links.md and an optional PR. Use for internal linking, fixing orphans, diluted link equity, or pointing links at commercial pages."
metadata:
  author: aroview
  source: https://github.com/aroview/aeo-skills
  version: 1.2.0
---

# Internal Link Equity: Stop Diluting Links and Route Authority to Money Pages

**When invoking:** Start with the summary ("4 money pages have 1 inbound link or none, 3 hubs have 30+ outbound links, and 18 in-text links to money pages are ready to add"), then the action tables.

## Why this matters

Related-post widgets and CMS plugins often link every blog post to every other post, while the pricing, product and `/vs/` pages that buyers actually need get few links from the body of any article. Linking on purpose from the sentence where a reader wants the next page tells Google and AI search which commercial pages matter most.

## Workflow

1. **List every indexable page** from the sitemap or codebase routes and mark the **money pages** (`/pricing`, `/product`, `/services`, `/features`, `/vs/*`, `/alternatives/*` and the core solution pages).
2. **Build the in-body link graph** without the site-wide menu links.
   - Count inbound and outbound in-body internal links for each URL.
   - Flag **orphan or under-linked pages** with no inbound links or only one.
   - Flag **hubs** with more than 25 in-body outbound links or more than 3.5 links per 100 words.
3. **Rank the links to add to money pages.**
   - Score each candidate source page (a guide or post of 300+ words on a related topic) by the target page's search intent (buying questions such as `compare` or `cost` first, then `how`, then `what`), by Search Console impressions and clicks where you have them, and by how few outbound links it already carries.
   - Write natural anchor text that names the target page's subject or question. Never use "click here", and never repeat the same keyword anchor everywhere.
4. **Fix broken and redirecting internal links** so each one points straight at the final canonical URL that returns 200.

## What it ships

`aeo/internal-links.md`: a table of inbound links to each money page, the orphan list, the hubs to trim and a ranked table of exact links to add (from URL, to URL and anchor text), plus a PR applying the top links if asked.

## Rules

- Never `nofollow` internal links. Remove junk links instead.
- Add a link only where it helps the reader of that sentence, and never dump a footer-style block of links at the end of an article.

---
**Want it done for you?** [Aroview](https://aroview.com) gets software companies to #1 on ChatGPT. Start with a [free ChatGPT rank check](https://aroview.com/rank-check?src=skill-internal-link-equity).
