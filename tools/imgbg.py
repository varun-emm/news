# Edge colour for fashion photos, so the app can show the whole picture (no crop) and fill
# the leftover space with a colour taken from the picture's own border.
# usage: python3 tools/imgbg.py FILE.json [...]  — sets image.bg on fashion items that lack it
import json, sys, io, subprocess, tempfile, os
from collections import Counter
from PIL import Image

def edge_colour(url):
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "img")
        r = subprocess.run(["curl", "-sSL", "-m", "30", "-A", "NEWS-reader/1.0 (personal, non-commercial)", "-o", f, url], capture_output=True)
        if r.returncode or not os.path.getsize(f): return None
        im = Image.open(f); im.draft("RGB", (400, 400)); im = im.convert("RGB")
    im.thumbnail((200, 200)); w, h = im.size; px = im.load(); b = max(2, min(w, h) // 25)
    edge = [px[x, y] for y in range(h) for x in range(w) if x < b or y < b or x >= w - b or y >= h - b]
    q = Counter((r >> 4, g >> 4, bl >> 4) for r, g, bl in edge).most_common(1)[0][0]  # most common edge tone
    pick = [p for p in edge if (p[0] >> 4, p[1] >> 4, p[2] >> 4) == q]
    avg = [sum(c[i] for c in pick) // len(pick) for i in range(3)]
    return "#%02x%02x%02x" % tuple(avg)

for path in sys.argv[1:]:
    data = json.load(open(path)); items = data.get("items", []); n = 0
    for x in items:
        im = x.get("image") or {}
        if x.get("type") == "fashion" and im.get("url") and not im.get("bg"):
            try: c = edge_colour(im["url"])
            except Exception as e: c = None
            if c: im["bg"] = c; n += 1
            print(x.get("id"), c)
    json.dump(data, open(path, "w"), ensure_ascii=False, indent=1); open(path, "a").write("\n")
    print(f"{path}: {n} edge colours added")
