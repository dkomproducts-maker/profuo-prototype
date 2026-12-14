#!/usr/bin/env python3
"""Builds the Profuo clickable prototype: one HTML file per screen in ../, plus ../index.html (all screens).
Run: python3 build.py   (Python 3, no dependencies). Edit the sample data and screens here, never the output."""
import os, html, shutil
import i18n_ru

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
TODAY = 14  # sample "today" is 14 December 2026
MONTH = "Dec"

# ------------------------------------------------------------------ sample data
BUSINESS = "Somon Mebel"
MANAGERS = [  # id, name
    ("m1", "Farrukh Rahimov"), ("m2", "Jamshed Saidov"), ("m3", "Sitora Karimova"),
]
PROJECTS = [  # id, name, manager, client, agreed price, status, start day
    ("p1", "Kitchen set, Rudaki 45", "m1", "Private client", 38000, "active", 2),
    ("p2", "Wardrobes, Hotel Sarez", "m1", "Hotel Sarez", 62000, "active", 1),
    ("p3", "Bedroom set, Somoni St", "m1", "Private client", 18000, "active", 6),
    ("p4", "TV wall, Zarafshon", "m1", "Private client", 7500, "closed", 1),
    ("p5", "Reception desk, clinic", "m2", "Shifo clinic", 19000, "active", 3),
    ("p6", "School cabinets ×40", "m2", "School No. 12", 54000, "active", 2),
    ("p7", "Café tables ×16", "m2", "Café Chinor", 14000, "active", 13),
    ("p8", "Shop shelving", "m3", "Private client", 9500, "active", 5),
    ("p9", "Office doors ×24", "m3", "Orien office", 26000, "active", 4),
]
WORKERS = [  # id, name, manager, pay type, rate text
    ("w1", "Bahrom Nazarov", "m1", "Per piece", "rate set per job"),
    ("w2", "Daler Mirzoev", "m1", "Per day", "300 TJS a day"),
    ("w3", "Rustam Hakimov", "m1", "Per day", "300 TJS a day"),
    ("w4", "Anvar Sharipov", "m1", "Fixed monthly", "4 000 TJS a month"),
    ("w5", "Ismoil Kurbonov", "m2", "Per day", "320 TJS a day"),
    ("w6", "Firuz Azizov", "m2", "Per piece", "rate set per job"),
    ("w7", "Komron Yusupov", "m2", "Per day", "300 TJS a day"),
    ("w9", "Parviz Odinaev", "m3", "Per day", "300 TJS a day"),
    ("w10", "Umed Sattorov", "m3", "Per piece", "rate set per job"),
]
# project, manager, day, in/out, category, note, amount, worker
ENTRIES = [
    ("p1", "m1", 2, "in", "Client payment", "Advance from client", 20000, None),
    ("p1", "m1", 4, "out", "Materials", "MDF boards ×22", 14300, None),
    ("p1", "m1", 4, "out", "Transport", "Delivery van", 450, None),
    ("p1", "m1", 9, "out", "Wages", "Assembly, 6 days", 1800, "w2"),
    ("p1", "m1", 9, "out", "Wages", "Cutting and edging", 1800, "w1"),
    ("p1", "m1", 10, "in", "Client payment", "Second payment from client", 18000, None),
    ("p1", "m1", 11, "out", "Materials", "Fittings and handles", 2340, None),
    ("p1", "m1", 12, "in", "Other income", "Leftover board sold", 150, None),
    ("p2", "m1", 1, "in", "Client payment", "Advance from client", 30000, None),
    ("p2", "m1", 3, "out", "Materials", "Laminated boards ×60", 21800, None),
    ("p2", "m1", 5, "out", "Materials", "Mirrors ×12", 4200, None),
    ("p2", "m1", 8, "out", "Wages", "Cutting and edging", 2400, "w1"),
    ("p2", "m1", 8, "out", "Wages", "Assembly, 7 days", 2100, "w3"),
    ("p2", "m1", 10, "out", "Transport", "Two van trips", 900, None),
    ("p2", "m1", 13, "in", "Other income", "Offcuts sold", 320, None),
    ("p3", "m1", 6, "in", "Client payment", "Advance from client", 9000, None),
    ("p3", "m1", 7, "out", "Materials", "Boards and veneer", 5200, None),
    ("p3", "m1", 12, "out", "Wages", "Assembly, 5 days", 1500, "w2"),
    ("p4", "m1", 1, "in", "Client payment", "Final payment", 7500, None),
    ("p4", "m1", 2, "out", "Materials", "Boards and LED strip", 3100, None),
    ("p4", "m1", 3, "out", "Wages", "Assembly, 4 days", 1200, "w3"),
    ("p5", "m2", 3, "in", "Client payment", "Full payment", 19000, None),
    ("p5", "m2", 4, "out", "Materials", "Boards and laminate", 7400, None),
    ("p5", "m2", 6, "out", "Materials", "Stone top", 2600, None),
    ("p5", "m2", 9, "out", "Wages", "Assembly, 6 days", 1920, "w5"),
    ("p5", "m2", 11, "out", "Transport", "Delivery", 300, None),
    ("p6", "m2", 2, "in", "Client payment", "Advance from client", 36000, None),
    ("p6", "m2", 3, "out", "Materials", "Laminated boards ×90", 19500, None),
    ("p6", "m2", 5, "out", "Materials", "Locks ×40", 2800, None),
    ("p6", "m2", 8, "out", "Wages", "Assembly, 10 days", 3200, "w5"),
    ("p6", "m2", 8, "out", "Wages", "Cutting, 40 cabinets", 2600, "w6"),
    ("p6", "m2", 12, "out", "Wages", "Assembly, 7 days", 2100, "w7"),
    ("p6", "m2", 13, "in", "Other income", "Leftover laminate sold", 400, None),
    ("p8", "m3", 5, "in", "Client payment", "Full payment", 9500, None),
    ("p8", "m3", 6, "out", "Materials", "Metal frames and boards", 5600, None),
    ("p8", "m3", 10, "out", "Wages", "Assembly, 5 days", 1500, "w9"),
    ("p8", "m3", 11, "out", "Transport", "Delivery", 250, None),
    ("p9", "m3", 4, "in", "Client payment", "Advance from client", 13000, None),
    ("p9", "m3", 5, "out", "Materials", "Door blanks ×24", 11900, None),
    ("p9", "m3", 7, "out", "Materials", "Hinges and locks", 3300, None),
    ("p9", "m3", 11, "out", "Wages", "Hanging doors, 6 days", 1800, "w9"),
    ("p9", "m3", 12, "out", "Wages", "Painting, 24 doors", 1500, "w10"),
    ("p9", "m3", 13, "out", "Other", "Rework after measuring error", 1400, None),
    (None, "m1", 1, "out", "Tools", "Saw blades", 850, None),
    (None, "m2", 2, "out", "Tools", "Drill set", 1200, None),
    (None, None, 1, "out", "Rent", "Workshop rent, December", 6000, None),
    (None, None, 5, "out", "Other", "Electricity", 1350, None),
]
PAYMENTS = [  # worker, day, kind (advance / payout), amount
    ("w1", 5, "advance", 2000), ("w2", 6, "advance", 1500), ("w4", 3, "advance", 1000),
    ("w5", 7, "advance", 2000), ("w9", 8, "advance", 1000), ("w3", 4, "payout", 1200),
]
EXPENSE_CATS = ["Materials", "Wages", "Transport", "Tools", "Rent", "Other"]
INCOME_CATS = ["Client payment", "Other income"]

MNAME = dict(MANAGERS)
PBY = {p[0]: p for p in PROJECTS}
WBY = {w[0]: w for w in WORKERS}

# ------------------------------------------------------------------ helpers
def e(s):
    return html.escape(str(s))

def money(n):
    return f"{abs(n):,}".replace(",", " ")

def signed(n):
    return "0" if n == 0 else ("+" if n > 0 else "−") + money(n)

def tone(n):
    return "gain" if n > 0 else "loss" if n < 0 else "muted"

def initials(name):
    return "".join(x[0] for x in name.split()[:2]).upper()

def first(name):
    return name.split()[0]

def day(d):
    return f"{d} {MONTH}"

def totals(rows):
    inc = sum(r[6] for r in rows if r[3] == "in")
    out = sum(r[6] for r in rows if r[3] == "out")
    return inc, out, inc - out

def of_project(pid):
    return [r for r in ENTRIES if r[0] == pid]

def of_manager(mid):
    return [r for r in ENTRIES if r[1] == mid]

def worker_pay(wid):
    earned = sum(r[6] for r in ENTRIES if r[7] == wid)
    adv = sum(p[3] for p in PAYMENTS if p[0] == wid and p[2] == "advance")
    paid = sum(p[3] for p in PAYMENTS if p[0] == wid and p[2] == "payout")
    return earned, adv, paid, earned - adv - paid

ICON = {
    "home": '<path d="M4 11l8-7 8 7v8a1 1 0 0 1-1 1h-4v-6h-6v6H5a1 1 0 0 1-1-1z"/>',
    "projects": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M9 5V3h6v2M8 11h8M8 15h5"/>',
    "people": '<circle cx="9" cy="8" r="3.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M16 5a3.5 3.5 0 0 1 0 7M18 14.5c1.8.9 3 2.8 3 5"/>',
    "reports": '<path d="M5 20V10M12 20V4M19 20v-7"/>',
    "back": '<path d="M15 5l-7 7 7 7"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "edit": '<path d="M4 20h4l10-10-4-4L4 16zM13 7l4 4"/>',
    "chev": '<path d="M9 5l7 7-7 7"/>',
    "cloud": '<path d="M7 18a4 4 0 0 1 0-8 5.5 5.5 0 0 1 10.5 1.5A3.5 3.5 0 0 1 17 18z"/>',
    "download": '<path d="M12 4v11M7 11l5 5 5-5M5 20h14"/>',
    "camera": '<rect x="3" y="7" width="18" height="13" rx="2"/><circle cx="12" cy="13.5" r="3.5"/><path d="M8 7l1.5-3h5L16 7"/>',
}

def icon(name, size=22):
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')

CUP = ('<path fill="{c}" d="M32 42A8 8 0 0 1 40 34H68A8 8 0 0 1 76 42V126A52 52 0 0 0 180 126V42A8 8 0 0 1 188 34H216'
       'A8 8 0 0 1 224 42V126A96 96 0 0 1 32 126Z"/><circle cx="128" cy="106" r="31" fill="#FFBF32"/>')

def mark(size=22, cup="#529917"):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 256 256" aria-hidden="true">{CUP.format(c=cup)}</svg>'

def nav(active, role="owner"):
    home = "HomeManager.html" if role == "manager" else "Home.html"
    tabs = [("home", "Home", home), ("projects", "Projects", "Projects.html"),
            ("people", "People", "People.html"), ("reports", "Reports", "Reports.html")]
    return '<nav class="nav">' + "".join(
        f'<a href="{h}" class="{"on" if k == active else ""}">{icon(k)}<span>{t}</span></a>' for k, t, h in tabs) + "</nav>"

def bar(title, back=None, action=""):
    left = f'<a class="icon-btn" href="{back}" aria-label="Back">{icon("back", 20)}</a>' if back else ""
    return f'<div class="bar">{left}<h2>{e(title)}</h2>{action}</div>'

def row(href, title, sub, right, ava=None, extra=""):
    a = f'<div class="ava">{e(ava)}</div>' if ava else ""
    tag = "a" if href else "div"
    h = f' href="{href}"' if href else ""
    return (f'<{tag} class="rowi"{h}>{a}<div class="main"><b>{e(title)}</b><span>{e(sub)}</span>{extra}</div>'
            f'{right}</{tag}>')

def amt(n, sub="", sign=True, klass=None):
    k = klass if klass is not None else (tone(n) if sign else "")
    v = signed(n) if sign else money(n)
    s = f"<span>{e(sub)}</span>" if sub else ""
    return f'<div class="amt num {k}">{v}{s}</div>'

def entry_row(r, show_project=False, href="EntryDetail.html"):
    pid, mid, d, kind, cat, note, a, wid = r
    sub = f"{day(d)} · {cat}"
    if wid:
        sub += f" · {first(WBY[wid][1])}"
    if show_project:
        sub += " · " + (PBY[pid][1] if pid else "No project")
    right = amt(a, klass="gain") if kind == "in" else f'<div class="amt num">−{money(a)}</div>'
    return row(href, note, sub, right)

def hero(label, value, left, right, top=""):
    return (f'<div class="hero">{top}<div class="label"><i class="coin"></i>{e(label)}</div>'
            f'<div class="big num {"loss" if value < 0 else ""}">{signed(value) if value < 0 else money(value)}<small>TJS</small></div>'
            f'<div class="split"><div><span>{e(left[0])}</span><b class="num">{money(left[1])}</b></div>'
            f'<div><span>{e(right[0])}</span><b class="num">{money(right[1])}</b></div></div></div>')

PAGES = []  # (file, title) in build order

def page(fname, title, body, tab=None, fab=None, hero_bg=False, role="owner", show_nav=True, after=""):
    PAGES.append((fname, title))
    f = ""
    if fab:
        f = f'<a class="fab" href="{fab[1]}">{icon("plus", 20)}{e(fab[0])}</a>'
    n = nav(tab, role) if show_nav else ""
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>Profuo · {e(title)}</title>
<link href="https://fonts.googleapis.com/css2?family=Gabarito:wght@400;500;600;700&family=Nunito:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/app.css">
</head>
<body>
<a class="backlink" href="index.html">← All screens</a>
<div class="phone{' hero-bg' if hero_bg else ''}">
  <div class="status"><span>9:41</span><span class="sig">●●● ▮</span></div>
  <div class="scroll">
{body}
  </div>
  {f}
  {n}
  {after}
  <div class="toast" id="toast"></div>
</div>
<script src="assets/app.js"></script>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w") as fh:
        fh.write(doc)

def section(title, inner, link=None):
    l = f'<a href="{link[1]}">{e(link[0])}</a>' if link else ""
    h = f"<h3>{e(title)}{l}</h3>" if title else ""
    return f'<div class="section">{h}{inner}</div>'

def card(inner, klass=""):
    return f'<div class="card {klass}">{inner}</div>'

def field(label, control):
    return f'<label class="field"><span>{e(label)}</span>{control}</label>'

def select(options, chosen=None):
    return "<select>" + "".join(f'<option{" selected" if o == chosen else ""}>{e(o)}</option>' for o in options) + "</select>"

def chips(items, on=0, single=True, links=None):
    out = []
    for i, t in enumerate(items):
        k = "chip on" if i == on else "chip"
        if links:
            out.append(f'<a class="{k}" href="{links[i]}">{e(t)}</a>')
        else:
            out.append(f'<button type="button" class="{k}">{e(t)}</button>')
    return f'<div class="chips"{" data-single" if single and not links else ""}>' + "".join(out) + "</div>"

PERIOD_SHEET = """<div class="sheet-wrap" id="period" hidden>
  <div class="sheet-bg" data-close></div>
  <div class="sheet">
    <div class="grab"></div><h3>Period</h3>
    <div class="card" data-pick>
      <button class="field" type="button"><b>This month</b><span>1–31 Dec 2026</span></button>
      <button class="field" type="button"><b>Last month</b><span>1–30 Nov 2026</span></button>
      <button class="field" type="button"><b>This quarter</b><span>Oct–Dec 2026</span></button>
      <button class="field" type="button"><b>This year</b><span>2026</span></button>
      <button class="field" type="button"><b>Custom dates</b><span>Choose ›</span></button>
    </div>
    <button class="btn ghost" type="button" data-close>Close</button>
  </div>
</div>"""

def period_chip():
    return '<button class="period" type="button" data-open="period">December 2026 ▾</button>'

# ------------------------------------------------------------------ screens
def build_auth():
    body = f"""<div class="center-col">
  <div class="logo-tile">{mark(72, "#FFFFFF")}</div>
  <h1 class="title">Profuo</h1>
  <p class="lead">See the profit of every project and every manager.</p>
  <div class="section" style="width:100%"><h3>Language</h3>
    <div class="card" data-pick>
      <button class="field picked" type="button"><b>English</b><span>✓</span></button>
      <button class="field" type="button"><b>Русский</b><span></span></button>
      <button class="field" type="button"><b>Тоҷикӣ</b><span></span></button>
    </div></div>
  <div style="flex:1"></div>
  <a class="btn" href="SignIn.html" style="width:100%">Continue</a>
</div>"""
    page("Welcome.html", "Welcome", body, show_nav=False, hero_bg=True)

    body = bar("Sign in", back="Welcome.html") + f"""<div class="section">
  <p class="lead left">Your account is created by the owner of your business.</p>
  <div class="card form">
    {field("Phone number", '<input type="tel" inputmode="tel" value="+992 90 123 45 67">')}
    {field("Password", '<input type="password" value="password">')}
  </div>
  <div class="note">Forgot your password? Ask the owner to reset it in Users and roles.</div>
</div>
<div style="flex:1"></div>
<a class="btn" href="Home.html">Sign in</a>
<a class="btn ghost" href="HomeManager.html">Demo: sign in as a manager</a>"""
    page("SignIn.html", "Sign in", body, show_nav=False)

def manager_rows():
    out = []
    for mid, name in MANAGERS:
        inc, exp, pr = totals(of_manager(mid))
        n = len([p for p in PROJECTS if p[2] == mid and p[5] == "active"])
        pct = max(4, min(100, round(100 * max(pr, 0) / inc))) if inc else 4
        out.append(row(f"Manager-{mid}.html", name, f"{n} active projects",
                       amt(pr, f"of {money(inc)}"), ava=initials(name),
                       extra=f'<div class="track"><i style="width:{pct}%"></i></div>'))
    comp = [r for r in ENTRIES if r[1] is None]
    if comp:
        _, exp, pr = totals(comp)
        out.append(row("Manager-company.html", "Company, no manager", "Rent, electricity and other shared costs",
                       amt(pr), ava="·"))
    return "".join(out)

def build_home():
    inc, exp, pr = totals(ENTRIES)
    top = (f'<div class="row"><div class="brand">{mark()}{e(BUSINESS)}</div><div class="row-r">{period_chip()}'
           f'<a class="icon-btn clear" href="Settings.html" aria-label="Settings">{icon("gear", 20)}</a></div></div>')
    losing = sorted([(totals(of_project(p[0]))[2], p) for p in PROJECTS if p[5] == "active"], key=lambda x: x[0])
    attention = []
    for v, p in losing:
        if v < 0:
            attention.append(row(f"Project-{p[0]}.html", p[1], f"{first(MNAME[p[2]])} · expenses above income so far",
                                 f'<span class="tag loss num">{signed(v)}</span>'))
    topay = sum(max(worker_pay(w[0])[3], 0) for w in WORKERS)
    attention.append(row("People.html", "Wages still to pay", f"{len(WORKERS)} workers", amt(topay, sign=False)))
    unsent = row("Sync.html", "2 entries not sent yet", "Saved on this phone · will send when online",
                 f'<span class="tag plain">{icon("cloud", 14)} Waiting</span>')
    body = (hero("Profit this month", pr, ("Income", inc), ("Expenses", exp), top)
            + section("By manager", card(manager_rows()), ("All", "Managers.html"))
            + section("Needs attention", card("".join(attention) + unsent)))
    recent = sorted(ENTRIES, key=lambda r: -r[2])[:4]
    body += section("Latest entries", card("".join(entry_row(r, True) for r in recent)), ("All", "Entries.html"))
    page("Home.html", "Home (owner)", body, tab="home", fab=("Add entry", "Entry.html"), hero_bg=True, after=PERIOD_SHEET)

def build_home_manager():
    mid, name = MANAGERS[0]
    rows = of_manager(mid)
    inc, exp, pr = totals(rows)
    top = (f'<div class="row"><div class="brand">{mark()}{e(first(name))}’s figures</div>'
           f'<div class="row-r">{period_chip()}</div></div>')
    prj = []
    for p in PROJECTS:
        if p[2] != mid or p[5] != "active":
            continue
        i, x, v = totals(of_project(p[0]))
        prj.append(row(f"Project-{p[0]}.html", p[1], f"{len(of_project(p[0]))} entries", amt(v, f"{money(i)} in")))
    team = [w for w in WORKERS if w[2] == mid]
    topay = sum(max(worker_pay(w[0])[3], 0) for w in team)
    body = (hero("My profit this month", pr, ("Income", inc), ("Expenses", exp), top)
            + '<div class="banner">You see only your own projects and workers. The owner sees everything.</div>'
            + section("My projects", card("".join(prj)), ("All", "Projects.html"))
            + section("My team", card(row("People.html", "Wages still to pay", f"{len(team)} workers",
                                           amt(topay, sign=False)))))
    page("HomeManager.html", "Home (manager)", body, tab="home", fab=("Add entry", "Entry.html"), hero_bg=True,
         role="manager", after=PERIOD_SHEET)

def project_rows(filt):
    data = []
    for p in PROJECTS:
        if not filt(p):
            continue
        rows = of_project(p[0])
        i, x, v = totals(rows)
        data.append((v, p, i, len(rows)))
    data.sort(key=lambda t: -t[0])
    out = []
    for v, p, i, n in data:
        sub = f"{first(MNAME[p[2]])} · " + (f"{n} entries" if n else "not started")
        out.append(row(f"Project-{p[0]}.html", p[1], sub, amt(v, f"{money(i)} in")))
    return "".join(out)

def build_projects():
    act = len([p for p in PROJECTS if p[5] == "active"])
    cls = len(PROJECTS) - act
    head = bar("Projects", action=f'<a class="icon-btn" href="#" aria-label="Search">{icon("search", 20)}</a>')
    mgr = ('<label class="chip select"><select aria-label="Manager"><option>All managers</option>'
           + "".join(f"<option>{e(n)}</option>" for _, n in MANAGERS) + "</select></label>")
    def tabs(on):
        return (f'<div class="chips"><a class="chip {"on" if on == 0 else ""}" href="Projects.html">Active · {act}</a>'
                f'<a class="chip {"on" if on == 1 else ""}" href="ProjectsClosed.html">Closed · {cls}</a>{mgr}</div>')
    page("Projects.html", "Projects", head + tabs(0) + section("", card(project_rows(lambda p: p[5] == "active")))
         + '<div class="note">Sorted by profit, highest first.</div>', tab="projects", fab=("New project", "ProjectEdit.html"))
    page("ProjectsClosed.html", "Projects, closed", head + tabs(1)
         + section("", card(project_rows(lambda p: p[5] == "closed"))), tab="projects",
         fab=("New project", "ProjectEdit.html"))
    empty = (head + '<div class="empty"><div class="empty-mark">' + mark(56) + '</div><h3>No projects yet</h3>'
             '<p>A project is one order or job. Add the first one, then record what you spend and earn on it.</p>'
             '<a class="btn" href="ProjectEdit.html">Add the first project</a></div>')
    page("ProjectsEmpty.html", "Projects, empty", empty, tab="projects")

def build_project_pages():
    for p in PROJECTS:
        pid, name, mid, client, price, status, start = p
        rows = sorted(of_project(pid), key=lambda r: -r[2])
        inc, exp, pr = totals(rows)
        paid = sum(r[6] for r in rows if r[4] == "Client payment")
        top = (f'<div class="row"><a class="brand link" href="Projects.html">{icon("back", 18)}Projects</a>'
               f'<a class="icon-btn clear" href="ProjectEdit.html?id={pid}" aria-label="Edit project">{icon("edit", 18)}</a></div>'
               f'<div class="h-title">{e(name)}</div>'
               f'<div class="h-sub">{e(MNAME[mid])} · since {day(start)}'
               f'{" · <span class=tag>Closed</span>" if status == "closed" else ""}</div>')
        price_card = card(
            f'<div class="field"><span>Agreed price</span><b class="num">{money(price)}</b></div>'
            f'<div class="field"><span>Received from client</span><b class="num">{money(paid)}</b></div>'
            f'<div class="field"><span>Client still owes</span><b class="num">{money(max(price - paid, 0))}</b></div>')
        if rows:
            lst = card("".join(entry_row(r) for r in rows))
        else:
            lst = ('<div class="empty small"><h3>No entries yet</h3><p>Record the first expense or client payment '
                   'for this project.</p></div>')
        body = (hero("Profit so far", pr, ("Income", inc), ("Expenses", exp), top)
                + section("Client", price_card) + section("Entries", lst, ("Filter", "#")))
        page(f"Project-{pid}.html", f"Project · {name}", body, tab="projects",
             fab=("Add entry", f"Entry.html?project={pid}"), hero_bg=True)

def build_project_edit():
    body = bar("New project", back="Projects.html") + f"""<div class="section"><div class="card form">
  {field("Name", '<input type="text" placeholder="For example: Kitchen set, Rudaki 45">')}
  {field("Manager", select([n for _, n in MANAGERS]))}
  {field("Client", '<input type="text" placeholder="Optional">')}
  {field("Agreed price, TJS", '<input type="text" inputmode="decimal" class="num" placeholder="0">')}
  {field("Start date", '<input type="date" value="2026-12-14">')}
  {field("Status", select(["Active", "Closed"]))}
</div>
<div class="note">Opened from an existing project, this screen shows its values and a Close project button.</div></div>
<div style="flex:1"></div>
<button class="btn" type="button" data-toast="Project saved" data-go="Projects.html">Save project</button>"""
    page("ProjectEdit.html", "New or edit project", body, show_nav=False)

def build_entry():
    pnames = [p[1] for p in PROJECTS if p[5] == "active"] + ["No project (general)"]
    body = f"""<div class="bar"><a class="icon-btn" href="javascript:history.back()" aria-label="Close">{icon("close", 20)}</a><h2 class="mid">New entry</h2><span class="spacer"></span></div>
<div class="seg" data-seg="kind"><button type="button" class="on" data-val="expense">Expense</button><button type="button" data-val="income">Income</button></div>
<div class="amount"><div class="v"><input class="num" id="amount" type="text" inputmode="decimal" value="2 340" aria-label="Amount"><small>TJS</small></div></div>
<div data-when="expense">{chips(EXPENSE_CATS)}</div>
<div data-when="income" hidden>{chips(INCOME_CATS)}</div>
<div class="section"><div class="card form">
  {field("Project", f'<select id="project">' + "".join(f"<option>{e(n)}</option>" for n in pnames) + "</select>")}
  {field("Manager", select([n for _, n in MANAGERS] + ["Company, no manager"]))}
  <div data-when="expense">{field("Worker", select(["Not set"] + [w[1] for w in WORKERS]))}</div>
  {field("Date", '<input type="date" value="2026-12-14">')}
  {field("Note", '<input type="text" value="Fittings and handles">')}
  <button class="field" type="button"><span>Receipt photo</span><b class="muted">{icon("camera", 18)} Add</b></button>
</div>
<div class="note" data-when="expense">Choosing a worker with the Wages category adds this amount to what the worker has earned.</div>
<div class="note" data-when="income" hidden>Use Other income for small sales such as leftover material.</div>
</div>
<div style="flex:1"></div>
<button class="btn" type="button" id="save" data-toast="Saved" data-go="back" data-label-expense="Save expense" data-label-income="Save income">Save expense</button>"""
    page("Entry.html", "Add entry", body, show_nav=False)

def build_entry_detail():
    r = [x for x in ENTRIES if x[5] == "Fittings and handles"][0]
    body = bar("Entry", back="javascript:history.back()",
               action=f'<a class="icon-btn" href="Entry.html" aria-label="Edit">{icon("edit", 18)}</a>') + f"""
<div class="amount"><div class="v num">−{money(r[6])}<small>TJS</small></div><p>Expense · {e(r[4])}</p></div>
<div class="section"><div class="card">
  <a class="field" href="Project-p1.html"><span>Project</span><b>{e(PBY[r[0]][1])} ›</b></a>
  <div class="field"><span>Manager</span><b>{e(MNAME[r[1]])}</b></div>
  <div class="field"><span>Date</span><b>{day(r[2])} 2026</b></div>
  <div class="field"><span>Note</span><b>{e(r[5])}</b></div>
  <div class="field"><span>Receipt photo</span><b class="muted">None</b></div>
</div></div>
<div class="section"><h3>Record</h3><div class="card">
  <div class="field"><span>Entered by</span><b>{e(MNAME[r[1]])}</b></div>
  <div class="field"><span>Entered on</span><b>{day(r[2])}, 16:42</b></div>
  <div class="field"><span>Sent to server</span><b class="gain">Yes</b></div>
</div>
<div class="note">Edits and deletions are kept in a history the owner can see.</div></div>
<div style="flex:1"></div>
<button class="btn danger" type="button" data-toast="Entry deleted" data-go="back">Delete entry</button>"""
    page("EntryDetail.html", "Entry detail", body, show_nav=False)

def build_entries():
    rows = sorted(ENTRIES, key=lambda r: -r[2])
    body = (bar("All entries", back="Home.html") + chips(["All", "Income", "Expenses"])
            + section("", card("".join(entry_row(r, True) for r in rows))))
    page("Entries.html", "All entries", body, tab="home", fab=("Add entry", "Entry.html"))

def build_managers():
    inc, exp, pr = totals(ENTRIES)
    summary = card(f'<div class="three"><div><span>Income</span><b class="num">{money(inc)}</b></div>'
                   f'<div><span>Expenses</span><b class="num">{money(exp)}</b></div>'
                   f'<div><span>Profit</span><b class="num {tone(pr)}">{signed(pr)}</b></div></div>')
    body = (bar("Managers", back="Home.html", action=period_chip().replace("period", "period dark", 1))
            + section("", summary) + section("Profit by manager", card(manager_rows()))
            + '<div class="note">Each manager’s profit is the income minus the expenses of their projects, plus any '
              'general expenses recorded under their name.</div>')
    page("Managers.html", "Managers", body, tab="home", after=PERIOD_SHEET)
    for mid, name in MANAGERS + [("company", "Company, no manager")]:
        key = None if mid == "company" else mid
        rows = [r for r in ENTRIES if r[1] == key]
        inc, exp, pr = totals(rows)
        top = (f'<div class="row"><a class="brand link" href="Managers.html">{icon("back", 18)}Managers</a>'
               f'{period_chip()}</div><div class="h-title">{e(name)}</div>')
        prj = "".join(row(f"Project-{p[0]}.html", p[1], "Closed" if p[5] == "closed" else f"{len(of_project(p[0]))} entries",
                          amt(totals(of_project(p[0]))[2])) for p in PROJECTS if p[2] == key)
        gen = [r for r in rows if r[0] is None]
        body = hero("Profit this month", pr, ("Income", inc), ("Expenses", exp), top)
        if prj:
            body += section("Projects", card(prj))
        if gen:
            body += section("General expenses, no project", card("".join(entry_row(r) for r in gen)))
        if key:
            team = [w for w in WORKERS if w[2] == key]
            topay = sum(max(worker_pay(w[0])[3], 0) for w in team)
            body += section("Team", card(row(f"People-{key}.html" if key != "m1" else "People.html",
                                             f"{len(team)} workers", "Wages still to pay", amt(topay, sign=False))))
        page(f"Manager-{mid}.html", f"Manager · {name}", body, tab="home", hero_bg=True, after=PERIOD_SHEET)

def build_people():
    for mid, name in MANAGERS:
        fname = "People.html" if mid == "m1" else f"People-{mid}.html"
        team = [w for w in WORKERS if w[2] == mid]
        e_sum = sum(worker_pay(w[0])[0] for w in team)
        a_sum = sum(worker_pay(w[0])[1] + worker_pay(w[0])[2] for w in team)
        t_sum = sum(max(worker_pay(w[0])[3], 0) for w in team)
        tabs = chips([f"{first(n)}’s team · {len([w for w in WORKERS if w[2] == m])}" for m, n in MANAGERS],
                     on=[m for m, _ in MANAGERS].index(mid),
                     links=["People.html" if m == "m1" else f"People-{m}.html" for m, _ in MANAGERS])
        summary = card(f'<div class="three"><div><span>Earned in December</span><b class="num">{money(e_sum)}</b></div>'
                       f'<div><span>Advances and paid</span><b class="num">{money(a_sum)}</b></div>'
                       f'<div><span>Still to pay</span><b class="num gain">{money(t_sum)}</b></div></div>')
        rows = []
        for w in team:
            earned, adv, paid, left = worker_pay(w[0])
            sub = w[3] + (f" · advance {money(adv)}" if adv else " · no advance")
            right = (amt(left, "to pay", sign=False) if left >= 0
                     else f'<div class="amt num loss">{signed(left)}<span>advance not yet earned</span></div>')
            rows.append(row(f"Worker-{w[0]}.html", w[1], sub, right, ava=initials(w[1])))
        body = (bar("People and pay", action=f'<a class="icon-btn" href="WorkerEdit.html" aria-label="Add worker">{icon("plus", 20)}</a>')
                + tabs + section("", summary) + section("Workers", card("".join(rows)))
                + '<div class="note">Wages become an expense of the project when the work is recorded. '
                  'Advances and payouts only change what is still to pay.</div>')
        page(fname, f"People and pay · {first(name)}’s team", body, tab="people")

def build_workers():
    for w in WORKERS:
        wid, name, mid, ptype, rate = w
        earned, adv, paid, left = worker_pay(wid)
        back = "People.html" if mid == "m1" else f"People-{mid}.html"
        work = sorted([r for r in ENTRIES if r[7] == wid], key=lambda r: -r[2])
        pays = sorted([p for p in PAYMENTS if p[0] == wid], key=lambda p: -p[1])
        summary = card(f'<div class="three"><div><span>Earned</span><b class="num">{money(earned)}</b></div>'
                       f'<div><span>Advances and paid</span><b class="num">{money(adv + paid)}</b></div>'
                       f'<div><span>{"Still to pay" if left >= 0 else "Advance not earned"}</span>'
                       f'<b class="num {"gain" if left >= 0 else "loss"}">{money(left) if left >= 0 else signed(left)}</b></div></div>')
        wl = "".join(row(f"Project-{r[0]}.html" if r[0] else None, r[5], f"{day(r[2])} · {PBY[r[0]][1] if r[0] else 'No project'}",
                         amt(r[6], sign=False)) for r in work) or \
            '<div class="empty small"><p>No work recorded this month.</p></div>'
        pl = "".join(row(None, "Advance" if p[2] == "advance" else "Wages paid", day(p[1]),
                         f'<div class="amt num">−{money(p[3])}</div>') for p in pays) or \
            '<div class="empty small"><p>Nothing paid this month.</p></div>'
        body = (bar(name, back=back, action=f'<a class="icon-btn" href="WorkerEdit.html" aria-label="Edit worker">{icon("edit", 18)}</a>')
                + f'<div class="sub-bar">{e(ptype)} · {e(rate)} · {e(first(MNAME[mid]))}’s team</div>'
                + section("", summary)
                + f'<div class="actions"><a class="btn small" href="Work.html?worker={wid}">Record work</a>'
                  f'<a class="btn small ghost" href="Pay.html?worker={wid}&kind=advance">Give advance</a>'
                  f'<a class="btn small ghost" href="Pay.html?worker={wid}">Pay wages</a></div>'
                + section("Work recorded", card(wl) if work else wl) + section("Advances and payouts", card(pl) if pays else pl))
        page(f"Worker-{wid}.html", f"Worker · {name}", body, tab="people")

def build_worker_forms():
    body = bar("New worker", back="People.html") + f"""<div class="section"><div class="card form">
  {field("Full name", '<input type="text" placeholder="Name and surname">')}
  {field("Phone", '<input type="tel" inputmode="tel" placeholder="Optional">')}
  {field("Manager", select([n for _, n in MANAGERS]))}
  {field("Pay type", select(["Per day", "Per piece", "Fixed monthly"]))}
  {field("Rate, TJS", '<input type="text" inputmode="decimal" class="num" placeholder="For example 300">')}
</div><div class="note">Workers do not sign in. Their manager records their work and pay.</div></div>
<div style="flex:1"></div>
<button class="btn" type="button" data-toast="Worker saved" data-go="People.html">Save worker</button>"""
    page("WorkerEdit.html", "New or edit worker", body, show_nav=False)

    body = bar("Record work", back="javascript:history.back()") + f"""<div class="section"><div class="card form">
  {field("Worker", select([w[1] for w in WORKERS], "Daler Mirzoev"))}
  {field("Project", select([p[1] for p in PROJECTS if p[5] == "active"] + ["No project (general)"]))}
  {field("Date", '<input type="date" value="2026-12-14">')}
  {field("Days or pieces", '<input type="text" inputmode="decimal" class="num" value="6">')}
  {field("Rate, TJS", '<input type="text" inputmode="decimal" class="num" value="300">')}
  {field("Note", '<input type="text" value="Assembly">')}
</div></div>
<div class="amount"><p>Wages for this work</p><div class="v num">1 800<small>TJS</small></div></div>
<div class="note">Saving adds a Wages expense of this amount to the project and to what the worker has earned.</div>
<div style="flex:1"></div>
<button class="btn" type="button" data-toast="Work saved" data-go="back">Save work</button>"""
    page("Work.html", "Record work", body, show_nav=False)

    w = WBY["w2"]
    earned, adv, paid, left = worker_pay("w2")
    body = bar("Pay worker", back="javascript:history.back()") + f"""
<div class="seg" data-seg="paykind"><button type="button" class="on" data-val="payout">Pay wages</button><button type="button" data-val="advance">Give advance</button></div>
<div class="amount"><div class="v"><input class="num" type="text" inputmode="decimal" value="{money(left)}" aria-label="Amount"><small>TJS</small></div>
<p>{e(w[1])} · still to pay {money(left)}</p></div>
<div class="section"><div class="card form">
  {field("Worker", select([x[1] for x in WORKERS], w[1]))}
  {field("Date", '<input type="date" value="2026-12-14">')}
  {field("Note", '<input type="text" placeholder="Optional">')}
</div>
<div class="note" data-when="payout">A payout lowers what is still to pay. It does not add a new expense.</div>
<div class="note" data-when="advance" hidden>An advance is money given before the work is recorded. It is taken off later wages.</div></div>
<div style="flex:1"></div>
<button class="btn" type="button" data-toast="Payment saved" data-go="back">Save payment</button>"""
    page("Pay.html", "Pay worker or give advance", body, show_nav=False)

def build_reports():
    inc, exp, pr = totals(ENTRIES)
    summary = card(f'<div class="three"><div><span>Income</span><b class="num">{money(inc)}</b></div>'
                   f'<div><span>Expenses</span><b class="num">{money(exp)}</b></div>'
                   f'<div><span>Profit</span><b class="num {tone(pr)}">{signed(pr)}</b></div></div>')
    links = card(
        row("ReportProjects.html", "Profit by project", "Income, expenses and profit for each project", icon("chev", 18))
        + row("Managers.html", "Profit by manager", "Each manager’s own figures", icon("chev", 18))
        + row("ReportCategories.html", "Expenses by category", "Where the money goes", icon("chev", 18))
        + row("ReportPay.html", "Wages sheet", "Earned, advances and still to pay per worker", icon("chev", 18))
        + row("Entries.html", "All entries", "Every income and expense in date order", icon("chev", 18)))
    body = (bar("Reports", action=period_chip().replace("period", "period dark", 1))
            + section("", summary) + section("Reports", links))
    page("Reports.html", "Reports", body, tab="reports", after=PERIOD_SHEET)

    def table(head, rows, foot):
        h = "".join(f'<th class="{"l" if i == 0 else ""}">{e(x)}</th>' for i, x in enumerate(head))
        b = "".join("<tr>" + "".join(f'<td class="{"l" if i == 0 else "num"}">{x}</td>' for i, x in enumerate(r)) + "</tr>" for r in rows)
        f = "".join(f'<td class="{"l" if i == 0 else "num"}">{x}</td>' for i, x in enumerate(foot))
        return f'<div class="card"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody><tfoot><tr>{f}</tr></tfoot></table></div>'

    export = (f'<div class="actions"><button class="btn small ghost" type="button" data-toast="PDF saved to Files">{icon("download", 18)} PDF</button>'
              f'<button class="btn small ghost" type="button" data-toast="Excel file saved to Files">{icon("download", 18)} Excel</button></div>')
    rows = []
    for p in sorted(PROJECTS, key=lambda p: -totals(of_project(p[0]))[2]):
        i, x, v = totals(of_project(p[0]))
        rows.append((f'<a href="Project-{p[0]}.html">{e(p[1])}</a><small>{e(first(MNAME[p[2]]))}</small>', money(i), money(x),
                     f'<span class="{tone(v)}">{signed(v)}</span>'))
    gi, gx, gv = totals([r for r in ENTRIES if r[0] is None])
    rows.append(("General, no project", money(gi), money(gx), f'<span class="{tone(gv)}">{signed(gv)}</span>'))
    body = (bar("Profit by project", back="Reports.html", action=period_chip().replace("period", "period dark", 1))
            + chips(["All managers"] + [first(n) for _, n in MANAGERS])
            + section("", table(["Project", "Income", "Expenses", "Profit"], rows,
                                ("Total", money(inc), money(exp), f'<span class="{tone(pr)}">{signed(pr)}</span>'))) + export)
    page("ReportProjects.html", "Report · profit by project", body, tab="reports", after=PERIOD_SHEET)

    cats = sorted(((sum(r[6] for r in ENTRIES if r[3] == "out" and r[4] == c), c) for c in EXPENSE_CATS), reverse=True)
    bars = "".join(
        f'<div class="rowi"><div class="main"><b>{e(c)}</b><div class="track big"><i style="width:{round(100 * v / cats[0][0])}%"></i></div></div>'
        f'<div class="amt num">{money(v)}<span>{round(100 * v / exp)}%</span></div></div>' for v, c in cats if v)
    body = (bar("Expenses by category", back="Reports.html", action=period_chip().replace("period", "period dark", 1))
            + chips(["All managers"] + [first(n) for _, n in MANAGERS])
            + section("", card(bars)) + f'<div class="note">Total expenses: {money(exp)} TJS.</div>' + export)
    page("ReportCategories.html", "Report · expenses by category", body, tab="reports", after=PERIOD_SHEET)

    rows, te, ta, tl = [], 0, 0, 0
    for w in WORKERS:
        earned, adv, paid, left = worker_pay(w[0])
        te, ta, tl = te + earned, ta + adv + paid, tl + left
        rows.append((f'<a href="Worker-{w[0]}.html">{e(w[1])}</a><small>{e(first(MNAME[w[2]]))}</small>', money(earned),
                     money(adv + paid), f'<span class="{"loss" if left < 0 else ""}">{signed(left) if left < 0 else money(left)}</span>'))
    body = (bar("Wages sheet", back="Reports.html", action=period_chip().replace("period", "period dark", 1))
            + section("", table(["Worker", "Earned", "Paid", "To pay"], rows, ("Total", money(te), money(ta), money(tl)))) + export)
    page("ReportPay.html", "Report · wages sheet", body, tab="reports", after=PERIOD_SHEET)

def toggle(on=True, locked=False):
    return f'<button type="button" class="toggle{" on" if on else ""}"{" disabled" if locked else ""} aria-pressed="{str(on).lower()}"><i></i></button>'

def build_settings():
    body = bar("Settings", back="Home.html") + section("", card(
        row("Business.html", BUSINESS, "Business name, currency", icon("chev", 18), ava="SM"))) + section("Set up", card(
        row("Users.html", "Users and roles", "Owner and 3 managers", icon("chev", 18))
        + row("Categories.html", "Categories", "6 expense, 2 income", icon("chev", 18))
        + row("Modules.html", "Modules", "Switch parts of the app on or off", icon("chev", 18))
        + row("Language.html", "Language", "English", icon("chev", 18)))) + section("This phone", card(
        row("Sync.html", "Sending and offline", "2 entries waiting", icon("chev", 18))
        + row("Welcome.html", "Sign out", "Farid Somonov · owner", icon("chev", 18)))) \
        + '<div class="note">Profuo 1.0 · a Tidycedar app</div>'
    page("Settings.html", "Settings", body, show_nav=False)

    body = bar("Business", back="Settings.html") + f"""<div class="section"><div class="card form">
  {field("Business name", f'<input type="text" value="{BUSINESS}">')}
  {field("Currency", select(["TJS, somoni", "UZS, sum", "KZT, tenge", "USD, dollar"]))}
  {field("Month starts on day", select(["1"] + [str(i) for i in range(2, 29)]))}
</div><div class="note">One business uses one currency. Changing it does not convert amounts already entered.</div></div>
<div style="flex:1"></div><button class="btn" type="button" data-toast="Saved" data-go="Settings.html">Save</button>"""
    page("Business.html", "Business settings", body, show_nav=False)

    users = row(None, "Farid Somonov", "Owner · sees everything", '<span class="tag">Owner</span>', ava="FS")
    for mid, name in MANAGERS:
        users += row("UserEdit.html", name, "Manager · own projects and workers", icon("chev", 18), ava=initials(name))
    body = (bar("Users and roles", back="Settings.html",
                action=f'<a class="icon-btn" href="UserEdit.html" aria-label="Add user">{icon("plus", 20)}</a>')
            + section("", card(users))
            + '<div class="note"><b>Owner</b> sees and edits everything. <b>Manager</b> sees and edits only their own projects, '
              'entries and workers. Workers do not sign in.</div>')
    page("Users.html", "Users and roles", body, show_nav=False)

    body = bar("New user", back="Users.html") + f"""<div class="section"><div class="card form">
  {field("Full name", '<input type="text" placeholder="Name and surname">')}
  {field("Phone number", '<input type="tel" inputmode="tel" placeholder="+992">')}
  {field("Role", select(["Manager", "Owner"]))}
  {field("Password", '<input type="text" value="Set a first password">')}
</div><div class="note">Give the phone number and password to the person. They can change the password after signing in.
Opened for an existing user, this screen also has Reset password and Remove access.</div></div>
<div style="flex:1"></div><button class="btn" type="button" data-toast="User saved" data-go="Users.html">Save user</button>"""
    page("UserEdit.html", "New or edit user", body, show_nav=False)

    def cat_rows(items):
        return "".join(f'<div class="field"><b>{e(c)}</b><span>{icon("edit", 16)}</span></div>' for c in items)
    body = (bar("Categories", back="Settings.html") + section("Expense categories", card(cat_rows(EXPENSE_CATS)
            + '<button class="field" type="button"><b class="gain">+ Add category</b><span></span></button>'))
            + section("Income categories", card(cat_rows(INCOME_CATS)
            + '<button class="field" type="button"><b class="gain">+ Add category</b><span></span></button>'))
            + '<div class="note">Wages and Client payment cannot be removed: the pay and client figures depend on them.</div>')
    page("Categories.html", "Categories", body, show_nav=False)

    mods = (f'<div class="field"><div><b>Projects</b><span class="blk">Income, expenses and profit per project</span></div>{toggle(True, True)}</div>'
            f'<div class="field"><div><b>Managers</b><span class="blk">Separate figures and access for each manager</span></div>{toggle(True)}</div>'
            f'<div class="field"><div><b>Workers and pay</b><span class="blk">Work records, advances and wages</span></div>{toggle(True)}</div>'
            f'<div class="field"><div><b>Client balances</b><span class="blk">Agreed price and what each client still owes</span></div>{toggle(True)}</div>')
    later = (f'<div class="field"><div><b>Stock</b><span class="blk">Materials in the workshop</span></div><span class="tag plain">Later</span></div>'
             f'<div class="field"><div><b>Customer debts</b><span class="blk">Sales on credit, without interest</span></div><span class="tag plain">Later</span></div>')
    body = (bar("Modules", back="Settings.html") + section("In use", card(mods)) + section("Not built yet", card(later))
            + '<div class="note">Switching a module off hides its screens and fields. The data is kept.</div>')
    page("Modules.html", "Modules", body, show_nav=False)

    body = bar("Language", back="Settings.html") + section("", """<div class="card" data-pick>
  <button class="field picked" type="button"><b>English</b><span>✓</span></button>
  <button class="field" type="button"><b>Русский</b><span></span></button>
  <button class="field" type="button"><b>Тоҷикӣ</b><span></span></button></div>""") \
        + '<div class="note">Each user chooses their own language. Category and project names stay as they were typed.</div>'
    page("Language.html", "Language", body, show_nav=False)

    waiting = (row("EntryDetail.html", "Glue and screws", f"Today, {day(TODAY)} · Materials · Kitchen set, Rudaki 45",
                   f'<div class="amt num">−380<span>waiting</span></div>')
               + row("EntryDetail.html", "Taxi to supplier", f"Today, {day(TODAY)} · Transport · No project",
                     f'<div class="amt num">−60<span>waiting</span></div>'))
    body = (bar("Sending and offline", back="Settings.html")
            + '<div class="banner warn">No internet connection. You can keep adding entries; they are saved on this phone.</div>'
            + section("Waiting to be sent · 2", card(waiting))
            + '<div class="actions"><button class="btn small" type="button" data-toast="Still offline. Will retry by itself.">Try now</button></div>'
            + '<div class="note">Last sent: today, 14:05. Entries are sent in the order they were made. '
              'The totals on other phones change only after sending.</div>')
    page("Sync.html", "Sending and offline", body, show_nav=False)

def build_states():
    body = (bar("Projects") + '<div class="skeleton">' + '<div class="sk-row"><i></i><i></i></div>' * 7 + '</div>')
    page("StateLoading.html", "State · loading", body, tab="projects")
    body = (bar("Projects") + '<div class="empty"><h3>Could not load</h3><p>Check the internet connection. '
            'What you saved on this phone is safe.</p><a class="btn" href="Projects.html">Try again</a></div>')
    page("StateError.html", "State · error", body, tab="projects")

# ------------------------------------------------------------------ board
GROUPS = [
    ("Sign in", ["Welcome.html", "SignIn.html"]),
    ("Owner: home and managers", ["Home.html", "Managers.html", "Manager-m1.html", "Manager-company.html", "Entries.html"]),
    ("Projects", ["Projects.html", "ProjectsClosed.html", "Project-p1.html", "Project-p9.html", "Project-p7.html", "ProjectEdit.html"]),
    ("Entries", ["Entry.html", "EntryDetail.html"]),
    ("People and pay", ["People.html", "Worker-w2.html", "Worker-w4.html", "Work.html", "Pay.html", "WorkerEdit.html"]),
    ("Reports", ["Reports.html", "ReportProjects.html", "ReportCategories.html", "ReportPay.html"]),
    ("Settings", ["Settings.html", "Business.html", "Users.html", "UserEdit.html", "Categories.html", "Modules.html", "Language.html"]),
    ("Manager’s view", ["HomeManager.html"]),
    ("States", ["ProjectsEmpty.html", "StateLoading.html", "StateError.html", "Sync.html"]),
]

def build_index():
    titles = dict(PAGES)
    n, secs = 0, []
    for g, files in GROUPS:
        cards = []
        for f in files:
            n += 1
            cards.append(f'<a class="bcard" href="{f}"><span class="frame"><iframe src="{f}" title="{e(titles[f])}" loading="lazy" tabindex="-1"></iframe></span>'
                         f'<span class="cap">{n} · {e(titles[f])}</span></a>')
        secs.append(f"<section><h2>{e(g)}</h2><div class='brow'>{''.join(cards)}</div></section>")
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>Profuo · App prototype</title>
<link href="https://fonts.googleapis.com/css2?family=Gabarito:wght@400;500;600;700&family=Nunito:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/app.css"></head>
<body class="board">
<header class="btop"><svg width="56" height="56" viewBox="0 0 256 256" aria-hidden="true"><rect width="256" height="256" rx="58" fill="#529917"/><g transform="translate(40.96 38) scale(0.68)">{CUP.format(c="#FFFFFF")}</g></svg>
<div><h1>Profuo · App prototype</h1><p>Clickable prototype with sample data. {len(PAGES)} screens; {n} shown here, the rest are reached by tapping.</p></div>
<div class="langs"><a class="on" href="index.html">English</a><a href="ru/index.html">Русский</a></div>
<a class="btn start" href="Welcome.html">Start the prototype →</a></header>
{''.join(secs)}
<footer>Sample data: an invented furniture workshop, December 2026, amounts in somoni. Fonts load from Google Fonts, so the first open needs an internet connection. Screens and data are generated by <code>_src/build.py</code>; the screen list and build notes are in <code>../screens.md</code>.</footer>
</body></html>
"""
    with open(os.path.join(OUT, "index.html"), "w") as fh:
        fh.write(doc)

def build_russian():
    """Translate every generated screen into ../ru/ (same file names, shared assets)."""
    ru = os.path.join(OUT, "ru")
    os.makedirs(ru, exist_ok=True)
    en_pick = '<button class="field picked" type="button"><b>English</b><span>✓</span></button>'
    ru_plain = '<button class="field" type="button"><b>Русский</b><span></span></button>'
    for fname in [p[0] for p in PAGES] + ["index.html"]:
        with open(os.path.join(OUT, fname)) as fh:
            doc = fh.read()
        doc = i18n_ru.translate_html(doc)
        doc = doc.replace('href="assets/', 'href="../assets/').replace('src="assets/', 'src="../assets/')
        # in the Russian build, Russian is the chosen language
        doc = doc.replace(en_pick, '<button class="field" type="button"><b>English</b><span></span></button>')
        doc = doc.replace(ru_plain, '<button class="field picked" type="button"><b>Русский</b><span>✓</span></button>')
        if fname == "Settings.html":
            doc = doc.replace("<span>English</span>", "<span>Русский</span>")
        if fname == "index.html":
            doc = doc.replace('<a class="on" href="index.html">English</a><a href="ru/index.html">Русский</a>',
                              '<a href="../index.html">English</a><a class="on" href="index.html">Русский</a>')
        with open(os.path.join(ru, fname), "w") as fh:
            fh.write(doc)
    if i18n_ru.MISSING:
        print("NOT TRANSLATED (add to i18n_ru.py):")
        for m in sorted(i18n_ru.MISSING):
            print("  ", repr(m))

def main():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    for f in ("app.css", "app.js"):
        shutil.copy(os.path.join(HERE, f), os.path.join(OUT, "assets", f))
    build_auth(); build_home(); build_home_manager(); build_projects(); build_project_pages(); build_project_edit()
    build_entry(); build_entry_detail(); build_entries(); build_managers(); build_people(); build_workers()
    build_worker_forms(); build_reports(); build_settings(); build_states(); build_index(); build_russian()
    inc, exp, pr = totals(ENTRIES)
    print(f"{len(PAGES)} screens written. Income {inc}, expenses {exp}, profit {pr}.")

if __name__ == "__main__":
    main()
