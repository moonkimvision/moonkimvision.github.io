"""Check a built Jekyll _site before uploading to Cloudflare Pages.

Run: python3 _tests/check_site_build.py _site
"""
import os
import sys

REQUIRED = [
    "index.html", "404.html", "ads.txt", "app-ads.txt",
    "privacy/customs-calc/index.html", "sitemap.xml", "feed.xml", "_headers",
]
MAX_FILES = 20000
MAX_SIZE = 25 * 1024 * 1024  # Cloudflare Pages per-file limit


def check(site_dir):
    problems = []
    if not os.path.isdir(site_dir):
        return [f"site dir not found: {site_dir}"]
    for rel in REQUIRED:
        if not os.path.isfile(os.path.join(site_dir, *rel.split("/"))):
            problems.append(f"missing required file: {rel}")
    index = os.path.join(site_dir, "index.html")
    if os.path.isfile(index):
        with open(index, encoding="utf-8", errors="replace") as f:
            if "goatcounter" not in f.read():
                problems.append("index.html has no goatcounter (not a JEKYLL_ENV=production build?)")
    count = 0
    for root, _dirs, files in os.walk(site_dir):
        for name in files:
            count += 1
            p = os.path.join(root, name)
            size = os.path.getsize(p)
            if size > MAX_SIZE:
                rel = os.path.relpath(p, site_dir).replace(os.sep, "/")
                problems.append(f"file over 25 MiB: {rel} ({size} bytes)")
    if count > MAX_FILES:
        problems.append(f"too many files: {count} > {MAX_FILES}")
    return problems


def main(argv):
    site = argv[1] if len(argv) > 1 else "_site"
    problems = check(site)
    for p in problems:
        print(f"ERROR: {p}")
    if problems:
        return 1
    print(f"OK: {site}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
