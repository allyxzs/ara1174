
import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from plano_acessivel.core import DEMO, build_plan, result_for, MAX_WEEKLY_GROWTH
from plano_acessivel.cli import grafico_svg
from plano_acessivel.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestPlan(unittest.TestCase):
    def test_demo_reaches_target(self):
        p = build_plan(**DEMO)
        self.assertEqual(p["reached_pct"], 100)
        self.assertFalse(p["capped"])
        self.assertEqual(len(p["levels"]), 10)
        self.assertLessEqual(p["weekly_growth_pct"], MAX_WEEKLY_GROWTH * 100)
    def test_growth_cap_protects(self):
        p = build_plan(goal="x", weeks=2, start_level=10, target_level=100,
                       sessions_per_week=3, unit="minutes")
        self.assertTrue(p["capped"]); self.assertLess(p["reached_pct"], 100)
        self.assertAlmostEqual(p["weekly_growth_pct"], 12.0)
    def test_levels_monotonic_and_milestones(self):
        p = build_plan(**DEMO)
        levels = [lv["level"] for lv in p["levels"]]
        self.assertEqual(levels, sorted(levels))
        self.assertTrue(p["levels"][3]["milestone"] and p["levels"][-1]["milestone"])
    def test_result_trilingual(self):
        self.assertIn("gradual", result_for(DEMO, "en")["headline"])
        self.assertIn("plano gradual", result_for(DEMO, "pt")["headline"])
        self.assertIn("plan gradual", result_for(DEMO, "es")["headline"])
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())

class TestI18n(unittest.TestCase):
    def test_selector_localstorage_default_en(self):
        self.assertIn("localStorage.getItem('ara1174-lang')||'en'", PAGE)
        for lang in ("en", "pt", "es"):
            self.assertIn('data-lang="%s"' % lang, PAGE)
    def test_dictionary_key_parity(self):
        m = re.search(r"const I18N=(\{.*?\});\nlet lang=", PAGE, re.S)
        self.assertIsNotNone(m)
        d = json.loads(m.group(1))
        self.assertEqual(sorted(d["en"]), sorted(d["pt"]))
        self.assertEqual(sorted(d["en"]), sorted(d["es"]))
    def test_readmes_exist_and_link(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                s = fh.read()
            self.assertIn("README.pt-BR.md", s); self.assertIn("README.es.md", s)
            self.assertIn("assets/demo.gif", s)

if __name__ == "__main__":
    unittest.main()
