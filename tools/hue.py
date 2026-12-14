# usage: python3 tools/hue.py stories.json — gives each story slide a "hue" (its photo's most vivid main colour),
# which the app blends into the Instagram-style rim of that story's circle. Slides without a photo keep the topic colour.
import json, sys, subprocess, io, colorsys
from PIL import Image
UA = "NEWS-personal-reader/1.0 (https://varun-emm.github.io/news; personal non-commercial news reader)"
def hue(url):
    b = subprocess.run(["curl", "-sSL", "-m", "30", "-A", UA, url], capture_output=True).stdout
    im = Image.open(io.BytesIO(b)).convert("RGB"); im.thumbnail((96, 96))
    cols = im.quantize(colors=8, method=Image.Quantize.MEDIANCUT).convert("RGB").getcolors(96 * 96)
    best, score = None, -1
    for n, (r, g, b_) in cols:
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b_ / 255)
        sc = n * (0.15 + s) * (1 - abs(l - 0.5))  # common, colourful, not near black/white
        if sc > score: best, score = (h, l, s), sc
    h, l, s = best
    r, g, b_ = colorsys.hls_to_rgb(h, min(max(l, 0.45), 0.62), max(s, 0.55))  # bright enough to read as a rim
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b_ * 255))
p = sys.argv[1]; d = json.load(open(p))
for c in d["circles"]:
    for s in c["slides"]:
        u = (s.get("image") or {}).get("url")
        if not u: s.pop("hue", None); continue
        try: s["hue"] = hue(u)
        except Exception as e: print("skip", s["id"], e); s.pop("hue", None)
        print(s["id"], s.get("hue"))
open(p, "w").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
