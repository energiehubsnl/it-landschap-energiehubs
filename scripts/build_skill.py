"""Build the reference files of the IT landschap skill from a crawl made by fetch_live.py.

Usage:
    python scripts/fetch_live.py <crawl_dir>
    python scripts/build_skill.py <crawl_dir> <download.xlsx> [skill_dir]

<download.xlsx> is the published download of the IT landschap (linked on energiehubs.nl/digitaal/it-landschap).
It supplies who carries out each activity, the aspect, the roles and the glossary; everything else comes from the website.
SKILL.md is maintained by hand.
"""
import json
import pathlib
import re
import sys

import openpyxl
from bs4 import BeautifulSoup
from markdownify import markdownify

SITE = "https://energiehubs.nl"
CRAWL = pathlib.Path(sys.argv[1])
XLSX = pathlib.Path(sys.argv[2])
SKILL = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else pathlib.Path(__file__).resolve().parent.parent / "it-landschap-energiehubs"
REF = SKILL / "references"
REF.mkdir(parents=True, exist_ok=True)
for old in REF.glob("activiteit-*.md"):
    old.unlink()


def absolute(href):
    if not href or href.startswith(("http", "mailto:")):
        return href
    return SITE + (href if href.startswith("/") else "/" + href)


def clean(el):
    for t in el.find_all(["svg", "img", "button", "script", "style"]):
        t.decompose()
    for a in el.find_all("a"):
        a["href"] = absolute(a.get("href"))
    return el


def md(el):
    text = markdownify(str(el), heading_style="ATX", bullets="-", strong_em_symbol="*")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def demote(text, by=2):
    return re.sub(r"^(#{1,4}) ", lambda m: "#" * (len(m.group(1)) + by) + " ", text, flags=re.M)


def leaves(el):
    return [e.get_text(" ", strip=True) for e in el.find_all(True)
            if e.get_text(strip=True) and not any(c.get_text(strip=True) for c in e.find_all(True))]


def static(path):
    return BeautifulSoup((CRAWL / "static" / (path.replace("/", "__") + ".html")).read_text(), "html.parser")


def rsc(path):
    h = (CRAWL / "static" / (path.replace("/", "__") + ".html")).read_text()
    return "".join(json.loads('"' + c + '"') for c in re.findall(r'self\.__next_f\.push\(\[1,"(.*?)"\]\)</script>', h, re.S))


def read_more_intro(path):
    """The activity intro sits in a collapsed 'Lees meer' block that is only present in the RSC payload."""
    r = rsc(path)
    i = r.find("collapse_content")
    if i < 0:
        return ""
    seg = r[i:r.find("Lees minder", i)]
    paras = re.findall(r'\["\$","p","[^"]*",\{"children":"((?:[^"\\]|\\.)*)"', seg)
    return "\n\n".join(json.loads('"' + p + '"') for p in paras)


# --- Download (Excel): who, aspect, roles, glossary -------------------------------------------
wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
rows = list(wb["Stappen IT landschap"].iter_rows(values_only=True))
head = list(rows[1])
xl = {}
for r in rows[2:]:
    if r[head.index("Code")]:
        xl[r[head.index("Code")]] = {k: r[head.index(k)] for k in ("Wie", "Aspect")}

# --- Activities and tasks from the website -----------------------------------------------------
index = json.loads((CRAWL / "index.json").read_text())
ov = clean(static("digitaal/it-landschap").find("main"))
phase_of, goal_of = {}, {}
current_phase = None
for el in ov.find_all(True):
    t = el.get_text(" ", strip=True)
    if el.name == "a" and re.search(r"/digitaal/it-landschap/[a-z0-9\-]+$", el.get("href", "")) and not el["href"].endswith("/updates"):
        parts = leaves(el)
        slug = el["href"].replace(SITE + "/", "")
        phase_of[slug], goal_of[slug] = current_phase, parts[2] if len(parts) > 2 else ""
    elif not el.find(True) and t in ("Verkennen", "Ontwerpen", "Realiseren", "Exploiteren"):
        current_phase = t

tasks_all = {}       # code -> dict
order = []           # codes in site order
activities = []
for n, step in enumerate(index["steps"], 1):
    s = clean(static(step).find("main"))
    name = s.find("h1").get_text(" ", strip=True)
    intro = read_more_intro(step)
    items = []
    for a in s.find_all("a", href=re.compile(rf"/{step}/")):
        parts = leaves(a)
        items.append({"nr": parts[0], "short": parts[1], "desc": parts[2] if len(parts) > 2 else "",
                      "slug": a["href"].split("?")[0].replace(SITE + "/", "")})
    for it in items:
        d = BeautifulSoup((CRAWL / "dom" / (it["slug"].replace("/", "__") + ".html")).read_text(), "html.parser")
        dlg = clean(d.find(attrs={"role": "dialog"}))
        h1 = dlg.find("h1")
        full = h1.get_text(" ", strip=True)
        m = re.match(r"^(.*?)\s*\(([a-z]+)\)$", full)
        title, code = (m.group(1), m.group(2)) if m else (full, "")
        labels = [x.get_text(strip=True) for x in h1.find_next_sibling("div").find_all("span")] if h1.find_next_sibling("div") else []
        prev, nxt = [], []
        pos = dlg.find("h2", string="Positie")
        if pos:
            for block in pos.find_next_sibling("div").find_all("div", recursive=False):
                lab = block.find("span").get_text(strip=True)
                codes = [x.get_text(strip=True) for x in block.find_all("span")[1:]]
                (prev if lab.startswith("Voorgaande") else nxt).extend(codes)
            pos.parent.decompose()
        body_el = h1.parent.parent.find_next_sibling("div")
        body = md(body_el) if body_el else ""
        body = re.sub(r"^\*\*(Welke data|Richting|IT-component|Commitment):\*\*", r"- **\1:**", body, flags=re.M)
        tools_used = sorted(set(re.findall(r"\((https://energiehubs\.nl/digitaal/tools/[a-z0-9\-]+)\)", body)))
        exchange = "Data-uitwisseling tussen GTO en netbeheerder" in body
        rec = dict(it, title=title, code=code, labels=labels, prev=prev, next=nxt, body=body, step=n, step_name=name,
                   tools=tools_used, exchange=exchange, **xl.get(code, {}))
        tasks_all[code] = rec
        order.append(code)
    activities.append({"n": n, "slug": step, "name": name, "intro": intro, "phase": phase_of.get(step, ""),
                       "goal": goal_of.get(step, ""), "codes": [t for t in order if tasks_all[t]["step"] == n]})


def ref(code):
    t = tasks_all.get(code)
    return f"`{code}` ({t['nr']} {t['title']})" if t else f"`{code}`"


for a in activities:
    lines = [f"# Hoofdactiviteit {a['n']} · {a['name']}", "",
             f"Fase: {a['phase']} · Pagina: {SITE}/{a['slug']}", ""]
    if a["goal"]:
        lines += [f"**Doel:** {a['goal']}", ""]
    if a["intro"]:
        lines += [a["intro"], ""]
    lines += ["## Activiteiten", "", "| Nr | Code | Activiteit | Wie |", "| --- | --- | --- | --- |"]
    for c in a["codes"]:
        t = tasks_all[c]
        lines.append(f"| {t['nr']} | `{c}` | {t['title']} | {t.get('Wie') or ''} |")
    lines.append("")
    for c in a["codes"]:
        t = tasks_all[c]
        meta = []
        if t.get("Wie"):
            meta.append(f"Wie: {t['Wie']}")
        if t.get("Aspect"):
            meta.append(f"Aspect: {t['Aspect']}")
        if t["labels"]:
            meta.append("Labels: " + ", ".join(t["labels"]))
        meta.append(f"Pagina: {SITE}/{t['slug']}")
        lines += [f"### {t['nr']} {t['title']} (`{c}`)", "", " · ".join(meta), "", demote(t["body"]), ""]
        pos = []
        if t["prev"]:
            pos.append("Voorgaande stap: " + ", ".join(ref(x) for x in t["prev"]))
        if t["next"]:
            pos.append("Volgende stap: " + ", ".join(ref(x) for x in t["next"]))
        if pos:
            lines += ["**Positie** · " + " · ".join(pos), ""]
    (REF / f"activiteit-{a['n']:02d}-{a['slug'].rsplit('/', 1)[1]}.md").write_text(
        re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n")
    print(f"{a['n']:>2} {a['name']}: {len(a['codes'])} activiteiten")

# --- Overview ---------------------------------------------------------------------------------
intro = ov.find("h1").find_next("p").get_text(" ", strip=True)
download = next((x["href"] for x in ov.find_all("a") if x.get("href", "").endswith(".zip")), "")
updated = next((t.strip() for t in ov.find_all(string=re.compile("Laatst bijgewerkt"))), "")
lines = ["# Overzicht IT landschap voor energiehubs", "", intro, "",
         f"Pagina: {SITE}/digitaal/it-landschap · {updated}", ""]
if download:
    lines += [f"Download (Excel en presentatie): {download}", ""]
lines += ["| Nr | Hoofdactiviteit | Fase | Doel | Activiteiten | Met data-uitwisseling GTO-NB | Bestand |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
for a in activities:
    ex = sum(tasks_all[c]["exchange"] for c in a["codes"])
    lines.append(f"| {a['n']} | {a['name']} | {a['phase']} | {a['goal']} | {len(a['codes'])} | {ex or '–'} | "
                 f"references/activiteit-{a['n']:02d}-{a['slug'].rsplit('/', 1)[1]}.md |")
lines += ["", f"Totaal: {len(order)} activiteiten, waarvan {sum(t['exchange'] for t in tasks_all.values())} met data-uitwisseling "
          f"tussen GTO en netbeheerder en {sum('Relevante hulpmiddelen' in t['body'] for t in tasks_all.values())} met een blok relevante hulpmiddelen "
          f"(bij {sum(bool(t['tools']) for t in tasks_all.values())} daarvan met een link naar een IT tool; bij de rest is er nog geen IT bouwblok).", ""]
(REF / "overzicht.md").write_text("\n".join(lines))

# --- Activity index (codes, chain) ------------------------------------------------------------
lines = ["# Index van alle activiteiten", "",
         "Elke activiteit heeft een code van drie letters. Voorgangers en opvolgers verwijzen naar die codes.", "",
         "| Code | Nr | Activiteit | Hoofdactiviteit | Wie | Voorgaand | Volgend |", "| --- | --- | --- | --- | --- | --- | --- |"]
for c in order:
    t = tasks_all[c]
    lines.append(f"| `{c}` | {t['nr']} | {t['title']} | {t['step_name']} | {t.get('Wie') or ''} | "
                 f"{', '.join(t['prev'])} | {', '.join(t['next'])} |")
(REF / "activiteiten-index.md").write_text("\n".join(lines) + "\n")

# --- Data exchange GTO-NB ---------------------------------------------------------------------
lines = ["# Data-uitwisseling tussen GTO en netbeheerder", "",
         "Activiteiten waarin de groep met een groepstransportovereenkomst (GTO) en de netbeheerder (NB) gegevens uitwisselen.", ""]
for c in order:
    t = tasks_all[c]
    if t["exchange"]:
        block = t["body"].split("Data-uitwisseling tussen GTO en netbeheerder", 1)[1]
        block = block.split("\n#", 1)[0].strip()
        lines += [f"## {t['nr']} {t['title']} (`{c}`)", "", f"Hoofdactiviteit: {t['step_name']} · Pagina: {SITE}/{t['slug']}", "", block, ""]
(REF / "data-uitwisseling-gto-nb.md").write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(lines)))

# --- IT tools ---------------------------------------------------------------------------------
used_in = {}
for c in order:
    for u in tasks_all[c]["tools"]:
        used_in.setdefault(u.replace(SITE + "/", ""), []).append(c)
lines = ["# IT tools (bouwblokken)", "",
         "De standaarden, protocollen, hulpmiddelen en processen die in het IT landschap worden genoemd. "
         f"Overzicht: {SITE}/digitaal/tools", "",
         "Per tool: type (proces, functie of techniek), code, status, uitleg, bron en de activiteiten waarin hij wordt genoemd.", ""]
for path in index["tools"]:
    m = clean(static(path).find("main"))
    h1 = m.find("h1")
    tags = [x.get_text(strip=True) for x in h1.find_next_sibling("div").find_all("span")] if h1.find_next_sibling("div") else []
    status_div = h1.find_next_sibling("div").find_next_sibling("div") if h1.find_next_sibling("div") else None
    status = status_div.get_text(" ", strip=True) if status_div else ""
    body_el = h1.parent.parent.find_next_sibling("div")
    desc, links = "", []
    if body_el:
        desc = "\n\n".join(p.get_text(" ", strip=True) for p in body_el.find_all("p"))
        links = [f"[{leaves(a)[0] if leaves(a) else a['href']}]({a['href']})" for a in body_el.find_all("a")]
    lines += [f"## {h1.get_text(' ', strip=True)}", ""]
    meta = []
    if tags:
        meta.append("Type: " + tags[0] + (f" · Code: `{tags[1]}`" if len(tags) > 1 else ""))
    if status:
        meta.append(f"Status: {status}")
    meta.append(f"Pagina: {SITE}/{path}")
    lines += [" · ".join(meta), ""]
    if desc:
        lines += [desc, ""]
    if links:
        lines += ["Bron: " + " · ".join(links), ""]
    if used_in.get(path):
        lines += ["Genoemd bij: " + ", ".join(ref(c) for c in used_in[path]), ""]
(REF / "it-tools.md").write_text("\n".join(lines))

# --- Updates page -----------------------------------------------------------------------------
up = clean(static("digitaal/it-landschap/updates").find("main"))
(REF / "updates.md").write_text(md(up) + f"\n\nPagina: {SITE}/digitaal/it-landschap/updates\n")

# --- Roles and glossary from the download -----------------------------------------------------
def sheet_rows(name):
    return [[c for c in r] for r in wb[name].iter_rows(values_only=True)]

lines = ["# Rollen in het IT landschap", "",
         "Bron: downloadversie IT landschap v1.5 (tabblad Rollen). De kolom *Wie* bij elke activiteit gebruikt deze rollen.", "",
         "| Rol | Type | Toelichting |", "| --- | --- | --- |"]
for r in sheet_rows("Rollen")[1:]:
    if r[0]:
        lines.append(f"| {r[0]} | {r[1] or ''} | {(r[2] or '').strip()} |")
(REF / "rollen.md").write_text("\n".join(lines) + "\n")

typing, in_typing = [], False
lines = ["# Begrippen en labels", "",
         "Bron: downloadversie IT landschap v1.5 (tabblad Begrippen). Verklaart de labels bij de activiteiten op de website.", ""]
for r in sheet_rows("Begrippen"):
    vals = [str(c).strip() for c in r if c is not None and str(c).strip()]
    if not vals:
        continue
    if len(vals) == 1:
        in_typing = vals[0] == "Typeringen"
        lines += ["", f"## {vals[0]}", ""]
    elif in_typing:
        cells = [str(c).strip() if c is not None else "" for c in r[:3]]
        if not lines[-1].startswith("|"):
            lines += ["| " + " | ".join(cells) + " |", "| --- | --- | --- |"]
        else:
            lines.append("| " + " | ".join(cells) + " |")
    else:
        lines.append("- " + " — ".join(v.replace("\n", " ") for v in vals))
lines += ["", "## Labels die alleen uit cijfers bestaan", "",
          "Labels als `C.1.1.2` verwijzen naar de NB-ility-capabilities van de netbeheerders (kolom NB-ility in de download).", ""]
(REF / "begrippen.md").write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(lines)))
print(len(order), "activiteiten,", len(index["tools"]), "tools")
