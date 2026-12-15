# usage: python3 tools/tenders.py [YYYY-MM-DD]
# Finds medical-furniture tenders across India on Bid Detail's public listing pages (no login),
# keeps only patient furniture (beds, stretchers, trolleys, couches, lockers...) and office furniture
# for hospitals / health institutions, reads each new tender's detail page, and ADDS them to tenders.json.
# Tenders are never dropped. New ones get a best-guess "state" and a plain "desc"; the build should
# check both by hand (the tool prints them) before committing.
import json, re, html, sys, os, time, datetime, urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
BASE = "https://www.biddetail.com"
KEYS = ["hospital-furniture", "medical-furniture", "hospital-furniture-and-equipment", "hospital-bed", "fowler-bed",
        "icu-bed", "patient-bed", "stretcher-trolley", "patient-trolley", "examination-table", "bedside-locker",
        "examination-couch", "hospital-trolley", "delivery-bed", "ot-table", "wheel-chair", "office-furniture", "furniture"]
FURN = re.compile(r"furniture|\bbeds?\b|fowler|stretcher|troll(?:e)?y|couch|locker|examination table|\bot table|delivery table|"
                  r"wheel ?chair|almirah|cupboard|\bchairs?\b|\btables?\b|cabinet|rack|bench|stool|cot\b|cradle|mattress", re.I)
HEALTH = re.compile(r"hospital|health|medical|ayush|ayurved|homoeo|unani|esic|employees state insurance|aiims|\bnhm\b|dispensar|"
                    r"\bphc\b|\bchc\b|clinic|nursing|\bicu\b|fowler|patient|stretcher|dialysis|medicine|pgimer|institute of medical|"
                    r"sanatorium|maternity|trauma|cancer|cardiology|leprosy|tb\b|medical college|dental|drug", re.I)
SKIP = re.compile(r"auction|repair|maintenance|\bamc\b|bed ?sheet|linen|scrap|\broad\b|construction|civil work|electrical|cleaning|"
                  r"dead stock|unserviceable|medicines?\b|surgical items|hardware items|disposal|bus(es)?\b|plumbing|stationery|veterinar|"
                  r"laborator|autoclave|waiting area|airport", re.I)
STATES = ["Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh", "Goa", "Gujarat", "Haryana", "Himachal Pradesh",
          "Jharkhand", "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", "Mizoram", "Nagaland",
          "Odisha", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura", "Uttar Pradesh", "Uttarakhand",
          "West Bengal", "Delhi", "Jammu and Kashmir", "Ladakh", "Puducherry", "Chandigarh", "Andaman and Nicobar"]
HINTS = {"orissa": "Odisha", "odisha": "Odisha", "cuttack": "Odisha", "bhubaneswar": "Odisha", "paradip": "Odisha",
         "kolkata": "West Bengal", "shilpa bhavan": "West Bengal", "wbidc": "West Bengal", "mumbai": "Maharashtra",
         "nashik": "Maharashtra", "bhandara": "Maharashtra", "pune": "Maharashtra", "nagpur": "Maharashtra",
         "ahmedabad": "Gujarat", "vadodara": "Gujarat", "surat": "Gujarat", "u n mehta": "Gujarat", "gandhinagar": "Gujarat",
         "bengaluru": "Karnataka", "bangalore": "Karnataka", "mysuru": "Karnataka", "mangalore": "Karnataka", "mandya": "Karnataka",
         "chennai": "Tamil Nadu", "madurai": "Tamil Nadu", "coimbatore": "Tamil Nadu", "hyderabad": "Telangana",
         "tirupati": "Andhra Pradesh", "tirumala": "Andhra Pradesh", "visakhapatnam": "Andhra Pradesh", "hindustan shipyard": "Andhra Pradesh",
         "lucknow": "Uttar Pradesh", "ram manohar lohia institute": "Uttar Pradesh", "kanpur": "Uttar Pradesh", "bareilly": "Uttar Pradesh",
         "jaipur": "Rajasthan", "kota": "Rajasthan", "mbs hospital": "Rajasthan", "rtpp": "Rajasthan", "chouhtan": "Rajasthan", "barmer": "Rajasthan",
         "gwalior": "Madhya Pradesh", "bhopal": "Madhya Pradesh", "indore": "Madhya Pradesh", "patna": "Bihar", "ranchi": "Jharkhand",
         "shimla": "Himachal Pradesh", "dehradun": "Uttarakhand", "srinagar": "Jammu and Kashmir", "jammu": "Jammu and Kashmir",
         "guwahati": "Assam", "imphal": "Manipur", "siraspur": "Delhi", "new delhi": "Delhi", "thiruvananthapuram": "Kerala",
         "kannur": "Kerala", "kozhikode": "Kerala", "raipur": "Chhattisgarh", "chandigarh": "Chandigarh", "panaji": "Goa"}

def get(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception:
            if i == tries - 1: raise
            time.sleep(3 * (i + 1))

def text(t):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    x = html.unescape(re.sub(r"<[^>]+>", "\n", t)); x = re.sub(r"[ \t]+", " ", x)
    return [l.strip() for l in x.split("\n") if l.strip()]

def listing(slug):
    t = get(f"{BASE}/india/{slug}-tenders")
    links = {}
    for m in re.finditer(r'href="(/latest-tenders/(\d+)\$[0-9a-f-]+)"', t): links.setdefault(m.group(2), BASE + m.group(1))
    L = text(t)
    try: L = L[L.index("Live Tender") + 1: L.index("Filter Tenders")]
    except ValueError: return []
    out, cur = [], []
    for l in L:
        if re.fullmatch(r"\d+\.", l):
            if cur: out.append(cur)
            cur = []
        else: cur.append(l)
    if cur: out.append(cur)
    res = []
    for c in out:
        c = [x for x in c if x not in ("Plz Refer Document", "Southern Asia")]
        tid = next((x for x in reversed(c) if re.fullmatch(r"\d{8,}", x)), None)
        close = next((x for x in c if re.fullmatch(r"\d{2} [A-Z][a-z]{2} \d{4}", x)), "")
        if not tid or tid not in links or len(c) < 2: continue
        org = re.sub(r",\s*Southern Asia.*$", "", c[0]).strip()
        title = " ".join(x for x in c[1:] if x not in (tid, close) and not re.fullmatch(r"[\d,]+", x))
        res.append(dict(tid=tid, org=org, title=title, closes=close, url=links[tid]))
    return res

def detail(url):
    L = text(get(url)); d = {}
    def after(lab):
        try: return L[L.index(lab) + 1]
        except ValueError: return ""
    d["value"] = after("Tender Value"); d["published"] = after("Publish Date"); d["closes"] = after("Last Date of Bid Submission")
    d["address"] = after("Address"); d["contact"] = after("Contact Person"); d["brief"] = after("Tender Brief")
    try:
        i = L.index("Work Detail"); d["work"] = " ".join(L[i + 1: L.index("Contact Information")])
    except ValueError: d["work"] = ""
    if d["value"].lower().startswith("plz"): d["value"] = ""
    return d

def guess_state(*parts):
    s = " ".join(parts).lower()
    for st in STATES:
        if st.lower() in s: return st
    if "j&k" in s or "jammu and kashmir" in s: return "Jammu and Kashmir"
    for k, v in HINTS.items():
        if k in s: return v
    return ""

def iso(d):
    try: return datetime.datetime.strptime(d, "%d %b %Y").date().isoformat()
    except Exception: return ""

LEAD = re.compile(r"^(short dated tender - )?(corrigendum ?: ?)?(bids are invited for|tender for|quotation for)\s*", re.I)
def clean(x):
    x = LEAD.sub("", x.strip(" .,-"))
    x = re.sub(r"\s*\((?:Q\d|V\d)\)", "", x)
    x = re.sub(r"\s+-\s+(refer specification|.*with installation)$", "", x, flags=re.I)
    return x.strip(" .,-")

def items_of(work, title):
    # the work line lists the items after the tender's own name: "Tender for X , X , Item 1 , Item 2"
    parts = [clean(p) for p in re.split(r"\s+,\s+|\s*,\s*(?=[A-Z])", work or "")]
    t0 = clean(title).lower()
    out = []
    for p in parts:
        if not p or len(p) < 3: continue
        pl = p.lower()
        if pl == t0 or re.fullmatch(r"(supply of )?hospital furniture ?(and|&) ?equipment|supply of hospital furniture", pl) or pl.startswith("cmc rate"): continue
        if len(p) > 70: p = p[:67].rsplit(" ", 1)[0] + "…"
        if pl not in (o.lower() for o in out): out.append(p)
    return out[:14]

def describe(items):
    if not items: return "The item list is in the tender document."
    head = ", ".join(items[:4])
    return head + (f" and {len(items) - 4} more item{'s' if len(items) > 5 else ''}." if len(items) > 4 else ".")

def main():
    today = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    path = "tenders.json"
    db = json.load(open(path)) if os.path.exists(path) else {"tenders": []}
    # "rejected" holds tender ids a person (or the build) ruled out, so they never come back
    have = {t["tid"] for t in db["tenders"]} | set(db.get("rejected", []))
    found = {}
    for k in KEYS:
        try:
            for r in listing(k): found.setdefault(r["tid"], r)
        except Exception as e: print("skip", k, e)
        time.sleep(1)
    new = []
    for tid, r in found.items():
        if tid in have: continue
        blob = r["org"] + " " + r["title"]
        if SKIP.search(blob) or not FURN.search(blob) or not HEALTH.search(blob): continue
        try: d = detail(r["url"]); time.sleep(1)
        except Exception as e: print("detail fail", tid, e); d = {}
        work = d.get("work") or r["title"]
        t = dict(id=f"t{tid}", tid=tid, state=guess_state(r["org"], r["title"], work, d.get("address", "")),
                 org=r["org"].title() if r["org"].islower() else r["org"], title=r["title"], name=clean(r["title"]), items=items_of(work, r["title"]),
                 work=work, value=d.get("value", ""),
                 published=iso(d.get("published", "")), closes=iso(d.get("closes") or r["closes"]),
                 address=d.get("address", ""), url=r["url"], source="Bid Detail", found=today)
        t["desc"] = describe(t["items"])
        new.append(t)
    db["tenders"] = new + db["tenders"]
    db["lastSearched"] = today
    open(path, "w").write(json.dumps(db, ensure_ascii=False, indent=1) + "\n")
    print(f"{len(found)} listed, {len(new)} new, {len(db['tenders'])} total")
    for t in new: print(f"NEW {t['tid']} | {t['state'] or '??'} | {t['org']} | {t['title'][:110]} | {t['value']} | closes {t['closes']} | {t['address'][:60]}")

if __name__ == "__main__":
    main()
