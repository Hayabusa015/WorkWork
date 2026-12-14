"""Checks for image_prompts.py's --json list (SHULL-CHG-0188).

    python3 scripts/test_image_prompts.py
"""
import json, os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SPEC = os.path.join(REPO, "templates", "slide", "studio", "decks", "chem_u04_s04.2_ionic_bonding.json")


def run(*args):
    r = subprocess.run([sys.executable, os.path.join(HERE, "image_prompts.py"), SPEC, *args],
                       capture_output=True, text=True, cwd=REPO)
    assert r.returncode == 0, r.stderr
    return r.stdout


class Json(unittest.TestCase):
    def test_lists_every_missing_file_with_its_check(self):
        with tempfile.TemporaryDirectory() as d:
            out = json.loads(run("--pictures", d, "--json"))
        self.assertEqual(out["schema"], "shull.pictures/1")
        self.assertEqual((out["course"], out["section"]), ("chemistry", "4.2"))
        self.assertNotIn("Match this look", out["style"])
        self.assertIn("No text", out["style"])
        spec = json.load(open(SPEC))
        declared = [p["file"] for sl in spec["slides"] for k in ("picture", "background") if (p := sl.get(k))]
        self.assertEqual(sorted(p["file"] for p in out["pictures"]), sorted(declared))
        lattice = next(p for p in out["pictures"] if p["file"] == "salt-lattice.png")
        self.assertEqual(lattice["shape"], "16:9")
        self.assertIn("alternate", lattice["check"])
        opener = next(p for p in out["pictures"] if p["file"] == "ionic-opener.png")
        self.assertEqual(opener["shape"], "1:1")
        for p in out["pictures"]:
            self.assertIn(p["kind"], ("picture", "background"))
            self.assertTrue(p["subject"])

    def test_a_file_already_there_is_left_out(self):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "salt-lattice.png"), "wb").close()
            out = json.loads(run("--pictures", d, "--json"))
        self.assertNotIn("salt-lattice.png", [p["file"] for p in out["pictures"]])

    def test_json_is_ascii_so_windows_can_save_it(self):
        with tempfile.TemporaryDirectory() as d:
            text = run("--pictures", d, "--json")
        text.encode("ascii")  # raises if any character would need UTF-8

    def test_text_output_is_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            text = run("--pictures", d)
        self.assertIn("Paste once at the start of the ChatGPT chat:", text)
        self.assertIn("Match this look for every image I ask for: a cinematic", text)
        self.assertIn("Wide 16:9 landscape unless I say otherwise.", text)


if __name__ == "__main__":
    unittest.main()
