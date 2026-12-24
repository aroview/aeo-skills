#!/usr/bin/env python3
"""AEO check: ask ChatGPT (web search), Perplexity and Google the same buyer questions via DataForSEO.

Usage:
  export DATAFORSEO_LOGIN=... DATAFORSEO_PASSWORD=...
  python3 check.py aeo/prompts.txt --brand "Acme,acme.com" --dry-run          # what it would ask, free
  python3 check.py aeo/prompts.txt --brand "Acme,acme.com" --out aeo/raw.json # the paid check
  python3 check.py aeo/prompts.txt --brand "Acme,acme.com" --from aeo/raw.json # recount saved answers, free

prompts.txt: one question per line, optional "type|" prefix (choose|compare|cost|brand).
Cost: roughly $0.03 per question for all three engines (DataForSEO list prices, Dec 2026).
"""
import argparse, base64, collections, json, os, pathlib, re, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

API = "https://api.dataforseo.com/v3/"
COST_PER_QUESTION = 0.03
ENGINES = ("chatgpt", "perplexity")


def call(auth, path, task):
    """One request. A failure comes back as {"error": ...} so it is never counted as "not named"."""
    req = urllib.request.Request(API + path, data=json.dumps([task]).encode(),
                                 headers={"Authorization": "Basic " + auth, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            t = json.load(r)["tasks"][0]
    except urllib.error.HTTPError as e:
        hint = {401: "wrong DataForSEO login or password", 402: "the DataForSEO account has no credit"}.get(e.code, e.reason)
        return {"error": f"HTTP {e.code}: {hint}", "cost": 0}
    except (OSError, ValueError, KeyError, IndexError, TypeError) as e:
        return {"error": f"{type(e).__name__}: {e}", "cost": 0}
    if t.get("status_code") != 20000 or not t.get("result"):
        return {"error": t.get("status_message") or "empty result", "cost": t.get("cost") or 0}
    return {"result": t["result"][0], "cost": t.get("cost") or 0}


def answer(res):
    """The text the reader sees and the links it cites. The model's own reasoning notes are left out."""
    text, urls = [], []
    for it in (res.get("result") or {}).get("items") or []:
        if it.get("type") == "reasoning":
            continue
        for sec in it.get("sections") or []:
            text.append(sec.get("text") or "")
            urls += [a.get("url") for a in sec.get("annotations") or [] if a.get("url")]
    text = "\n".join(text)
    urls += re.findall(r"https?://[^\s)\]]+", text)
    return text, list(dict.fromkeys(urls))


def named(text):
    skip = r"\b(best|why|price|cost|pros|cons|note|tip|option|summary|bottom line|quick|considering|searching|for most|rule of thumb)\b"
    out = []
    for b in re.findall(r"\*\*([^*\n]{2,40})\*\*", text):
        b = b.strip(" .:")
        if not re.search(skip, b, re.I) and b not in out:
            out.append(b)
    return out


def host(u):
    h = re.sub(r"^https?://", "", u or "").split("/")[0].lower()
    return h[4:] if h.startswith("www.") else h


def on_domain(h, domain):
    """acme.com and blog.acme.com, but not notacme.com."""
    return bool(domain) and (h == domain or h.endswith("." + domain))


def mentions(text, terms):
    """Whole words only, and addresses don't count, so "Acme" isn't found in "acmeology" or in a link."""
    prose = re.sub(r"https?://[^\s)\]]+", " ", text)
    return any(re.search(r"(?<![\w.-])" + re.escape(t) + r"(?![\w-])", prose, re.I) for t in terms)


def questions(path):
    """[(type, question)]; the type is "" when a line has no prefix."""
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#"):
            kind, sep, q = line.partition("|")
            out.append((kind.strip().lower(), q.strip()) if sep else ("", line))
    return out


def ask(qs, a, auth):
    sysmsg = f"Answer directly in locale {a.language}-{a.country}."
    llm = {"web_search_country_iso_code": a.country, "system_message": sysmsg, "max_output_tokens": 2048}
    jobs = []
    for _, q in qs:
        jobs.append((q, "google", "serp/google/organic/live/advanced", {"keyword": q, "location_name": a.location, "language_code": a.language, "depth": 20}))
        jobs.append((q, "chatgpt", "ai_optimization/chat_gpt/llm_responses/live", {"user_prompt": q, "model_name": "gpt-6-luna", "web_search": True, **llm}))
        jobs.append((q, "perplexity", "ai_optimization/perplexity/llm_responses/live", {"user_prompt": q, "model_name": "sonar", **llm}))
    raw = collections.defaultdict(dict)
    with ThreadPoolExecutor(6) as ex:
        for (q, eng, _, _), res in zip(jobs, ex.map(lambda j: call(auth, j[2], j[3]), jobs)):
            raw[q][eng] = res
    return raw


def report(qs, raw, terms):
    domain = next((t for t in terms if "." in t), None)
    hits, answered = collections.Counter(), collections.Counter()
    winners, cited, errors = collections.Counter(), collections.Counter(), []
    print(f"{'question':55} {'Google':>6} {'ChatGPT':>8} {'Perplx':>7}  named instead")
    for kind, q in qs:
        g = raw.get(q, {}).get("google") or {"error": "not in the saved file"}
        if g.get("error"):
            rank = "error"
            errors.append(f"google: {g['error']}")
        else:
            # The breadcrumb first: `url` is often a google.com/goto redirect that hides the real site.
            rank = next((it.get("rank_group") for it in g["result"].get("items") or [] if it.get("type") == "organic"
                         and on_domain(host((it.get("breadcrumb") or it.get("url") or "").split(" ")[0]), domain)), None) or "-"
        row, others = {}, []
        for eng in ENGINES:
            res = raw.get(q, {}).get(eng) or {"error": "not in the saved file"}
            text, urls = answer(res)
            if res.get("error") or not text.strip():
                row[eng] = "error"
                errors.append(f"{eng}: {res.get('error') or 'empty answer'}")
                continue
            hit = mentions(text, terms) or any(on_domain(host(u), domain) for u in urls)
            row[eng] = "yes" if hit else "-"
            if kind != "brand":  # a question that contains your name says nothing about being on the shortlist
                hits[eng] += hit
                answered[eng] += 1
            for n in named(text):
                if not mentions(n, terms):
                    winners[n] += 1
                    others.append(n)
            for h in {host(u) for u in urls}:
                cited[h] += 1
        print(f"{q[:55]:55} {rank!s:>6} {row['chatgpt']:>8} {row['perplexity']:>7}  {', '.join(dict.fromkeys(others))[:70]}")
    print(f"\nNamed: ChatGPT {hits['chatgpt']}/{answered['chatgpt']}, Perplexity {hits['perplexity']}/{answered['perplexity']}"
          "  (one run each: a sample, not a ranking)")
    if any(kind == "brand" for kind, _ in qs):
        print("Brand questions are in the table and left out of the score.")
    print("Named most instead:", ", ".join(f"{k} ({v})" for k, v in winners.most_common(8)) or "nobody picked out")
    print("Domains cited in the most answers:", ", ".join(f"{k} ({v})" for k, v in cited.most_common(10)) or "none")
    if errors:
        print(f"{len(errors)} request(s) failed and are left out of the score:")
        for e, n in collections.Counter(errors).most_common():
            print(f"  {n} x {e}")
    return sum(answered.values()) + sum(1 for k, _ in qs if k == "brand")


def main():
    ap = argparse.ArgumentParser(description="Ask ChatGPT, Perplexity and Google your buyer questions through DataForSEO.")
    ap.add_argument("questions")
    ap.add_argument("--brand", required=True, help="comma-separated names and domain, e.g. 'Acme,Acme App,acme.com'")
    ap.add_argument("--country", default="US")
    ap.add_argument("--language", default="en")
    ap.add_argument("--location", default="United States", help="Google location name")
    ap.add_argument("--out", default="aeo/raw.json", help="where the raw answers are saved")
    ap.add_argument("--from", dest="saved", help="recount a saved --out file instead of asking again (free)")
    ap.add_argument("--dry-run", action="store_true", help="list the questions and the expected cost, ask nothing")
    a = ap.parse_args()
    qs = questions(a.questions)
    if not qs:
        sys.exit(f"No questions in {a.questions}")
    terms = [re.sub(r"^(https?://)?(www\.)?", "", t.strip().lower()).rstrip("/") for t in a.brand.split(",") if t.strip()]
    if a.dry_run:
        print("\n".join(q for _, q in qs))
        print(f"\n{len(qs)} questions x 3 engines, about ${len(qs) * COST_PER_QUESTION:.2f}. Nothing was asked.")
        return
    if a.saved:
        report(qs, json.load(open(a.saved, encoding="utf-8")), terms)
        return
    try:
        auth = base64.b64encode(f"{os.environ['DATAFORSEO_LOGIN']}:{os.environ['DATAFORSEO_PASSWORD']}".encode()).decode()
    except KeyError:
        sys.exit("Set DATAFORSEO_LOGIN and DATAFORSEO_PASSWORD, or run the check by hand (see SKILL.md).")
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)  # before the paid calls, so a bad path can't lose them
    with open(out, "a", encoding="utf-8"):
        pass
    raw = ask(qs, a, auth)
    out.write_text(json.dumps(raw, indent=1), encoding="utf-8")
    got = report(qs, raw, terms)
    print(f"Cost: ${sum(r.get('cost', 0) for v in raw.values() for r in v.values()):.2f}. Raw answers: {out}")
    if not got:
        sys.exit("No AI engine answered, so there is no result.")


if __name__ == "__main__":
    main()
