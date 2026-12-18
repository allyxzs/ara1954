import json, os, re, sys, threading, unittest, urllib.request, urllib.error
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from menu_lab.core import analyze, demo
from menu_lab.grafico import grafico_svg
from menu_lab.web import PAGE
from menu_lab.server import Handler
from http.server import ThreadingHTTPServer

ROOT = os.path.join(os.path.dirname(__file__), "..")


class Core(unittest.TestCase):
    def test_demo_classes_cover_all_dishes(self):
        r = demo()
        self.assertEqual(sum(r["counts"].values()), 8)
        self.assertTrue(all(d["class"] in r["counts"] for d in r["dishes"]))
        self.assertTrue(all(d["action"] for d in r["dishes"]))

    def test_quadrant_logic(self):
        r = analyze({"dishes": [
            {"name": "Star", "price": 100, "cost": 20, "sold": 500},
            {"name": "Plow", "price": 30, "cost": 20, "sold": 500},
            {"name": "Puzzle", "price": 100, "cost": 20, "sold": 10},
            {"name": "Dog", "price": 30, "cost": 20, "sold": 10},
        ]})
        by = {d["name"]: d["class"] for d in r["dishes"]}
        self.assertEqual(by, {"Star": "star", "Plow": "plowhorse",
                              "Puzzle": "puzzle", "Dog": "dog"})

    def test_totals(self):
        r = demo()
        self.assertAlmostEqual(sum(d["revenue"] for d in r["dishes"]), r["total_revenue"], delta=0.1)
        self.assertAlmostEqual(sum(d["popularity_pct"] for d in r["dishes"]), 100, delta=0.1)
        self.assertEqual(r["dishes"][0]["contribution"],
                         max(d["contribution"] for d in r["dishes"]))

    def test_warnings_and_validation(self):
        r = analyze({"dishes": [
            {"name": "Loss", "price": 10, "cost": 15, "sold": 100},
            {"name": "Ok", "price": 50, "cost": 10, "sold": 100},
        ]})
        self.assertIn("negative_margin", r["warnings"])
        for bad in ({}, {"dishes": []}, {"dishes": [{"name": "x"}]},
                    {"dishes": [{"name": "a", "price": 0, "cost": 1, "sold": 1},
                                 {"name": "b", "price": 1, "cost": 1, "sold": 1}]}):
            with self.assertRaises(ValueError):
                analyze(bad)

    def test_grafico_deterministic_and_committed(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("STARS", grafico_svg())
        with open(os.path.join(ROOT, "assets", "grafico.svg"), encoding="utf-8") as f:
            self.assertEqual(f.read(), grafico_svg())


class Trilingual(unittest.TestCase):
    def test_same_i18n_keys(self):
        m = re.search(r"const I18N=(\{.*?\});", PAGE, re.S)
        i18n = json.loads(m.group(1))
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = [set(i18n[l]) for l in ("en", "pt", "es")]
        self.assertEqual(keys[0], keys[1])
        self.assertEqual(keys[0], keys[2])
        self.assertIn('data-lang="es"', PAGE)
        self.assertIn("localStorage", PAGE)
        self.assertIn('<html lang="en">', PAGE)

    def test_readmes_link_each_other(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, txt)


class Server(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def test_health_demo_post(self):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/health") as r:
            self.assertEqual(json.loads(r.read()),
                             {"ok": True, "agente": "ara1954", "porta": 19540})
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/api/demo") as r:
            self.assertEqual(len(json.loads(r.read())["dishes"]), 8)
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/analyze",
            data=json.dumps({"dishes": [
                {"name": "A", "price": 50, "cost": 10, "sold": 100},
                {"name": "B", "price": 20, "cost": 15, "sold": 5}]}).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.loads(r.read())["dishes"][0]["name"], "A")
        bad = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/analyze",
            data=b'{"dishes":[]}', headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as cm:
            urllib.request.urlopen(bad)
        self.assertEqual(cm.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
