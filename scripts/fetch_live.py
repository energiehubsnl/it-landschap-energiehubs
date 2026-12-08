"""Fetch the live IT landschap pages from energiehubs.nl.

Static HTML (with the React Server Components payload) for the overview, the 11 main activities,
the updates page and the 42 IT tools; a headless-Chrome DOM dump for the 92 activity panels,
which are rendered client-side.

Usage: python scripts/fetch_live.py <crawl_dir>
"""
import concurrent.futures as cf
import json
import os
import re
import subprocess
import sys
import urllib.request

OUT = sys.argv[1]
SITE = "https://energiehubs.nl"
BASE = "digitaal/it-landschap"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
os.makedirs(f"{OUT}/static", exist_ok=True)
os.makedirs(f"{OUT}/dom", exist_ok=True)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (energiehubs skill builder)"})
    return urllib.request.urlopen(req, timeout=60).read().decode()


def save_static(path):
    open(f"{OUT}/static/{path.replace('/', '__')}.html", "w").write(get(f"{SITE}/{path}"))


overview = get(f"{SITE}/{BASE}")
open(f"{OUT}/static/{BASE.replace('/', '__')}.html", "w").write(overview)
steps = list(dict.fromkeys(re.findall(rf'href="/({BASE}/[a-z0-9\-]+)"', overview)))
steps = [s for s in steps if not s.endswith("/updates")]
save_static(f"{BASE}/updates")

tasks = []
for s in steps:
    h = get(f"{SITE}/{s}")
    open(f"{OUT}/static/{s.replace('/', '__')}.html", "w").write(h)
    tasks += list(dict.fromkeys(re.findall(rf'href="/({s}/[a-z0-9\-]+)', h)))

tools = sorted(set(re.findall(r"https://energiehubs\.nl/(digitaal/tools/[a-z0-9\-]+)", get(f"{SITE}/sitemap.xml"))))
for t in tools:
    save_static(t)
json.dump({"steps": steps, "tasks": tasks, "tools": tools}, open(f"{OUT}/index.json", "w"), indent=1)
print(len(steps), "activiteiten,", len(tasks), "taken,", len(tools), "tools", flush=True)


def dom(i_p):
    i, p = i_p
    fn = f"{OUT}/dom/{p.replace('/', '__')}.html"
    if os.path.exists(fn) and os.path.getsize(fn) > 50000:
        return p, "cached"
    for _ in range(3):
        try:
            out = subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={OUT}/prof{i % 3}",
                                  "--virtual-time-budget=10000", "--dump-dom", f"{SITE}/{p}"],
                                 capture_output=True, timeout=90).stdout
            if len(out) > 50000 and b'role="dialog"' in out:
                open(fn, "wb").write(out)
                return p, "ok"
        except Exception:
            pass
    return p, "FAIL"


with cf.ThreadPoolExecutor(3) as ex:
    for n, (p, st) in enumerate(ex.map(dom, enumerate(tasks)), 1):
        if st == "FAIL" or n % 20 == 0:
            print(n, p, st, flush=True)
print("klaar", flush=True)
