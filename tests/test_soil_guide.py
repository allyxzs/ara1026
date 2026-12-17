import json
import sys
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from soil_guide import core  # noqa: E402
from soil_guide.server import fazer_handler  # noqa: E402
from soil_guide.web import I18N, PAGINA  # noqa: E402

BASE = {"ph": 6.4, "texture": "loam", "moisture": "moderate",
        "drainage": "good", "crop": "vegetables"}


def rec(result, category):
    return next(r for r in result["trail"] if r["category"] == category)


class TestCore(unittest.TestCase):
    def test_lime_estimate_for_acid_clay_loam(self):
        r = core.guide({**BASE, "ph": 5.2, "texture": "clay_loam"})
        self.assertEqual(r["target_ph"], 6.5)
        self.assertEqual(r["lime_estimate_t_ha"], 2.6)  # 1.3 x 2.0
        self.assertEqual(r["lime_range_t_ha"], [1.8, 3.4])
        self.assertEqual(rec(r, "correction")["action"], "apply_lime")
        self.assertEqual(rec(r, "correction")["priority"], "high")
        self.assertIn("soil analysis", rec(r, "correction")["reason"])

    def test_sand_needs_less_lime_than_clay(self):
        sand = core.guide({**BASE, "ph": 5.5, "texture": "sand"})
        clay = core.guide({**BASE, "ph": 5.5, "texture": "clay"})
        self.assertLess(sand["lime_estimate_t_ha"], clay["lime_estimate_t_ha"])

    def test_ph_in_zone_no_lime(self):
        r = core.guide(BASE)
        self.assertIsNone(r["lime_estimate_t_ha"])
        self.assertEqual(rec(r, "correction")["action"], "maintain_ph")
        self.assertEqual(r["verdict"], "ready")

    def test_alkaline_reduces_inputs(self):
        r = core.guide({**BASE, "ph": 7.8})
        self.assertEqual(rec(r, "correction")["action"], "reduce_alkalinity")
        self.assertIsNone(r["lime_estimate_t_ha"])

    def test_saturated_waits_and_ranks_first(self):
        r = core.guide({**BASE, "moisture": "saturated", "drainage": "poor"})
        self.assertEqual(r["verdict"], "wait")
        self.assertEqual(r["recommendations"][0]["category"], "planting")
        self.assertEqual(rec(r, "drainage")["action"], "improve_drainage")

    def test_dry_sandy_cover_and_planting(self):
        r = core.guide({**BASE, "texture": "sand", "moisture": "dry",
                        "drainage": "excessive"})
        self.assertEqual(rec(r, "cover")["action"], "cover_dry_sandy")
        self.assertEqual(rec(r, "planting")["action"], "plant_after_rain")
        self.assertEqual(rec(r, "drainage")["action"], "slow_water_loss")

    def test_trail_has_four_steps_in_order(self):
        r = core.guide(BASE)
        self.assertEqual([x["category"] for x in r["trail"]],
                         ["correction", "cover", "planting", "drainage"])
        scores = [x["score"] for x in r["recommendations"]]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_readiness_bounds_and_order(self):
        good = core.guide(BASE)["readiness"]
        bad = core.guide({**BASE, "ph": 4.5, "moisture": "saturated",
                          "drainage": "poor", "texture": "clay"})["readiness"]
        self.assertTrue(5 <= bad < good <= 98)

    def test_validation_errors(self):
        for bad in ({**BASE, "ph": 15}, {**BASE, "ph": "x"},
                    {**BASE, "texture": "rock"}, {**BASE, "moisture": ""},
                    {**BASE, "drainage": "magic"}, {**BASE, "crop": "rice2"},
                    "not-a-dict"):
            with self.assertRaises(core.ErroSolo):
                core.guide(bad)

    def test_portuguese_aliases(self):
        r = core.guide({"ph": 5.0, "texture": "argila", "moisture": "úmido",
                        "drainage": "ruim", "crop": "milho"}, lang="pt")
        self.assertEqual(r["input"]["texture"], "clay")
        self.assertEqual(r["input"]["crop"], "corn")
        self.assertIn("calcário", rec(r, "correction")["title"])

    def test_three_languages_localise(self):
        titles = {lang: rec(core.guide(core.DEMO_FIELD, lang=lang),
                            "correction")["title"] for lang in core.LANGS}
        self.assertEqual(len(set(titles.values())), 3)
        for lang in core.LANGS:
            self.assertTrue(core.guide(core.DEMO_FIELD, lang=lang)["disclaimer"])

    def test_demo_deterministic_fixed_date(self):
        self.assertEqual(core.demo(), core.demo())
        self.assertEqual(core.demo()["date"], "2026-12-17")
        self.assertTrue(core.demo()["demo"])

    def test_grafico_deterministic_svg(self):
        svg = core.grafico_svg()
        self.assertEqual(svg, core.grafico_svg())
        self.assertTrue(svg.startswith("<svg"))
        self.assertIn("correction", svg)
        on_disk = (ROOT / "assets" / "grafico.svg").read_text(encoding="utf-8")
        self.assertEqual(svg, on_disk)


class TestApiETrilingue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), fazer_handler())
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode("utf-8")

    def test_health_exact(self):
        status, body = self.get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body),
                         {"ok": True, "agente": "ara1026", "porta": 10260})

    def test_demo_endpoint_and_lang(self):
        _, body = self.get("/api/demo?lang=es")
        data = json.loads(body)
        self.assertEqual(data["lang"], "es")
        self.assertEqual(len(data["recommendations"]), 4)

    def test_guide_endpoint(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/guide",
            data=json.dumps({**BASE, "ph": 5.2, "lang": "pt"}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            data = json.loads(r.read().decode("utf-8"))
        self.assertEqual(data["lang"], "pt")
        self.assertIsNotNone(data["lime_estimate_t_ha"])

    def test_guide_endpoint_rejects_bad_input(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/guide",
            data=json.dumps({"ph": 99}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req)
        self.assertEqual(ctx.exception.code, 400)

    def test_page_trilingual_selector(self):
        status, page = self.get("/")
        self.assertEqual(status, 200)
        for marker in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "localStorage", "ara1026-lang", "documentElement.lang",
                       "Soil Guide", "Guia de Solo", "Guía de Suelo"):
            self.assertIn(marker, page)
        self.assertIn('lang="en"', page)  # English is the default document lang

    def test_i18n_same_keys_all_languages(self):
        key_sets = {lang: set(I18N[lang]) for lang in ("en", "pt", "es")}
        self.assertEqual(key_sets["en"], key_sets["pt"])
        self.assertEqual(key_sets["en"], key_sets["es"])
        self.assertGreater(len(key_sets["en"]), 30)
        for lang in I18N:
            self.assertTrue(all(I18N[lang].values()))

    def test_readmes_exist_and_link_each_other(self):
        names = ["README.md", "README.pt-BR.md", "README.es.md"]
        for name in names:
            text = (ROOT / name).read_text(encoding="utf-8")
            for other in names:
                if other != name:
                    self.assertIn(other, text, f"{name} should link {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:10260", text)


if __name__ == "__main__":
    unittest.main()
