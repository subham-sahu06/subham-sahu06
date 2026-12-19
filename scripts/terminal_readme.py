#!/usr/bin/env python3
"""Builds the red pixel 'terminal' SVG cards for the profile README.

Runs daily in GitHub Actions. Reads public data through the GitHub GraphQL API
and writes SVGs to assets/terminal/. Use --mock to build a local preview.
"""
import io, json, math, os, random, sys, urllib.request, datetime as dt
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "subham-sahu06")
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "terminal")
W = 840
BG, PANEL, LINE = "#0a0a0a", "#120606", "#2b0d0d"
RED, RED2, RED3, RED4 = "#ff3b3b", "#d12a2a", "#8f1c1c", "#4a1010"
DIM, TXT, MUTED = "#3a1212", "#f2f2f2", "#8a8a8a"
SHADES = ["#1c0909", "#5a1414", "#9e1f1f", "#d42a2a", "#ff4a4a"]
FONT = "'JetBrains Mono','Fira Code','Cascadia Code',Consolas,'DejaVu Sans Mono',monospace"

# ------------------------------------------------------------------ data
Q = """query($u:String!){user(login:$u){name avatarUrl location
 contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions
  contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
 pullRequests{totalCount} issues{totalCount}
 repositories(ownerAffiliations:OWNER,first:100,isFork:false){totalCount nodes{stargazerCount
  languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}
 pinnedItems(first:4,types:REPOSITORY){nodes{... on Repository{name description url stargazerCount
  owner{login} primaryLanguage{name} repositoryTopics(first:4){nodes{topic{name}}}}}}}}"""

def fetch():
    tok = os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": Q, "variables": {"u": USER}}).encode(),
        headers={"Authorization": f"bearer {tok}", "User-Agent": "terminal-readme"})
    d = json.load(urllib.request.urlopen(req, timeout=60))
    if "errors" in d: raise SystemExit(d["errors"])
    return d["data"]["user"]

def mock():
    random.seed(4); today = dt.date.today(); start = today - dt.timedelta(days=364 + today.weekday() + 1)
    weeks, day = [], start
    while day <= today:
        wk = []
        for _ in range(7):
            if day <= today:
                c = 0 if random.random() < 0.25 else int(random.expovariate(0.25))
                wk.append({"date": day.isoformat(), "contributionCount": c})
            day += dt.timedelta(days=1)
        weeks.append({"contributionDays": wk})
    tot = sum(x["contributionCount"] for w in weeks for x in w["contributionDays"])
    return {"name": "Subham Sahu", "avatarUrl": None, "location": "Berhampur, Odisha",
        "contributionsCollection": {"totalCommitContributions": 1120, "totalPullRequestContributions": 64,
            "totalIssueContributions": 23, "contributionCalendar": {"totalContributions": tot, "weeks": weeks}},
        "pullRequests": {"totalCount": 64}, "issues": {"totalCount": 31},
        "repositories": {"totalCount": 24, "nodes": [{"stargazerCount": 2, "languages": {"edges": [
            {"size": 900, "node": {"name": "Python"}}, {"size": 420, "node": {"name": "C"}},
            {"size": 200, "node": {"name": "JavaScript"}}, {"size": 120, "node": {"name": "Shell"}},
            {"size": 60, "node": {"name": "HTML"}}]}}] * 3},
        "pinnedItems": {"nodes": [
            {"name": "sentinel-fovea-2.5d", "owner": {"login": USER}, "url": "#", "stargazerCount": 3,
             "description": "Tactical UGV perception and control console with a foveated 2.5D LiDAR grid and a live dashboard.",
             "primaryLanguage": {"name": "Python"}, "repositoryTopics": {"nodes": [{"topic": {"name": n}} for n in ["ros2", "onnx", "threejs"]]}},
            {"name": "osdag-secure-login-system", "owner": {"login": USER}, "url": "#", "stargazerCount": 1,
             "description": "Secure login and file-access system with FastAPI + PostgreSQL and an Appwrite backend.",
             "primaryLanguage": {"name": "Python"}, "repositoryTopics": {"nodes": [{"topic": {"name": n}} for n in ["fastapi", "postgresql"]]}},
            {"name": "AI-Trade-manager", "owner": {"login": USER}, "url": "#", "stargazerCount": 0,
             "description": "A Python project that applies AI to trading workflows to manage and analyse trades.",
             "primaryLanguage": {"name": "Python"}, "repositoryTopics": {"nodes": []}},
            {"name": "AuralisOS", "owner": {"login": "Swatikantamishra8"}, "url": "#", "stargazerCount": 12,
             "description": "Lightweight Linux desktop OS. I maintain it and mentor it for KWoC 2026.",
             "primaryLanguage": {"name": "C"}, "repositoryTopics": {"nodes": []}}]}}

# ------------------------------------------------------------------ helpers
def svg(h, body, extra_css=""):
    css = f"""text{{font-family:{FONT}}}
.fade{{animation:fi .5s ease both}}
@keyframes fi{{from{{opacity:0}}to{{opacity:1}}}}
.blink{{animation:bl 1.1s steps(1) infinite}}@keyframes bl{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.fade{{animation:none}}.blink{{animation:none}}}}
{extra_css}"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
            f'<style>{css}</style><rect width="{W}" height="{h}" rx="10" fill="{BG}" stroke="{LINE}"/>{body}</svg>')

def head(y, word, cmd):
    return (f'<rect x="24" y="{y-11}" width="10" height="10" fill="{RED}"/>'
            f'<text x="42" y="{y}" fill="{TXT}" font-size="15" font-weight="700">{word}</text>'
            f'<text x="{48+len(word)*9.5:.0f}" y="{y}" fill="{MUTED}" font-size="12">{escape(cmd)}</text>')

def t(x, y, s, fill=TXT, size=12, weight=400, anchor="start", cls="", delay=None):
    st = f' style="animation-delay:{delay:.2f}s"' if delay is not None else ""
    c = f' class="{cls}"' if cls else ""
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"{c}{st}>{escape(str(s))}</text>'

def fmt(n):
    return f"{n/1000:.1f}k" if n >= 10000 else f"{n:,}"

# 5x7 pixel font
GLYPH = {
 "S": ["01111","10000","10000","01110","00001","00001","11110"],
 "U": ["10001","10001","10001","10001","10001","10001","01110"],
 "B": ["11110","10001","10001","11110","10001","10001","11110"],
 "H": ["10001","10001","10001","11111","10001","10001","10001"],
 "A": ["01110","10001","10001","11111","10001","10001","10001"],
 "M": ["10001","11011","10101","10101","10001","10001","10001"],
}

# ------------------------------------------------------------------ cards
def header(u):
    random.seed(7); body = []; cell = 5; n = 44; ox, oy = 28, 34
    grid = None
    if u.get("avatarUrl"):
        try:
            from PIL import Image, ImageOps
            raw = urllib.request.urlopen(u["avatarUrl"] + "&s=200", timeout=30).read()
            im = ImageOps.autocontrast(Image.open(io.BytesIO(raw)).convert("L").resize((n, n), Image.LANCZOS), cutoff=2)
            grid = [[im.getpixel((x, y)) / 255 for x in range(n)] for y in range(n)]
        except Exception as e:
            print("avatar skipped:", e)
    if grid is None:  # fallback: abstract pixel silhouette
        cx, cy = n / 2, n / 2.3
        grid = [[max(0, 1 - math.hypot((x-cx)/12, (y-cy)/14)) * 1.2 if y < 30 else
                 (0.55 if abs(x-cx) < (y-22) * 0.9 else 0) for x in range(n)] for y in range(n)]
    for y in range(n):
        for x in range(n):
            v = grid[y][x]
            if v < 0.12: continue
            col = SHADES[min(4, int(v * 5))]
            d = 0.2 + (y * 0.018) + random.random() * 0.35
            body.append(f'<rect class="fade" style="animation-delay:{d:.2f}s" x="{ox+x*cell}" y="{oy+y*cell}" width="{cell-1}" height="{cell-1}" fill="{col}"/>')
    # pixel name
    px, gx, gy = 11, 290, 70
    for i, ch in enumerate("SUBHAM"):
        for r, row in enumerate(GLYPH[ch]):
            for c, bit in enumerate(row):
                if bit == "1":
                    d = 0.9 + i * 0.12 + random.random() * 0.25
                    body.append(f'<rect class="fade" style="animation-delay:{d:.2f}s" x="{gx+i*6*px+c*px}" y="{gy+r*px}" width="{px-2}" height="{px-2}" fill="{RED}"/>')
    body.append(t(290, 180, "AI & ML engineer in the making · open-source maintainer", TXT, 14, 700, cls="fade", delay=1.9))
    body.append(t(290, 204, "C · Python · Linux printing stack · LLMs", MUTED, 12, cls="fade", delay=2.1))
    body.append(f'<rect class="fade" style="animation-delay:2.3s" x="290" y="222" width="8" height="8" fill="{RED}"/>')
    body.append(t(304, 230, "Berhampur, Odisha, India", MUTED, 12, cls="fade", delay=2.3))
    body.append(t(290, 262, "subham@github:~$", RED, 13, 700, cls="fade", delay=2.5))
    body.append(f'<rect class="blink" x="430" y="251" width="9" height="15" fill="{RED}"/>')
    return svg(290, "".join(body))

COMMITS = [  # newest first, all true facts
 ("HEAD -> main", "presenting paper 394 at ICMIB 2026, Cuttack", "Dec 2026"),
 ("", "mentoring AuralisOS for KWoC 2026", "Dec 2026"),
 ("", "maintainer of OpenPrinting legacy-drivers", "2026"),
 ("", "18 PRs merged across OpenPrinting (cups, cpdb-libs, ...)", "2026"),
 ("", "publicity coordinator, IEEE Student Branch NIST", "2025"),
 ("", "init: CSE (AI & ML) student, NIST University", "2024"),
]

def about(_u):
    random.seed(2); b = [head(34, "about", "git log --graph --oneline")]; y0 = 72
    b.append(f'<line x1="40" y1="{y0}" x2="40" y2="{y0+34*(len(COMMITS)-1)}" stroke="{RED3}" stroke-width="2"/>')
    for i, (ref, msg, when) in enumerate(COMMITS):
        y = y0 + i * 34; d = 0.25 + i * 0.22; h = "%07x" % random.getrandbits(28)
        b.append(f'<circle class="fade" style="animation-delay:{d:.2f}s" cx="40" cy="{y}" r="6" fill="{BG}" stroke="{RED}" stroke-width="2"/>')
        b.append(t(60, y + 4, h, RED2, 12, cls="fade", delay=d))
        x = 124
        if ref:
            b.append(t(x, y + 4, f"({ref})", RED, 12, 700, cls="fade", delay=d)); x += len(ref) * 7.3 + 22
        b.append(t(x, y + 4, msg, TXT if i == 0 or msg.startswith("init") is False else TXT, 12, 700 if msg.startswith("init") else 400, cls="fade", delay=d))
        b.append(t(W - 28, y + 4, when, MUTED, 11, anchor="end", cls="fade", delay=d))
    return svg(y0 + 34 * len(COMMITS) - 6, "".join(b))

STACK = [("Py", "Python"), ("C", "C"), ("C++", "C++"), ("Jv", "Java"), ("JS", "JavaScript"),
         ("Pt", "PyTorch"), ("Cv", "OpenCV"), ("Fa", "FastAPI"), ("Pg", "PostgreSQL"), ("R2", "ROS 2"),
         ("Ox", "ONNX"), ("Lx", "Linux"), ("Git", "Git"), ("Dk", "Docker"), ("$_", "Bash")]

def stack(_u):
    b = [head(34, "stack", f"ls ~/stack | wc -l   {len(STACK)}")]
    per, tw, th, gap = 8, 89, 66, 10; x0 = (W - (per * tw + (per - 1) * gap)) / 2
    for i, (ab, name) in enumerate(STACK):
        r, c = divmod(i, per); x = x0 + c * (tw + gap); y = 56 + r * (th + gap); d = 0.2 + i * 0.06
        b.append(f'<g class="fade" style="animation-delay:{d:.2f}s"><rect x="{x:.0f}" y="{y}" width="{tw}" height="{th}" rx="6" fill="{PANEL}" stroke="{RED4}"/>'
                 f'<text x="{x+tw/2:.0f}" y="{y+32}" fill="{RED}" font-size="20" font-weight="800" text-anchor="middle">{escape(ab)}</text>'
                 f'<text x="{x+tw/2:.0f}" y="{y+53}" fill="{MUTED}" font-size="10" text-anchor="middle">{escape(name)}</text></g>')
    rows = math.ceil(len(STACK) / per)
    return svg(56 + rows * (th + gap) + 12, "".join(b))

def stats(u):
    cc = u["contributionsCollection"]; repos = u["repositories"]
    stars = sum(r["stargazerCount"] for r in repos["nodes"])
    vals = [("commits", cc["totalCommitContributions"]), ("PRs", u["pullRequests"]["totalCount"]),
            ("issues", u["issues"]["totalCount"]), ("stars", stars), ("repos", repos["totalCount"])]
    b = [head(34, "stats", "gh api user --jq '.stats'")]; base = 218; cell = 10; top = max(math.log10(v + 1) for _, v in vals) or 1
    for i, (lab, v) in enumerate(vals):
        x = 40 + i * 74; n = max(1, round(math.log10(v + 1) / top * 11))
        for k in range(n):
            d = 0.2 + i * 0.12 + k * 0.04
            b.append(f'<rect class="fade" style="animation-delay:{d:.2f}s" x="{x}" y="{base-(k+1)*(cell+2)}" width="46" height="{cell}" fill="{SHADES[min(4,1+k//3)]}"/>')
        b.append(t(x + 23, base - n * (cell + 2) - 8, fmt(v), TXT, 13, 700, "middle", "fade", 0.3 + i * 0.12 + n * 0.04))
        b.append(t(x + 23, base + 18, lab, MUTED, 11, anchor="middle"))
    # languages 10x10 grid
    agg = {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]: agg[e["node"]["name"]] = agg.get(e["node"]["name"], 0) + e["size"]
    top5 = sorted(agg.items(), key=lambda kv: -kv[1])[:5]; tot = sum(v for _, v in top5) or 1
    cells, pal = [], ["#ff4a4a", "#d42a2a", "#9e1f1f", "#6e1818", "#4a1010"]
    for i, (_, v) in enumerate(top5): cells += [i] * round(v / tot * 100)
    cells = (cells + [len(top5) - 1] * 100)[:100]; gx, gy = 450, 70
    b.append(t(gx, 60, "languages", MUTED, 11))
    for k, ci in enumerate(cells):
        r, c = divmod(k, 10)
        b.append(f'<rect class="fade" style="animation-delay:{0.4+k*0.012:.2f}s" x="{gx+c*15}" y="{gy+r*15}" width="13" height="13" fill="{pal[ci]}"/>')
    for i, (name, v) in enumerate(top5):
        y = gy + 12 + i * 26
        b.append(f'<rect x="{gx+170}" y="{y-10}" width="11" height="11" fill="{pal[i]}"/>')
        b.append(t(gx + 190, y, name, TXT, 12)); b.append(t(W - 28, y, f"{v/tot*100:.1f}%", MUTED, 12, anchor="end"))
    return svg(250, "".join(b))

FREEZE_FILE = os.environ.get("STREAK_FREEZES", os.path.join(os.path.dirname(__file__), "streak_freezes.json"))

def load_freezes():
    """Same freeze list as scripts/streak_card.py: a JSON list of YYYY-MM-DD dates
    (or an object holding that list under "freezes" / "dates")."""
    try:
        with open(FREEZE_FILE) as f:
            d = json.load(f)
    except (OSError, ValueError):
        return frozenset()
    if isinstance(d, dict):
        d = d.get("freezes") or d.get("dates") or [k for k in d if len(k) >= 10 and k[4] == "-"]
    out = set()
    for x in d:  # items can be "YYYY-MM-DD" or {"date": "YYYY-MM-DD", "reason": "..."}
        if isinstance(x, dict): x = x.get("date", "")
        out.add(str(x)[:10])
    return frozenset(out)

def streak(u):
    cal = u["contributionsCollection"]["contributionCalendar"]; weeks = cal["weeks"][-53:]
    days = [d for w in weeks for d in w["contributionDays"]]
    cnt = {d["date"]: d["contributionCount"] for d in days}
    fz = load_freezes(); today = dt.date.today()
    # current streak: today may still be empty; a frozen day keeps the streak alive
    cur = used = 0; d = today
    if cnt.get(d.isoformat(), 0) == 0 and d.isoformat() not in fz:
        d -= dt.timedelta(days=1)
    while cnt.get(d.isoformat(), 0) > 0 or d.isoformat() in fz:
        active = cnt.get(d.isoformat(), 0) > 0
        cur += active; used += not active  # a freeze bridges the gap but is not counted as a streak day
        d -= dt.timedelta(days=1)
    best = run = 0
    for x in days:
        if x["contributionCount"] > 0: run += 1
        elif x["date"] not in fz: run = 0
        best = max(best, run)
    best = max(best, cur)
    mx = max((x["contributionCount"] for x in days), default=1) or 1
    b = [head(34, "streak", "git log --since='1 year' | wc -l")]; cell, x0, y0 = 11, 52, 74
    for i, nme in enumerate(["Mon", "", "Wed", "", "Fri", "", ""]):
        if nme: b.append(t(20, y0 + i * (cell + 3) + 9, nme, MUTED, 9))
    last = None
    for wi, w in enumerate(weeks):
        for x in w["contributionDays"]:
            day = dt.date.fromisoformat(x["date"]); r = day.weekday()
            if (day.day <= 7 and day.month != last and r == 0) or (wi == 0 and last is None):
                b.append(t(x0 + wi * (cell + 3), y0 - 8, day.strftime("%b"), MUTED, 9)); last = day.month
            c = x["contributionCount"]; lvl = 0 if c == 0 else 1 + min(3, int(c / mx * 4))
            frozen = c == 0 and x["date"] in fz
            stroke = ' stroke="#7fd3ff" stroke-width="1.2"' if frozen else ""
            b.append(f'<rect class="fade" style="animation-delay:{0.15+wi*0.025:.2f}s" x="{x0+wi*(cell+3)}" y="{y0+r*(cell+3)}" width="{cell}" height="{cell}" rx="2" fill="{SHADES[lvl]}"{stroke}/>')
    yb = y0 + 7 * (cell + 3) + 34
    plural = lambda n: f"{n} day" + ("" if n == 1 else "s")
    for i, (big, small) in enumerate([(fmt(cal["totalContributions"]), "contributions this year"),
                                      (plural(cur), "current streak"), (plural(best), "longest streak")]):
        x = 52 + i * 260
        b.append(t(x, yb, big, RED, 22, 800, cls="fade", delay=1.4 + i * 0.15))
        b.append(t(x, yb + 18, small, MUTED, 11, cls="fade", delay=1.4 + i * 0.15))
    if used:
        b.append(t(312, yb + 34, f"\u2744 {used} freeze day{'s' if used != 1 else ''} used", "#7fd3ff", 10, cls="fade", delay=1.7))
    return svg(yb + 46 if used else yb + 36, "".join(b))

def projects(u):
    items = [p for p in u["pinnedItems"]["nodes"] if p][:4]
    b = [head(34, "projects", "gh repo list --pinned")]; cw, ch = 386, 112
    for i, p in enumerate(items):
        r, c = divmod(i, 2); x = 24 + c * (cw + 20); y = 56 + r * (ch + 16); d = 0.2 + i * 0.15
        desc = (p.get("description") or "").strip(); words, lines, cur = desc.split(), [], ""
        for wd in words:
            if len(cur) + len(wd) + 1 > 52: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        if cur: lines.append(cur)
        lines = lines[:2]
        tags = [p["primaryLanguage"]["name"]] if p.get("primaryLanguage") else []
        tags += [n["topic"]["name"] for n in p["repositoryTopics"]["nodes"]][:3]
        owner = "" if p["owner"]["login"] == USER else p["owner"]["login"] + "/"
        g = [f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="{PANEL}" stroke="{RED4}"/>',
             f'<rect x="{x+16}" y="{y+15}" width="10" height="12" rx="2" fill="none" stroke="{MUTED}"/>',
             t(x + 34, y + 26, owner + p["name"], RED, 13, 700),
             t(x + cw - 16, y + 26, f"★ {p['stargazerCount']}", MUTED, 11, anchor="end")]
        for k, ln in enumerate(lines): g.append(t(x + 16, y + 50 + k * 16, ln, "#cfcfcf", 11))
        tx = x + 16
        for tg in tags:
            wpx = len(tg) * 6.6 + 14
            g.append(f'<rect x="{tx:.0f}" y="{y+ch-28}" width="{wpx:.0f}" height="17" rx="3" fill="{RED4}"/>')
            g.append(t(tx + 7, y + ch - 16, tg, "#ffd0d0", 10)); tx += wpx + 6
        b.append(f'<g class="fade" style="animation-delay:{d:.2f}s">{"".join(g)}</g>')
    rows = max(1, math.ceil(len(items) / 2))
    return svg(56 + rows * (ch + 16) + 8, "".join(b))

def footer(_u):
    today = dt.datetime.now(dt.timezone.utc).strftime("%d %b %Y, %H:%M UTC"); n = 40
    b = [t(24, 36, "$ git push origin main", TXT, 14, 700),
         t(24, 60, "Writing objects: 100% (2,400/2,400), done.", MUTED, 12, cls="fade", delay=2.4)]
    for i in range(n):
        b.append(f'<rect class="fade" style="animation-delay:{0.2+i*0.05:.2f}s" x="{24+i*19.6:.1f}" y="76" width="16" height="12" fill="{RED if i%7 else RED2}"/>')
    b.append(t(W - 24, 110, f"auto-updated {today}", MUTED, 10, anchor="end"))
    return svg(124, "".join(b))

def main():
    u = mock() if "--mock" in sys.argv else fetch()
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("header", header), ("about", about), ("stack", stack), ("stats", stats),
                     ("streak", streak), ("projects", projects), ("footer", footer)]:
        with open(os.path.join(OUT, name + ".svg"), "w") as f: f.write(fn(u))
        print("wrote", name)

if __name__ == "__main__":
    main()
