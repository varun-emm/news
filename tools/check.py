# Checks today's content before a commit (run from the repo root).
# usage: python3 tools/check.py [DATE]   (DATE defaults to today in Asia/Kolkata)
# Exits non-zero and lists every problem. Also refuses changes outside the content files.
import json, sys, re, glob, os, subprocess, datetime
from zoneinfo import ZoneInfo
day = sys.argv[1] if len(sys.argv) > 1 else datetime.datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat()
bad = []
def err(m): bad.append(m)
def load(p):
    try: return json.load(open(p))
    except Exception as e: err(f"{p}: not valid JSON ({e})"); return None

# 1. Content-only guard: only these paths may change (unless Varun asked for an app change).
ALLOWED = re.compile(r"^(news|more|fun|hindi|stories|fashion-week|tenders|mba)\.json$|^archive/[^/]+\.json$")
changed = subprocess.run(["git", "diff", "--name-only", "origin/main"], capture_output=True, text=True).stdout.split()
changed += subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], capture_output=True, text=True).stdout.split()
if os.environ.get("APP_CHANGE_APPROVED") != "1":
    for f in sorted(set(changed)):
        if not ALLOWED.search(f): err(f"not a content file, don't change it without Varun's OK: {f}")

def https(u, where):
    if not isinstance(u, str) or not u.startswith("https://"): err(f"{where}: url must start with https:// ({u!r})")
def imgcheck(x, where):
    if x.get("image"): https(x["image"].get("url"), where + " image")

# 2. news.json
news = load("news.json"); more = load("more.json"); fun = load("fun.json")
if news:
    if news.get("date") != day: err(f"news.json date is {news.get('date')}, expected {day}")
    secs = [s.get("section") for s in news.get("stories", [])]
    order = ["health", "money", "world", "india", "ai", "f1"]
    if secs != sorted(secs, key=order.index if all(s in order for s in secs) else (lambda s: 0)): err("news.json sections are out of order")
    need = {"health": (3, 99), "money": (5, 5), "world": (3, 3), "india": (3, 3), "ai": (3, 3), "f1": (1, 1)}
    for s, (lo, hi) in need.items():
        n = secs.count(s)
        if not lo <= n <= hi: err(f"news.json has {n} {s} stories (need {lo}{'' if lo == hi else '+' if hi == 99 else '-' + str(hi)})")
try:
    last = json.load(open("archive/index.json"))["days"][0]
    if last >= day: err(f"archive/index.json's newest day is {last}; it should be the previous edition's date, before {day}")
    elif not os.path.exists(f"archive/{last}.json"): err(f"archive/{last}.json is missing (archive the previous news.json under exactly that name)")
except Exception as e: err(f"archive/index.json unreadable ({e})")
ids = []
for f, d, key in (("news.json", news, "stories"), ("more.json", more, "stories"), ("fun.json", fun, "items")):
    if not d: continue
    cols = [x.get("color") for x in d.get(key, [])]
    if len(cols) != len(set(cols)): err(f"{f}: repeated colours")
    for x in d.get(key, []):
        ids.append(x.get("id")); https(x.get("url"), f"{f} {x.get('id')}"); imgcheck(x, f"{f} {x.get('id')}")
if len(ids) != len(set(ids)): err("ids repeat across news.json, more.json and fun.json")

# 3. fun.json fashion
if fun:
    if fun.get("date") != day: err(f"fun.json date is {fun.get('date')}, expected {day}")
    fash = [x for x in fun["items"] if x.get("type") == "fashion"]
    if not 6 <= len(fash) <= 8: err(f"fun.json has {len(fash)} fashion items (need 6-8; run tools/fashionday.py {day})")
    grp = lambda s: "GQ" if s.startswith("GQ") else "Esquire" if s.startswith("Esquire") else s
    from collections import Counter
    c = Counter(grp(x["source"]) for x in fash)
    if len(c) < 4 or (c and max(c.values()) > 2): err(f"fun.json fashion publishers break the rules: {dict(c)}")
    if any(not x.get("image") for x in fash): err("a fashion item has no image")
    if any(not isinstance(x.get("embed"), bool) for x in fun["items"]): err("every fun item needs an embed true/false (run tools/frame.py fun.json)")
    try:
        wk = json.load(open("fashion-week.json"))
        if sum(1 for x in wk["items"] if x["day"] == day and x.get("category") == "footwear") > 1: err("more than 1 footwear item today")
    except Exception: pass

# 4. hindi.json
h = load("hindi.json")
if h:
    if h.get("date") != day: err(f"hindi.json date is {h.get('date')}, expected {day}")
    his = []
    for lvl in ("basic", "acha", "bahut"):
        items = h.get("levels", {}).get(lvl, [])
        if len(items) != 24: err(f"hindi.json {lvl} has {len(items)} items (need 24)")
        for x in items:
            if not x.get("hi") or not x.get("en"): err(f"hindi.json {lvl}: empty hi/en")
            if re.search("[\u0900-\u097f]", x.get("hi", "") + x.get("en", "")): err(f"hindi.json {lvl}: Devanagari found")
            his.append(x.get("hi", "").strip().lower())
    if len(his) != len(set(his)): err("hindi.json has duplicate phrases")
    old = set()
    for f in sorted(glob.glob("archive/*-hindi.json"))[-7:]:
        for lv in json.load(open(f)).get("levels", {}).values(): old |= {x["hi"].strip().lower() for x in lv}
    rep = [x for x in his if x in old]
    if rep: err(f"hindi.json repeats {len(rep)} phrases from the last 7 days, e.g. {rep[0]!r}")

# 5. stories.json
st = load("stories.json")
if st:
    if st.get("date") != day: err(f"stories.json date is {st.get('date')}, expected {day}")
    circ = st.get("circles", [])
    if [c.get("id") for c in circ] != ["dynasty", "history"]: err("stories.json needs circles dynasty then history")
    old = set()
    for f in sorted(glob.glob("archive/*-stories.json"))[-14:]:
        for c in json.load(open(f)).get("circles", []): old |= {s.get("url") for s in c.get("slides", [])}
    for c in circ:
        sl = c.get("slides", [])
        if len(sl) != 5: err(f"stories.json {c.get('id')} has {len(sl)} slides (need 5)")
        if len({s.get("id") for s in sl}) != len(sl): err(f"stories.json {c.get('id')}: repeated slide ids")
        kinds = [s.get("kind") for s in sl]
        if kinds != sorted(kinds, key=lambda k: 0 if k == "latest" else 1) or any(k not in ("latest", "past") for k in kinds): err(f"stories.json {c.get('id')}: kinds must be latest first, then past")
        for s in sl:
            w = f"stories.json {s.get('id')}"
            if not s.get("label") or len(s["label"]) > 12: err(f"{w}: label missing or over 12 characters")
            if not s.get("title") or not s.get("source"): err(f"{w}: needs title and source")
            b = s.get("body", [])
            if not 3 <= len(b) <= 4 or any(not x.strip() for x in b): err(f"{w}: body needs 3-4 lines")
            https(s.get("url"), w); imgcheck(s, w)
            if s.get("url") in old: err(f"{w}: url used in the last 14 days")

# 6. tenders.json (only if changed)
if "tenders.json" in changed:
    t = load("tenders.json")
    try: before = len(json.loads(subprocess.run(["git", "show", "origin/main:tenders.json"], capture_output=True, text=True).stdout)["tenders"])
    except Exception: before = 0
    if t:
        ts = t.get("tenders", [])
        if len(ts) < before: err(f"tenders.json shrank from {before} to {len(ts)}; never delete tenders")
        if len({x.get("id") for x in ts}) != len(ts): err("tenders.json: repeated ids")
        for x in ts:
            w = f"tender {x.get('id')}"
            if x.get("checked") is not True: err(f"{w}: not checked by hand")
            for k in ("state", "name", "desc"):
                if not x.get(k): err(f"{w}: missing {k}")
            e = x.get("estimate")
            if not x.get("value") and not (e and isinstance(e.get("low"), (int, float)) and isinstance(e.get("high"), (int, float)) and e["low"] <= e["high"] and e.get("basis")):
                err(f"{w}: needs a value or an estimate")
            https(x.get("url"), w)

# 7. mba.json (once the MBA deck exists)
if os.path.exists("mba.json"):
    m = load("mba.json")
    if m and m.get("date") != day: err(f"mba.json date is {m.get('date')}, expected {day}")

if bad:
    print("PROBLEMS:"); [print(" -", b) for b in bad]; sys.exit(1)
print(f"OK: content for {day} passes all checks")
