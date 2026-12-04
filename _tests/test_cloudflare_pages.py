"""Cloudflare Pages direct-upload deploy: workflow, _headers, _config include, build checker.

Run: python _tests/test_cloudflare_pages.py
"""
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import unittest

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WF = os.path.join(REPO, ".github", "workflows", "cloudflare-pages.yml")
HEADERS = os.path.join(REPO, "_headers")
CONFIG = os.path.join(REPO, "_config.yml")
CHECKER = os.path.join(REPO, "_tests", "check_site_build.py")

REQUIRED = ["index.html", "404.html", "ads.txt", "app-ads.txt",
            "privacy/customs-calc/index.html", "sitemap.xml", "feed.xml", "_headers"]


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def load_checker():
    spec = importlib.util.spec_from_file_location("check_site_build", CHECKER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_site(root):
    for rel in REQUIRED:
        p = os.path.join(root, *rel.split("/"))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            if rel == "index.html":
                f.write('<script data-goatcounter="https://x.goatcounter.com/count"></script>')
            else:
                f.write("x")


class WorkflowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = read(WF)

    def test_triggers(self):
        self.assertRegex(self.t, r"push:\s*\n\s+branches:\s*\[\s*main\s*\]")
        self.assertIn("workflow_dispatch", self.t)

    def test_concurrency_permissions(self):
        self.assertRegex(self.t, r"concurrency:[\s\S]*cloudflare-pages")
        self.assertRegex(self.t, r"cancel-in-progress:\s*true")
        self.assertRegex(self.t, r"permissions:\s*\n\s+contents:\s*read")
        self.assertNotRegex(self.t, r"contents:\s*write")

    def test_build_steps_in_order(self):
        keys = ["actions/checkout", "ruby/setup-ruby@v1", "bundle install",
                "JEKYLL_ENV=production bundle exec jekyll build",
                "python3 _tests/check_site_build.py _site",
                "cloudflare/wrangler-action@v3"]
        pos = [self.t.find(k) for k in keys]
        for k, p in zip(keys, pos):
            self.assertGreaterEqual(p, 0, k)
        self.assertEqual(pos, sorted(pos))
        self.assertRegex(self.t, r"ruby-version:\s*['\"]?3\.3")
        self.assertIn("JEKYLL_GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}", self.t)

    def test_skip_without_secret(self):
        self.assertIn("HAS_CF: ${{ secrets.CLOUDFLARE_API_TOKEN != '' }}", self.t)
        self.assertIn("::warning::", self.t)
        self.assertRegex(self.t, r"if:.*HAS_CF\s*==\s*'true'")
        self.assertRegex(self.t, r"if:.*HAS_CF\s*!=\s*'true'")

    def test_wrangler_deploy(self):
        self.assertIn("apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}", self.t)
        self.assertIn("accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}", self.t)
        self.assertIn("preCommands", self.t)
        self.assertIn("wrangler pages project list | grep -q moonkimvision || "
                      "wrangler pages project create moonkimvision --production-branch=main", self.t)
        self.assertIn("pages deploy _site --project-name=moonkimvision --branch=main", self.t)

    def test_no_token_literal(self):
        # tokens only via secrets
        for m in re.finditer(r"(apiToken|accountId):\s*(.+)", self.t):
            self.assertTrue(m.group(2).strip().startswith("${{ secrets."), m.group(0))


class HeadersConfigTest(unittest.TestCase):
    def test_headers_noindex(self):
        t = read(HEADERS)
        for host in ("https://:project.pages.dev/*", "https://:version.:project.pages.dev/*"):
            i = t.find(host)
            self.assertGreaterEqual(i, 0, host)
            block = t[i + len(host):].split("\nhttps://")[0]
            self.assertRegex(block, r"\n\s+X-Robots-Tag:\s*noindex")

    def test_config_include(self):
        t = read(CONFIG)
        m = re.search(r"^include:\s*(.*(?:\n[ \t]+-.*)*)", t, re.M)
        self.assertTrue(m, "include missing")
        self.assertIn("_headers", m.group(1))

    def test_cname_kept(self):
        self.assertEqual(read(os.path.join(REPO, "CNAME")).strip(), "moonkimvision.com")


class CheckSiteBuildTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_checker()

    def test_ok(self):
        with tempfile.TemporaryDirectory() as d:
            make_site(d)
            self.assertEqual(self.mod.check(d), [])

    def test_missing_each_required(self):
        for rel in REQUIRED:
            with tempfile.TemporaryDirectory() as d:
                make_site(d)
                os.remove(os.path.join(d, *rel.split("/")))
                probs = self.mod.check(d)
                self.assertTrue(probs, rel)
                self.assertTrue(any(rel in p for p in probs), (rel, probs))

    def test_no_goatcounter(self):
        with tempfile.TemporaryDirectory() as d:
            make_site(d)
            with open(os.path.join(d, "index.html"), "w") as f:
                f.write("<html></html>")
            probs = self.mod.check(d)
            self.assertTrue(any("goatcounter" in p.lower() for p in probs), probs)

    def test_file_size_boundary(self):
        limit = 25 * 1024 * 1024
        with tempfile.TemporaryDirectory() as d:
            make_site(d)
            with open(os.path.join(d, "exact.bin"), "wb") as f:
                f.truncate(limit)
            self.assertEqual(self.mod.check(d), [])
            with open(os.path.join(d, "big.bin"), "wb") as f:
                f.truncate(limit + 1)
            probs = self.mod.check(d)
            self.assertTrue(any("big.bin" in p for p in probs), probs)

    def test_file_count_boundary(self):
        with tempfile.TemporaryDirectory() as d:
            make_site(d)
            extra = os.path.join(d, "many")
            os.makedirs(extra)
            for i in range(20000 - len(REQUIRED)):
                open(os.path.join(extra, str(i)), "w").close()
            self.assertEqual(self.mod.check(d), [])
            open(os.path.join(extra, "over"), "w").close()
            self.assertTrue(self.mod.check(d))

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            make_site(d)
            ok = subprocess.run([sys.executable, CHECKER, d], capture_output=True, text=True)
            self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
            os.remove(os.path.join(d, "ads.txt"))
            bad = subprocess.run([sys.executable, CHECKER, d], capture_output=True, text=True)
            self.assertNotEqual(bad.returncode, 0)
            self.assertIn("ads.txt", bad.stdout + bad.stderr)


if __name__ == "__main__":
    unittest.main()
