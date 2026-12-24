"""Run: python3 -m unittest discover tests   (no network, no paid calls)"""
import contextlib, importlib.util, io, pathlib, re, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check", ROOT / "shortlist/ai-shortlist-check/scripts/check.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def msg(text, *urls, kind="message"):
    return {"type": kind, "sections": [{"text": text, "annotations": [{"url": u} for u in urls]}]}


def res(*items):
    return {"result": {"items": list(items)}, "cost": 0.01}


class Skills(unittest.TestCase):
    def test_descriptions_are_valid_yaml(self):
        """`npx skills add` silently skips a skill whose unquoted description contains ': '."""
        files = sorted(ROOT.glob("*/*/SKILL.md"))
        self.assertEqual(len(files), 14)
        for f in files:
            head = f.read_text().split("---")[1]
            name = re.search(r"^name: (.+)$", head, re.M).group(1)
            desc = re.search(r"^description: (.+)$", head, re.M).group(1)
            self.assertEqual(name, f.parent.name)
            self.assertTrue(desc.startswith('"') and desc.endswith('"') or ": " not in desc, f)
            self.assertLessEqual(len(desc), 1024)

    def test_readme_links_exist(self):
        for link in re.findall(r"\]\(((?:shortlist|fixes|tracking)/[^)]+)\)", (ROOT / "README.md").read_text()):
            self.assertTrue((ROOT / link).exists(), link)


class Check(unittest.TestCase):
    def out(self, qs, raw, terms=("acme", "acme.com")):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            check.report(qs, raw, list(terms))
        return buf.getvalue()

    def test_failed_request_is_not_counted_as_absent(self):
        raw = {"q": {"google": {"error": "down"}, "chatgpt": res(msg("**Acme** is good")), "perplexity": {"error": "no credit"}}}
        o = self.out([("choose", "q")], raw)
        self.assertIn("ChatGPT 1/1, Perplexity 0/0", o)
        self.assertIn("perplexity: no credit", o)

    def test_reasoning_notes_do_not_count(self):
        raw = {"q": {"google": res(), "chatgpt": res(msg("maybe Acme", kind="reasoning"), msg("**Other** wins")), "perplexity": res(msg("**Other**"))}}
        self.assertIn("ChatGPT 0/1", self.out([("choose", "q")], raw))

    def test_brand_question_is_left_out_of_the_score(self):
        r = res(msg("Acme is fine"))
        self.assertIn("ChatGPT 0/0", self.out([("brand", "is Acme good")], {"is Acme good": {"google": res(), "chatgpt": r, "perplexity": r}}))

    def test_google_rank_reads_the_breadcrumb_behind_a_redirect(self):
        g = {"result": {"items": [{"type": "organic", "rank_group": 3, "url": "https://google.com/goto?url=x", "breadcrumb": "https://acme.com \u203a tools"}]}}
        r = res(msg("**Other**"))
        self.assertRegex(self.out([("choose", "q")], {"q": {"google": g, "chatgpt": r, "perplexity": r}}), r"q +3 ")

    def test_matching(self):
        self.assertTrue(check.on_domain("blog.acme.com", "acme.com"))
        self.assertFalse(check.on_domain("notacme.com", "acme.com"))
        self.assertFalse(check.mentions("acmeology and https://x.com/acme", ["acme"]))
        self.assertTrue(check.mentions("Try **Acme**.", ["acme"]))


if __name__ == "__main__":
    unittest.main()
