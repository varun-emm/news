"""The comic kit: every reusable character, place and prop for the Aarav and Hijo strips.

Pure Python, no packages. strips.py uses it to write comics.json and comics/<id>.json.
Characters: aarav, hijo, bunty, sameer, uncle, aunty, neha, ira, riya, tara, zoya, meera, kiara, naina, kavya, simran,
and Bruno the dog.
Places: cafe, metro, gym, tapri (chai stall), rain, airport, books, lift, blackout, rooftop, office, mall, park, theatre, beach (sunset / dusk / night), split (two places at once).
Moods: gaze, smile, soft, grin, laugh, wink, smirk, cold, oops.
"""
import html
import math
import random

W, H = 400, 500
INK = "#1d1420"

# ---------------------------------------------------------------- text helpers
NARROW, WIDE = set("ijl.,!'I|: "), set("mwMW")


def text_width(s, size):
    """Rough width of comic lettering, good enough for wrapping."""
    return sum(.34 if c in NARROW else .88 if c in WIDE else .68 if c.isupper() else .57
               for c in s) * size


def wrap(s, width, size):
    if "\n" in s:  # forced line breaks
        return s.split("\n")
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if cur and text_width(trial, size) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def text_block(lines, cx, cy, size, cls, lang):
    lh = size * 1.18
    y0 = cy - lh * (len(lines) - 1) / 2 + size * .35
    spans = "".join(f'<tspan x="{cx}" y="{y0 + i * lh:.1f}">{html.escape(l)}</tspan>'
                    for i, l in enumerate(lines))
    return f'<text class="{cls}" lang="{lang}" font-size="{size}">{spans}</text>'


def tappable(hi, en, shape, cx, cy, width, size, kind="bubble"):
    a, b = wrap(hi, width, size), wrap(en, width, size)
    return (f'<g class="tap {kind}" role="button" tabindex="0" aria-label="{html.escape(hi)}" '
            f'data-hi="{html.escape(hi)}" data-en="{html.escape(en)}">{shape}'
            f'{text_block(a, cx, cy, size, "hi", "hi-Latn")}{text_block(b, cx, cy, size, "en", "en")}</g>')


def say(hi, en, x, y, w, tail_to, size=17, shout=False):
    """A speech bubble big enough for both languages, so it never jumps."""
    inner = w - 28
    rows = max(len(wrap(hi, inner, size)), len(wrap(en, inner, size)))
    h = rows * size * 1.18 + 26
    cx, cy = x + w / 2, y + h / 2
    tx, ty = tail_to
    bx = min(max(tx, x + 34), x + w - 34)
    tail = f"M{bx - 11} {y + h - 6}Q{bx} {y + h + 8} {tx} {ty}Q{bx + 10} {y + h + 8} {bx + 13} {y + h - 6}Z"
    if shout:
        n, pts = 26, []
        for i in range(n * 2):
            t = math.pi * i / n
            r = 1.0 if i % 2 else 1.13
            c, s = math.cos(t), math.sin(t)
            # superellipse: roomy corners, spiky rim
            px = abs(c) ** .55 * (1 if c > 0 else -1) * (w / 2) * r
            py = abs(s) ** .55 * (1 if s > 0 else -1) * (h / 2) * r
            pts.append(f"{cx + px:.1f},{cy + py:.1f}")
        body = f'<polygon points="{" ".join(pts)}"/>'
    else:
        body = f'<rect x="{x}" y="{y}" width="{w}" height="{h:.1f}" rx="23"/>'
    both = f'<path d="{tail}"/>{body}'
    return tappable(hi, en, f'<g class="rim">{both}</g><g class="fill">{both}</g>', cx, cy, inner, size)


def caption(hi, en, x, y, w):
    r = f'<rect class="cap" x="{x}" y="{y}" width="{w}" height="44"/>'
    return tappable(hi, en, r, x + w / 2, y + 22, w - 16, 18, "caption")


# ------------------------------------------------------------------ characters
def dot(x, y, r, f, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {extra}/>'


def line(d, w=3, c=INK, f="none"):
    return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


OUT = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
LOOKS = {
    "aarav": dict(skin="#c98c61", shade="#ab6f48", shirt="#ff8a5c", wide=52, hair="#2a1a1c", shine="#7a4d44"),
    "bunty": dict(skin="#d9a27a", shade="#bb8159", shirt="#4f79c4", wide=58, hair="#241a20", shine="#5b4650"),
    "ira":   dict(skin="#d39a70", shade="#b57b52", shirt="#0f7d6c", wide=38, hair="#231519", shine="#6b434c", lips="#c4243f"),
    "hijo":  dict(skin="#b97b50", shade="#99613b", shirt="#9b7be0", wide=54, hair="#3b2219", shine="#8d5a41"),
    "sameer": dict(skin="#a56a45", shade="#875232", shirt="#2f9e8f", wide=50, hair="#1f1618", shine="#54404a"),
    "riya":  dict(skin="#dba47c", shade="#bd835b", shirt="#8e2f6b", wide=38, hair="#3a1f1a", shine="#8a5240", lips="#c92c4b"),
    "tara":  dict(skin="#9c6542", shade="#7f4d2f", shirt="#fff1d6", wide=38, hair="#1f1618", shine="#5a4146", lips="#a92f45"),
    "zoya":  dict(skin="#e0ad87", shade="#c18a64", shirt="#c4243f", wide=38, hair="#5a2a1c", shine="#a8603f", lips="#d11f3f"),
    "meera": dict(skin="#b87d54", shade="#98613c", shirt="#12908c", wide=38, hair="#241618", shine="#67474a", lips="#bf3350"),
    "kiara": dict(skin="#c4875c", shade="#a56b43", shirt="#3f7fd1", wide=38, hair="#4a2320", shine="#8f5148", lips="#c93a52"),
    "naina": dict(skin="#a87048", shade="#8a5733", shirt="#e85d9c", wide=38, hair="#1f1618", shine="#5c454c", lips="#b02f4c"),
    "kavya": dict(skin="#d8a27b", shade="#ba805a", shirt="#5c8a3a", wide=38, hair="#7a3f22", shine="#b8744a", lips="#c4344a"),
    "simran": dict(skin="#e2b28d", shade="#c3906a", shirt="#d9832b", wide=38, hair="#2b1a1c", shine="#6e4c50", lips="#c22f48"),
    "aunty": dict(skin="#b9805a", shade="#9a6441", shirt="#7a3fa0", wide=44, hair="#b9b3b8", shine="#e4e0e2", lips="#b33a50"),
    "uncle": dict(skin="#b07a52", shade="#91603c", shirt="#efe3c8", wide=54, hair="#c9c4c6", shine="#f0edee"),
    "neha":  dict(skin="#b57a50", shade="#965f3a", shirt="#e8a91c", wide=38, hair="#2b2130", shine="#66506e", lips="#b3324a"),
}
WOMEN = ("neha", "ira", "riya", "tara", "zoya", "meera", "kiara", "naina", "kavya", "simran", "aunty")


def arm(side, hand, look):
    sx, sy = side * (look["wide"] - 9), 72
    hx, hy = hand
    ex, ey = (sx + hx) / 2 + side * 16, (sy + hy) / 2 + 16
    mx, my = (sx + 2 * ex + hx) / 4, (sy + 2 * ey + hy) / 4
    t = 20 if look["wide"] > 45 else 15
    full = f"M{sx} {sy}Q{ex} {ey} {hx} {hy}"
    sleeve = f"M{sx} {sy}Q{(sx + ex) / 2} {(sy + ey) / 2} {mx} {my}"
    return (line(full, t + 6) + line(full, t, look["skin"]) + line(sleeve, t + 11) + line(sleeve, t + 5, look["shirt"])
            + f'<ellipse cx="{hx}" cy="{hy}" rx="{t * .56}" ry="{t * .62}" fill="{look["skin"]}" {OUT}/>')


def face(who, mood, look):
    """Features slide sideways by `look`, which turns the head towards someone."""
    c, lady = LOOKS[who], who in WOMEN
    o = f'<g transform="translate({look * 7} 0)">'
    if lady:
        o += "".join(f'<ellipse cx="{e * 19}" cy="14" rx="7" ry="4.5" fill="#e8455f" opacity=".38"/>' for e in (-1, 1))
    for e in (-1, 1):
        x = e * 14
        if mood in ("soft", "laugh") or (mood == "wink" and e == look):
            o += line(f"M{x - 8} 0Q{x} -8 {x + 8} 0", 3.4)
        else:
            top = -5 if mood in ("gaze", "cold", "smirk") else -11 if mood == "oops" else -9
            o += f'<path d="M{x - 9} 0Q{x} {top * 1.7} {x + 9} 0Q{x} 8 {x - 9} 0Z" fill="#fff"/>'
            o += dot(x + look * 3, -.5, 4.6, "#3b2018") + dot(x + look * 3 + 1.5, -2, 1.4, "#fff")
            o += line(f"M{x - 9} 0Q{x} {top * 1.7} {x + 9} 0", 3.4)
        if lady:
            o += line(f"M{x + e * 8} -1L{x + e * 13} -6M{x + e * 6} -4L{x + e * 10} -9", 2.4)
        lift = -5 if (not lady and mood in ("gaze", "wink") and e == -look) else -8 if (mood == "cold" and e == -look) else -4 if mood == "oops" else 0
        o += line(f"M{x - 9} {-14 + (lift if e < 0 else lift / 2)}Q{x} {-20 + lift} {x + 9} {-14 + (lift if e > 0 else lift / 2)}", 2.6 if lady else 4.2, c["hair"])
    o += line(f"M{look * 1} 4Q{look * 6 or 4} 12 {look * -2} 14", 2.4, c["shade"])
    m = c.get("lips", INK)
    if mood == "oops":
        o += f'<ellipse cx="0" cy="26" rx="6" ry="7" fill="#8c1f2d" stroke="{INK}" stroke-width="2.4"/>'
    elif mood == "cold":
        o += line("M-8 26Q0 23 8 26Q0 29 -8 26Z", 2, m, m)
    elif mood == "smirk":
        o += line(f"M{-9 * look} 26Q{2 * look} 29 {11 * look} 21Q{4 * look} 33 {-9 * look} 26Z", 1.6, m, m)
    elif mood in ("soft", "laugh", "grin", "smile"):
        d = 40 if mood == "laugh" else 35
        o += line(f"M-12 20Q0 24 12 20Q0 {d} -12 20Z", 2.4, m, "#fff")
    else:                            # the famous half smile
        o += line(f"M{-10 * look} 25Q{2 * look} 30 {12 * look} 20", 3) + line(f"M{15 * look} 17Q{18 * look} 20 {15 * look} 23", 2, c["shade"])
    if who == "neha":
        o += "".join(f'<circle cx="{e * 14}" cy="-1" r="12.5" fill="none" stroke="#7a2f8f" stroke-width="2.6"/>' for e in (-1, 1)) + line("M-2 -2H2", 2.6, "#7a2f8f")
    if who == "uncle":
        o += "".join(f'<circle cx="{e * 14}" cy="-1" r="12.5" fill="none" stroke="#5a4636" stroke-width="2.6"/>' for e in (-1, 1)) + line("M-2 -2H2", 2.6, "#5a4636")
        o += line("M0 17Q-14 12 -20 23Q-8 25 0 20Q8 25 20 23Q14 12 0 17Z", 2, f="#c9c4c6")
    return o + "</g>"


def person(who, x, y, mood="gaze", look=0, left=(-52, 150), right=(52, 150), s=1.12, stain=False, tilt=0):
    """(x, y) is the centre of the head; hands are relative to it."""
    c = dict(LOOKS[who])
    w, hair, lady = c["wide"], c["hair"], who in WOMEN
    o = f'<g transform="translate({x} {y}) scale({s})">'
    back = {
        "kiara": "M-30 34Q-50 34 -46 18Q-60 6 -48 -10Q-56 -30 -38 -38Q-32 -60 -10 -54Q8 -66 24 -52Q46 -52 44 -30Q60 -18 48 -4Q60 12 45 20Q48 36 30 34Z",
        "naina": "M20 -40Q60 -30 48 10Q62 30 48 52Q60 76 44 104L34 96Q44 74 34 54Q42 32 28 8Z",
        "kavya": "M-36 58Q-48 -52 0 -53Q48 -52 36 58Q26 66 20 50H-20Q-26 66 -36 58Z",
        "simran": "M-38 96Q-56 70 -44 40Q-50 -54 0 -54Q50 -54 44 40Q56 70 38 96Q0 84 -38 96Z",
        "aunty": "M-20 -44Q-22 -70 2 -70Q26 -70 22 -44Z",
        "riya": "M-36 96Q-50 -50 0 -52Q50 -50 36 96Q0 108 -36 96Z",
        "zoya": "M-34 40Q-58 34 -46 4Q-46 -54 0 -54Q46 -54 46 4Q58 34 34 40Q0 54 -34 40Z",
        "meera": "M-38 104Q-58 84 -44 56Q-58 30 -42 4Q-42 -54 0 -54Q42 -54 42 4Q58 30 44 56Q58 84 38 104Q0 92 -38 104Z",
        "tara": "M16 -44Q62 -60 58 -8Q72 24 50 58Q46 26 34 4Z",
        "neha": "M-36 38Q-46 -52 0 -52Q46 -52 36 38Q0 48 -36 38Z",
        "ira": "M-37 112Q-50 -52 0 -53Q50 -52 37 112Q0 122 -37 112Z",
    }.get(who)
    if back:
        o += line(back, 3, f=hair)
    # body
    if lady:
        o += f'<path d="M{-w} 84Q{-w} 60 -20 56H20Q{w} 60 {w} 84Q32 120 30 150Q34 176 46 270H-46Q-34 176 -30 150Q-32 120 {-w} 84Z" fill="{c["shirt"]}" {OUT}/>'
        o += f'<path d="M-10 30V56Q-14 58 -20 57Q0 84 20 57Q14 58 10 56V30Z" fill="{c["skin"]}" {OUT}/><path d="M-9 34H9V44Q0 52 -9 44Z" fill="{c["shade"]}"/>'
    else:
        o += f'<path d="M{-w} 270V90Q{-w} 62 -24 56H24Q{w} 62 {w} 90V270Z" fill="{c["shirt"]}" {OUT}/>'
        o += f'<path d="M-14 30V56L0 98L14 56V30Z" fill="{c["skin"]}" {OUT}/><path d="M-12 34H12V46Q0 56 -12 46Z" fill="{c["shade"]}"/>'
        if who == "aarav":
            o += f'<path d="M-20 56Q0 74 20 56L26 270H-26Z" fill="#fff" {OUT}/>'
            if stain:
                o += '<path d="M-14 108Q-20 92 -4 94Q4 82 12 94Q24 98 16 110Q22 126 8 126Q4 142 -2 128Q-18 126 -14 108Z" fill="#ff5d8f" opacity=".75"/>'
            o += line("M-20 57Q0 100 20 57", 2.6, "#ffd34d")
            o += "".join(f'<path d="M{a} {b}l7 -9l7 9l-7 9Z" fill="#fff1d6"/>' for a, b in ((-46, 100), (-46, 140), (-44, 180), (32, 96), (32, 136), (32, 176)))
        else:
            o += "" if who == "hijo" else line("M-15 52L-24 72L0 100L24 72L15 52M0 100V270", 3) + "".join(dot(6, b, 2, INK) for b in (126, 158, 190))
    if who == "ira":
        o += line("M-20 57Q0 100 20 57", 2.5, "#ffd34d") + dot(0, 80, 3.5, "#ffd34d", OUT) + line("M-30 150H30", 6, "#ffd34d")
    if who == "riya":
        o += line("M-37 72Q-6 118 34 66L40 86Q0 150 -38 100Z", 3, f="#ff7a45") + line("M-36 94Q0 138 38 82", 2.5, "#ffd34d")
    if who == "tara":
        o += "".join(dot(a, b, 3.5, "#e8455f") for a, b in ((-22, 86), (6, 104), (24, 88), (-10, 128), (14, 142), (-18, 168), (20, 184)))
    if who == "meera":
        o += line("M-16 59Q0 90 16 59", 2.5, "#ffd34d") + dot(0, 77, 3.5, "#ffd34d", OUT)
    if who == "aunty":      # saree
        o += line(f"M{-w + 2} 150L{w - 20} 56Q{w} 62 {w - 2} 86L-30 270H-46Z", 3, f="#f2b51d") + line(f"M{-w + 4} 160L{w - 8} 72", 3, "#c4243f")
    if who == "naina":      # sporty stripe
        o += line("M-33 104H33", 7, "#fff")
    if who == "kavya":      # barista apron
        o += line("M-22 100H22L30 270H-30Z", 3, f="#3a2a26") + line("M-22 100L-17 58M22 100L17 58", 4, "#3a2a26")
    if who == "simran":
        o += line("M-37 78Q0 128 37 78L34 98Q0 146 -34 98Z", 3, f="#fff1d6")
    if who == "zoya":       # the cabin-crew scarf
        o += line("M-19 56Q0 70 19 56L16 47Q0 58 -16 47Z", 3, f="#fff1d6") + line("M8 60L30 74L22 86L6 66Z", 3, f="#fff1d6")
    if who == "hijo":       # hoodie
        o += line("M-30 56Q-46 74 -22 88Q0 100 22 88Q46 74 30 56Q22 82 0 84Q-22 82 -30 56Z", 3, f="#7f60c9")
        o += line("M-10 92V124M10 92V120", 3, "#fff") + line("M-24 190H24L34 232H-34Z", 3, f="#8a6bd4")
    # head
    o += f'<g transform="rotate({tilt})">'
    for e in (-1, 1):
        o += f'<ellipse cx="{e * 31}" cy="4" rx="6" ry="9" fill="{c["skin"]}" {OUT}/>'
        if lady:
            o += line(f"M{e * 32} 13V20", 2, "#ffd34d") + dot(e * 32, 23, 4, "#ffd34d", OUT)
    jaw = "M-32 -8Q-32 -44 0 -44Q32 -44 32 -8Q32 20 17 34Q0 46 -17 34Q-32 20 -32 -8Z" if lady else "M-32 -8Q-32 -44 0 -44Q32 -44 32 -8Q33 20 21 35Q0 48 -21 35Q-33 20 -32 -8Z"
    o += f'<path d="{jaw}" fill="{c["skin"]}" {OUT}/>'
    if who == "aarav":
        o += f'<path d="M-31 4Q-30 25 -20 34Q0 46 20 34Q30 25 31 4Q26 20 14 19Q0 14 -14 19Q-26 20 -31 4Z" fill="{hair}" opacity=".13"/>'
    if who == "hijo":       # short beard and moustache
        o += f'<path d="M-31 2Q-31 27 -20 35Q0 47 20 35Q31 27 31 2Q27 17 15 18Q0 13 -15 18Q-27 17 -31 2Z" fill="{hair}" opacity=".5"/>'
    if who == "bunty":
        o += line("M-32 0Q-34 44 0 50Q34 44 32 0Q27 18 15 18Q0 13 -15 18Q-27 18 -32 0Z", 3, f="#47323c")
    front = {
        "kiara": "M-34 6Q-46 -14 -34 -28Q-30 -50 -10 -48Q6 -58 20 -47Q40 -46 37 -26Q46 -10 34 6Q34 -8 26 -16Q18 -10 12 -20Q2 -12 -6 -21Q-14 -12 -22 -17Q-32 -10 -34 6Z",
        "naina": "M-33 6Q-40 -50 0 -50Q40 -50 33 6Q30 -26 4 -35Q-28 -28 -33 6Z",
        "kavya": "M-34 20Q-40 -51 0 -51Q40 -51 34 20Q34 -12 24 -26Q0 -14 -26 -22Q-34 -10 -34 20Z",
        "simran": "M-34 18Q-42 -52 0 -52Q42 -52 34 18Q34 -14 -14 -40Q-30 -18 -34 18Z",
        "aunty": "M-34 8Q-40 -50 0 -50Q40 -50 34 8Q30 -22 0 -38Q-30 -22 -34 8Z",
        "uncle": "M-33 4Q-40 -20 -30 -34Q-22 -30 -26 -18Q-30 -8 -33 4ZM33 4Q40 -20 30 -34Q22 -30 26 -18Q30 -8 33 4Z",
        "riya": "M-34 16Q-40 -50 0 -50Q40 -50 34 16Q32 -16 0 -40Q-32 -16 -34 16Z",
        "tara": "M-33 6Q-40 -50 0 -50Q40 -50 33 6Q32 -20 14 -34Q-20 -30 -28 -14Q-32 -6 -33 6Z",
        "zoya": "M-35 24Q-48 -50 4 -52Q46 -48 36 24Q36 -10 14 -36Q-4 -12 -26 -8Q-34 2 -35 24Z",
        "meera": "M-35 20Q-42 -52 0 -52Q42 -52 35 20Q36 -10 -8 -38Q-20 -18 -30 -10Q-34 2 -35 20Z",
        "bunty": "M-32 -2Q-38 -52 0 -54Q38 -52 32 -2Q30 -20 22 -30Q0 -34 -22 -30Q-30 -20 -32 -2Z",
        "neha": "M-34 10Q-40 -50 0 -50Q40 -50 34 10Q32 -14 26 -20Q0 -26 -26 -20Q-32 -14 -34 10Z",
        "ira": "M-34 24Q-41 -52 0 -52Q41 -52 34 24Q34 -12 2 -42Q-34 -12 -34 24Z",
    }.get(who, "")
    if front:
        o += line(front, 3, f=hair)
    if who == "aarav":      # a proper mop of curls
        curls = [(-33, -16, 9), (-36, -31, 11), (-24, -46, 13), (-6, -56, 14), (14, -56, 14), (31, -44, 13), (38, -28, 10), (34, -14, 8),
                 (-20, -30, 10), (-4, -36, 11), (13, -33, 10), (26, -28, 9), (-10, -24, 7), (6, -23, 6)]
        o += "".join(dot(a, b, q, hair, OUT) for a, b, q in curls) + "".join(dot(a, b, q - 1.2, hair) for a, b, q in curls)
        o += "".join(line(f"M{a - q * .5} {b + 1}Q{a - q * .3} {b - q * .7} {a + q * .3} {b - q * .4}Q{a + q * .6} {b + q * .2} {a} {b + q * .2}", 2, c["shine"]) for a, b, q in curls[2:12])
        o += dot(-32, 13, 2.6, "#ffd34d", f'stroke="{INK}" stroke-width="1.5"')
    o += line("M-20 -38Q-10 -47 4 -46" if who not in ("aarav", "hijo", "uncle") else "M0 -40h.1", 3, c["shine"])
    if who == "meera":
        o += "".join(dot(30 + a, -24 + b, 6, "#ff8fab", f'stroke="{INK}" stroke-width="2"') for a, b in ((-7, 0), (7, 0), (-4, -8), (4, -8), (0, 6))) + dot(30, -26, 4, "#ffd34d")
    if who == "aunty":
        o += dot(look * 6, -20, 4, "#c4243f")
    if who == "naina":      # headband
        o += line("M-34 -20Q0 -46 34 -20L33 -27Q0 -54 -33 -27Z", 2.4, f="#ffd34d")
    if who == "riya":
        o += dot(look * 6, -24, 2.5, "#c4243f")
    if who == "sameer":     # cap
        o += line("M-34 -16Q-36 -58 0 -58Q36 -58 34 -16Z", 3, f="#ff9a3d") + line("M-34 -18Q0 -30 34 -18V-11Q0 -22 -34 -11Z", 3, f="#e2403a")
    if who == "hijo":       # side fade, spiked on top
        for e in (-1, 1):    # three bands of stubble, darker towards the top
            o += "".join(f'<path d="M{e * 32.5} {b}Q{e * 33} -30 {e * 24} -39L{e * 21} -30Q{e * 26} -22 {e * 26} {b}Z" fill="{hair}" opacity="{q}"/>' for b, q in ((2, .3), (-8, .35), (-18, .5)))
        o += line("M-28 -30L-37 -50L-24 -47L-27 -69L-12 -55L-8 -78L4 -58L15 -78L19 -55L33 -67L28 -46L39 -47L28 -29Q22 -34 14 -31L8 -25L1 -32L-7 -25L-13 -32L-21 -26Z", 3, f=hair)
        o += line("M-20 -50L-16 -40M-5 -62L-2 -44M12 -62L10 -44M25 -54L20 -41", 2.6, c["shine"])
    o += face(who, mood, look) + "</g>"
    o += arm(-1, left, c) + arm(1, right, c)
    return o + "</g>"


# --------------------------------------------------------------------- places
def ground(sky):
    return f'<rect width="{W}" height="{H}" fill="{sky}"/><rect width="{W}" height="{H}" fill="url(#dots)"/>'


def office():
    o = ground("#f3b08c") + f'<rect x="24" y="196" width="352" height="170" fill="#ffd9a8" {OUT}/>'
    for x, h, c in ((34, 90, "#b86a7c"), (84, 130, "#94506e"), (140, 70, "#b86a7c"), (196, 120, "#94506e"), (250, 84, "#b86a7c"), (304, 138, "#94506e")):
        o += f'<rect x="{x}" y="{364 - h}" width="44" height="{h}" fill="{c}"/>'
        o += "".join(f'<rect x="{x + 8 + 17 * i}" y="{374 - h + 20 * j}" width="10" height="10" fill="#ffe9a0"/>' for i in (0, 1) for j in range((h - 12) // 20))
    return o + line("M200 196V366", 5) + f'<rect x="-8" y="366" width="416" height="140" fill="#7d4767" {OUT}/>'


def desk():
    o = f'<rect x="-8" y="446" width="416" height="64" fill="#8a4b34" {OUT}/><rect x="-8" y="434" width="416" height="18" fill="#c47d52" {OUT}/>'
    for x in (180, 222):
        o += line(f"M{x + 12} 412q12 0 10 9q-2 8 -12 6", 3) + f'<path d="M{x - 13} 406H{x + 13}L{x + 10} 436H{x - 10}Z" fill="#fdf6ec" {OUT}/>' + line(f"M{x - 4} 396q-6 -8 0 -14M{x + 5} 396q-6 -8 0 -14", 2.5, "#fff")
    return o


def mall():
    """A boutique with dupattas on a rail."""
    o = ground("#f6b8b0") + f'<rect x="-6" y="250" width="412" height="260" fill="#e58f94" {OUT}/>' + line("M-6 268H406", 7) + line("M-6 268H406", 3, "#ffd34d")
    for i, c in enumerate(("#8e2f6b", "#12908c", "#e8a91c", "#c4243f", "#4f79c4", "#fdf6ec", "#8e2f6b", "#12908c")):
        x = 4 + i * 51
        o += f'<path d="M{x} 268Q{x + 6} 340 {x - 2} 420Q{x + 18} 430 {x + 42} 420Q{x + 34} 340 {x + 40} 268Z" fill="{c}" {OUT}/>' + line(f"M{x + 13} 276Q{x + 17} 340 {x + 12} 412M{x + 27} 276Q{x + 24} 340 {x + 29} 412", 2, INK)
    return o


def tree(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 0L-8 -80H8L12 0Z" fill="#8a5230" {OUT}/>'
    leaves = ((-34, -92, 32), (34, -92, 32), (0, -124, 38), (0, -86, 32))
    return o + "".join(dot(a, b, q, "#ff8fab", OUT) for a, b, q in leaves) + "".join(dot(a, b, q - 2, "#ff8fab") for a, b, q in leaves) + line("M-20 -130q10 -14 24 -12M-50 -98q2 -10 12 -14", 5, "#ffd0db") + "</g>"


def park():
    o = ground("#ffe0c2") + dot(200, 246, 28, "#ffd34d", OUT)
    o += f'<path d="M-6 360Q90 306 200 350Q310 300 406 352V506H-6Z" fill="#a9cf7e" {OUT}/>' + tree(24, 372, .9) + tree(210, 372, .8) + tree(384, 372, .95)
    o += f'<path d="M-6 430Q200 392 406 430V506H-6Z" fill="#7fb35c" {OUT}/>'
    return o


def petals():
    rnd = random.Random(5)
    return "".join(f'<ellipse cx="{rnd.randint(8, 392)}" cy="{rnd.randint(230, 492)}" rx="6" ry="3.5" fill="#ff8fab" stroke="{INK}" stroke-width="1.5" transform="rotate({rnd.randint(-8, 8)})"/>' for _ in range(16))


def seats(y, fill, xs, w=112):
    return "".join(f'<path d="M{x} {y + 140}V{y + 22}Q{x} {y} {x + 22} {y}H{x + w - 22}Q{x + w} {y} {x + w} {y + 22}V{y + 140}Z" fill="{fill}" {OUT}/>' for x in xs)


def theatre():
    o = ground("#2c2350") + '<path d="M200 -20L-60 420H460Z" fill="#fff3b0" opacity=".16"/>'
    return o + seats(236, "#7d1f3a", (-60, 58, 176, 294)) + seats(300, "#a82a48", (-8, 124, 256, 388), 126)


def popcorn(x, y):
    puffs = ((-16, -22), (0, -28), (16, -22), (-8, -16), (9, -15))
    return ("".join(dot(x + a, y + b, 10, "#fff3b0", OUT) for a, b in puffs) + f'<path d="M{x - 27} {y - 16}H{x + 27}L{x + 20} {y + 36}H{x - 20}Z" fill="#fff" {OUT}/>'
            + f'<path d="M{x - 13} {y - 14}H{x - 3}L{x - 3} {y + 34}H{x - 10}ZM{x + 6} {y - 14}H{x + 16}L{x + 12} {y + 34}H{x + 5}Z" fill="#e2203a"/>')


def rooftop(shift=0, moon=(330, 96), floor=430):
    """The same rooftop in every panel. shift moves the camera sideways."""
    o = ground("#2b2466") + dot(*moon, 26, "#ffe9b0", OUT) + dot(moon[0] - 8, moon[1] - 5, 5, "#f0cf8a")
    for i, h in enumerate((120, 176, 96, 150, 200, 110, 164, 130, 186, 104)):
        x = i * 58 - 90 - shift
        o += f'<rect x="{x}" y="{floor - h}" width="50" height="{h + 80}" fill="{("#4a3a92", "#3c2f7d")[i % 2]}"/>'
        o += "".join(f'<rect x="{x + 9 + 19 * a}" y="{floor - h + 12 + 24 * b}" width="11" height="13" fill="#ffd34d" opacity="{.95 if (i * 3 + a * 2 + b) % 3 else .25}"/>' for a in (0, 1) for b in range(int(h // 24)))
    o += line("M-5 232Q100 282 200 240Q300 282 405 232", 2.5)
    for x, y, c in ((30, 246, "#ffd34d"), (75, 259, "#ff5d8f"), (125, 259, "#7be0d0"), (170, 249, "#ffd34d"), (230, 249, "#ff5d8f"), (275, 259, "#7be0d0"), (325, 259, "#ffd34d"), (370, 246, "#ff5d8f")):
        o += dot(x, y + 8, 7, c, f'stroke="{INK}" stroke-width="2.4"')
    o += f'<rect x="-6" y="{floor - 60}" width="412" height="9" fill="#ff8fa0" {OUT}/>' + "".join(line(f"M{x} {floor - 50}V{floor}", 4, "#ff8fa0") for x in range(-10 - shift % 40, 410, 40))
    return o + f'<rect x="-6" y="{floor}" width="412" height="90" fill="#8c3f7f" {OUT}/>'


def blackout():
    """The rooftop in a power cut: no lit windows, many stars."""
    rnd = random.Random(6)
    o = ground("#141338") + "".join(dot(rnd.randint(8, 392), rnd.randint(110, 330), rnd.choice((1.6, 2.2, 3)), "#fff6d8") for _ in range(60))
    o += "".join(f'<rect x="{i * 58 - 90}" y="{430 - h}" width="50" height="{h}" fill="{("#25234f", "#1e1c44")[i % 2]}"/>' for i, h in enumerate((90, 130, 70, 110, 140, 80, 120, 100, 136, 76)))
    return o + '<rect x="-6" y="370" width="412" height="9" fill="#6d5a86"/>' + "".join(line(f"M{x} 380V430", 4, "#6d5a86") for x in range(-10, 410, 40)) + f'<rect x="-6" y="430" width="412" height="90" fill="#3d3260" {OUT}/>'


def glass(x, y, tilt=0, full=True):
    o = f'<g transform="translate({x} {y}) rotate({tilt})"><path d="M-13 -20H13L9 20H-9Z" fill="#e7fbff" {OUT}/>'
    if full:
        o += '<path d="M-11 -8H11L8 18H-8Z" fill="#ff5d8f"/>'
    return o + line("M4 -10L13 -34", 3, "#ffd34d") + "</g>"


def splash(x, y):
    """The bump: impact star plus flying mocktail."""
    pts = " ".join(f"{x + (46 if i % 2 else 25) * a:.0f},{y + (46 if i % 2 else 25) * b:.0f}" for i, (a, b) in enumerate(
        ((1, 0), (.92, .38), (.71, .71), (.38, .92), (0, 1), (-.38, .92), (-.71, .71), (-.92, .38), (-1, 0), (-.92, -.38), (-.71, -.71), (-.38, -.92), (0, -1), (.38, -.92), (.71, -.71), (.92, -.38))))
    o = f'<polygon points="{pts}" fill="#ffd34d" {OUT}/>'
    return o + "".join(f'<path d="M{x + a} {y + b}q{-q} {q * 1.5} 0 {q * 2}q{q} {-q * .5} 0 {-q * 2}Z" fill="#ff5d8f" {OUT}/>' for a, b, q in ((-38, -46, 8), (-12, -62, 9), (18, -56, 7), (40, -40, 8), (-54, -20, 6)))


def tissue(x, y, number=False):
    o = f'<g transform="translate({x} {y}) rotate(-8)"><path d="M-27 -20L-9 -23L8 -19L27 -22L25 18L6 21L-10 17L-26 20Z" fill="#fff" {OUT}/>'
    if number:
        o += f'<text x="0" y="-3" class="prop" font-size="14">IRA</text>' + line("M-17 6q4 -5 7 0t7 0t7 0t7 0", 2.4, "#c4243f")
    else:
        o += '<path d="M-10 -8Q4 -14 8 -2Q12 8 -2 9Q-14 6 -10 -8Z" fill="#ff5d8f" opacity=".7"/>'
    return o + "</g>"


def bar():
    o = f'<rect x="-8" y="444" width="416" height="66" fill="#ff5d8f" {OUT}/><rect x="-8" y="430" width="416" height="18" fill="#ffd34d" {OUT}/>'
    return o + glass(186, 410) + glass(222, 410)


def beach(time="sunset"):
    """time: sunset, dusk or night."""
    sky, sun, sea, glow = {"sunset": ("#ff9a76", 330, "#7a4fa8", "#ffe07a"), "dusk": ("#8a4f9e", 352, "#4b3a8c", "#ffb27a"), "night": ("#251f5c", 0, "#2d3a86", "#ffe9b0")}[time]
    o = ground(sky)
    if sun:
        o += dot(200, sun, 46, "#ffe07a", OUT)
    else:
        o += dot(200, 236, 24, "#ffe9b0", OUT) + "".join(dot(x, y, 2.4, "#fff") for x, y in ((40, 210), (90, 250), (150, 200), (262, 214), (330, 246), (372, 200), (24, 286), (300, 290)))
    o += f'<path d="M-6 340H406V440H-6Z" fill="{sea}" {OUT}/>' + line("M150 358H250M168 376H232M184 394H216", 5, glow)
    o += line("M10 372q12 -10 24 0t24 0M330 366q12 -10 24 0t24 0", 4, "#fff")
    sand = "#f7cf87" if sun else "#c9a06f"
    return o + f'<path d="M-6 418Q50 404 100 418T200 418T300 418T406 416V506H-6Z" fill="#fff"/><path d="M-6 430Q50 416 100 430T200 430T300 430T406 428V506H-6Z" fill="{sand}" {OUT}/>'


def cafe():
    o = ground("#f6cfa0") + f'<rect x="230" y="190" width="150" height="150" rx="8" fill="#bfe3ee" {OUT}/>' + line("M305 190V340M230 262H380", 4) + dot(262, 230, 16, "#ffe9a0")
    o += f'<rect x="20" y="196" width="180" height="92" rx="6" fill="#3a5a48" {OUT}/><text x="110" y="232" class="prop" font-size="20" style="fill:#fff">CAFE</text>' + line("M44 252H176M44 270H140", 3, "#fff6e4")
    o += "".join(line(f"M{x} 0V214", 3) + f'<path d="M{x - 24} 236Q{x} 196 {x + 24} 236Z" fill="#e2703a" {OUT}/>' for x in (210,))
    return o + f'<rect x="-6" y="352" width="412" height="160" fill="#c98a5a" {OUT}/>'


def metro():
    o = ground("#d9e2ec") + "".join(f'<rect x="{x}" y="222" width="116" height="104" rx="14" fill="#3c4f7d" {OUT}/>' + line(f"M{x + 14} 300H{x + 60}M{x + 40} 262H{x + 100}", 4, "#ffd34d") for x in (10, 142, 274))
    o += line("M-5 206H405", 7) + line("M-5 206H405", 3, "#ffd34d") + "".join(line(f"M{x} 206V228", 3) + f'<path d="M{x - 11} 228H{x + 11}L{x + 7} 246H{x - 7}Z" fill="#fff" {OUT}/>' for x in (70, 136, 200, 268, 334))
    return o + f'<rect x="-6" y="346" width="412" height="80" rx="12" fill="#e2703a" {OUT}/><rect x="-6" y="426" width="412" height="80" fill="#8b98ab" {OUT}/>'


def gym():
    o = ground("#8fc7c2") + f'<rect x="16" y="206" width="368" height="150" fill="#d3f0ee" {OUT}/>' + line("M40 330L96 226M70 336L118 246M300 330L350 234", 5, "#fff")
    o += line("M30 372H370", 6) + "".join(f'<rect x="{x}" y="352" width="12" height="40" rx="3" fill="{c}" {OUT}/>' for x, c in ((44, "#c4243f"), (60, "#c4243f"), (184, "#ffd34d"), (204, "#ffd34d"), (328, "#4f79c4"), (344, "#4f79c4")))
    return o + f'<rect x="-6" y="410" width="412" height="100" fill="#4a5568" {OUT}/>'


def tapri(wet=False):
    """A roadside chai stall."""
    o = ground("#7d8fb8" if wet else "#ffc98f") + f'<rect x="60" y="250" width="280" height="150" fill="#2f7f8f" {OUT}/>'
    o += "".join(f'<path d="M{40 + i * 40} 214H{80 + i * 40}V246Q{60 + i * 40} 262 {40 + i * 40} 246Z" fill="{("#c4243f", "#fff6e4")[i % 2]}" {OUT}/>' for i in range(8))
    o += "".join(f'<rect x="{x}" y="284" width="24" height="34" rx="5" fill="#e7fbff" {OUT}/><rect x="{x + 3}" y="298" width="18" height="17" fill="{c}"/>' for x, c in ((172, "#ff9a3d"), (204, "#a8622f")))
    return o + f'<rect x="-6" y="400" width="412" height="110" fill="{"#56617e" if wet else "#c9a27c"}" {OUT}/>'


def rain():
    rnd = random.Random(3)
    o = ground("#6f82ad") + "".join(f'<rect x="{x}" y="{430 - h}" width="70" height="{h}" fill="{c}" {OUT}/>' for x, h, c in ((-10, 170, "#5a6b96"), (62, 210, "#4e5e88"), (270, 190, "#5a6b96"), (342, 150, "#4e5e88")))
    o += f'<rect x="-6" y="430" width="412" height="80" fill="#48536f" {OUT}/>'
    return o + "".join(line(f"M{x} {y}l-7 20", 2.6, "#cfe0ff") for x, y in ((rnd.randint(5, 400), rnd.randint(10, 480)) for _ in range(46)))


def airport():
    o = ground("#a9d3ee") + f'<rect x="-6" y="200" width="412" height="160" fill="#dff1fb" {OUT}/>' + line("M130 200V360M270 200V360", 5)
    o += f'<path d="M150 306Q150 286 176 286H262L286 252H300L292 290Q312 296 306 308Q300 318 280 318H176Q150 320 150 306Z" fill="#fff" {OUT}/><path d="M206 304L176 338H196L240 304Z" fill="#c4243f" {OUT}/>'
    return o + f'<rect x="-6" y="360" width="412" height="150" fill="#c9cfda" {OUT}/><rect x="126" y="384" width="148" height="34" rx="4" fill="#1d1420"/><text x="200" y="407" class="prop" font-size="17" style="fill:#ffd34d">GATE 12</text>'


def books():
    rnd = random.Random(8)
    o = ground("#e6c08e")
    for y in (268, 344, 420):
        x = 6
        while x < 392:
            w, h = rnd.randint(11, 20), rnd.randint(40, 58)
            o += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{rnd.choice(("#c4243f", "#2f7f8f", "#e8a91c", "#6b4a8f", "#4b7a4a", "#fff1d6"))}" stroke="{INK}" stroke-width="2"/>'
            x += w + 1
        o += f'<rect x="-6" y="{y}" width="412" height="11" fill="#8a5230" {OUT}/>'
    return o


def lift():
    o = ground("#b9b2c9") + f'<rect x="34" y="150" width="332" height="370" fill="#d8d3e2" {OUT}/>' + line("M200 150V500", 5) + line("M34 392H366", 9) + line("M34 392H366", 4, "#ffd34d")
    return o + f'<rect x="372" y="280" width="22" height="80" rx="5" fill="#fff" {OUT}/>' + "".join(dot(383, y, 5, c, f'stroke="{INK}" stroke-width="1.5"') for y, c in ((296, "#ffd34d"), (320, "#ff5d8f"), (344, "#ffd34d")))


# ---------------------------------------------------------------- more props
def umbrella(x, y):
    return line(f"M{x} {y}V{y + 150}", 7) + line(f"M{x} {y}V{y + 150}", 3, "#fff6e4") + f'<path d="M{x - 96} {y + 26}Q{x - 80} {y - 50} {x} {y - 52}Q{x + 80} {y - 50} {x + 96} {y + 26}Q{x + 80} {y + 12} {x + 64} {y + 26}Q{x + 48} {y + 12} {x + 32} {y + 26}Q{x} {y + 8} {x - 32} {y + 26}Q{x - 48} {y + 12} {x - 64} {y + 26}Q{x - 80} {y + 12} {x - 96} {y + 26}Z" fill="#ffd34d" {OUT}/>'


def cake(x, y):
    return (f'<rect x="{x - 34}" y="{y - 24}" width="68" height="36" rx="5" fill="#fff1d6" {OUT}/><path d="M{x - 34} {y - 12}V{y - 24}H{x + 34}V{y - 12}Q{x + 24} {y} {x + 14} {y - 10}Q{x + 2} {y + 4} {x - 10} {y - 10}Q{x - 22} {y + 2} {x - 34} {y - 12}Z" fill="#ff5d8f" {OUT}/>'
            + "".join(line(f"M{x + a} {y - 24}V{y - 40}", 4, "#4f79c4") + dot(x + a, y - 45, 4, "#ffd34d", f'stroke="{INK}" stroke-width="1.5"') for a in (-16, 0, 16)))


def book(x, y, col="#c4243f"):
    return f'<g transform="translate({x} {y}) rotate(-8)"><rect x="-21" y="-28" width="42" height="56" rx="3" fill="{col}" {OUT}/><rect x="-12" y="-17" width="24" height="13" fill="#fff1d6"/>' + line("M-14 -28V28", 2) + "</g>"


def mic(x, y):
    return line(f"M{x} {y}L{x - 8} {y + 34}", 9) + dot(x + 2, y - 8, 12, "#c9cfda", OUT) + line(f"M{x - 6} {y - 12}L{x + 9} {y - 3}M{x - 5} {y - 3}L{x + 8} {y - 13}", 1.6)


def samosa(x, y):
    return line(f"M{x} {y - 26}Q{x + 8} {y - 26} {x + 28} {y + 10}Q{x + 26} {y + 18} {x} {y + 18}Q{x - 26} {y + 18} {x - 28} {y + 10}Q{x - 8} {y - 26} {x} {y - 26}Z", 3, f="#e0a04a") + line(f"M{x - 14} {y + 8}L{x} {y - 14}L{x + 14} {y + 8}", 2.4, "#a8682a")


def roti(x, y, burnt=False):
    o = line(f"M{x - 32} {y - 4}Q{x - 38} {y - 22} {x - 12} {y - 20}Q{x - 4} {y - 32} {x + 12} {y - 20}Q{x + 40} {y - 24} {x + 32} {y - 2}Q{x + 38} {y + 16} {x + 8} {y + 10}Q{x - 6} {y + 20} {x - 18} {y + 8}Q{x - 34} {y + 12} {x - 32} {y - 4}Z", 3, f="#3a2a26" if burnt else "#efc98a")
    return o + (line(f"M{x - 10} {y - 32}q-8 -12 0 -22t0 -22M{x + 14} {y - 32}q-8 -12 0 -22t0 -22", 3.4, "#6b6470") if burnt else dot(x - 12, y - 6, 4, "#b9803e") + dot(x + 12, y - 8, 5, "#b9803e") + dot(x, y + 4, 3, "#b9803e"))


def dumbbell(x, y):
    return line(f"M{x - 26} {y}H{x + 26}", 7) + "".join(f'<rect x="{x + a}" y="{y - 17}" width="13" height="34" rx="4" fill="#4f79c4" {OUT}/>' for a in (-34, 21))


def trash(x, y):
    return line(f"M{x - 24} {y + 26}Q{x - 34} {y - 14} {x - 8} {y - 24}H{x + 8}Q{x + 34} {y - 14} {x + 24} {y + 26}Z", 3, f="#4fae4a") + line(f"M{x - 8} {y - 24}L{x - 13} {y - 36}M{x + 8} {y - 24}L{x + 13} {y - 36}", 4)


def split(left, right):
    """Two places at once, for phone chats."""
    return (f'<svg x="0" y="0" width="200" height="500" viewBox="0 0 200 500">{left}</svg>'
            f'<svg x="200" y="0" width="200" height="500" viewBox="200 0 200 500">{right}</svg>' + line("M200 0V500", 8) + line("M200 0V500", 3, "#ffd34d"))


# ---------------------------------------------------------------------- props
def table(col="#c4243f"):
    return f'<rect x="-8" y="446" width="416" height="64" fill="{col}" {OUT}/><rect x="-8" y="434" width="416" height="18" fill="#fff1d6" {OUT}/>'


def cup(x, y=422):
    return (line(f"M{x + 12} {y - 6}q12 0 10 9q-2 8 -12 6", 3) + f'<path d="M{x - 13} {y - 14}H{x + 13}L{x + 10} {y + 16}H{x - 10}Z" fill="#fdf6ec" {OUT}/>'
            + line(f"M{x - 4} {y - 24}q-6 -8 0 -14M{x + 5} {y - 24}q-6 -8 0 -14", 2.5, "#fff"))


def coconut(x, y):
    return line(f"M{x + 4} {y - 18}L{x + 16} {y - 46}", 6, "#c4243f") + dot(x, y, 25, "#4fae4a", OUT) + f'<ellipse cx="{x}" cy="{y - 17}" rx="15" ry="6" fill="#fffbe8" {OUT}/>'


def phone(x, y, tilt=0):
    return f'<g transform="translate({x} {y}) rotate({tilt})"><rect x="-14" y="-26" width="28" height="48" rx="6" fill="#1d1420" {OUT}/><rect x="-10" y="-20" width="20" height="35" rx="2" fill="#8ff0ff"/><circle cx="0" cy="-5" r="4" fill="#ff5d8f"/></g>'


def bag(x, y, col="#ff7a45"):
    return line(f"M{x - 11} {y - 30}Q{x} {y - 58} {x + 11} {y - 30}", 4) + f'<path d="M{x - 25} {y - 30}H{x + 25}L{x + 21} {y + 28}H{x - 21}Z" fill="{col}" {OUT}/>' + dot(x, y, 7, "#ffd34d", OUT)


def tiffin(x, y):
    o = line(f"M{x - 20} {y - 22}Q{x} {y - 52} {x + 20} {y - 22}", 4)
    return o + "".join(f'<rect x="{x - 27}" y="{y - 22 + i * 19}" width="54" height="19" rx="4" fill="{c}" {OUT}/>' for i, c in enumerate(("#ffd34d", "#e7e3ee", "#e7e3ee")))


def bat(x, y, tilt=0):
    return f'<g transform="translate({x} {y}) rotate({tilt})"><rect x="-4" y="-62" width="8" height="34" rx="3" fill="#c4243f" {OUT}/><path d="M-11 -30H11V34Q0 42 -11 34Z" fill="#efc07a" {OUT}/></g>'


def ball(x, y):
    return dot(x, y, 10, "#d7f04a", OUT) + line(f"M{x - 7} {y - 5}Q{x} {y} {x - 5} {y + 7}", 2, "#fff")


def dog(x, y, s=1.0, look=1, ballin=False):
    """A scruffy brown-and-white mutt, sitting."""
    o = f'<g transform="translate({x} {y}) scale({s * look} {s})">'
    o += line("M-34 34Q-62 26 -54 0", 14) + line("M-34 34Q-62 26 -54 0", 8, "#a8683c")
    o += f'<path d="M-38 62Q-46 8 -8 -8H16Q32 20 28 62Z" fill="#a8683c" {OUT}/><path d="M4 2Q22 6 22 60H4Q-6 26 4 2Z" fill="#fff6e4"/>'
    o += f'<ellipse cx="-26" cy="60" rx="17" ry="8" fill="#a8683c" {OUT}/><ellipse cx="18" cy="60" rx="12" ry="7" fill="#fff6e4" {OUT}/>'
    o += line("M-8 0Q8 10 24 0", 7, "#c4243f") + dot(10, 9, 5, "#ffd34d", OUT)
    o += f'<path d="M-20 -30Q-20 -58 8 -58Q32 -58 34 -36Q52 -34 50 -20Q46 -6 22 -6Q-20 -4 -20 -30Z" fill="#fff6e4" {OUT}/><path d="M-20 -30Q-20 -58 8 -58Q16 -44 6 -28Q-6 -18 -20 -22Z" fill="#a8683c"/>'
    o += line("M-12 -52Q-38 -52 -32 -20Q-18 -14 -10 -34Z", 3, f="#7a4526") + dot(20, -36, 4.2, INK) + dot(21.4, -37.4, 1.4, "#fff")
    o += f'<ellipse cx="46" cy="-29" rx="7" ry="5" fill="{INK}"/>' + line("M44 -22Q36 -12 26 -16", 2.6)
    o += (dot(38, -12, 9, "#d7f04a", OUT) if ballin else f'<path d="M30 -14Q32 0 38 -2Q42 -6 38 -16Z" fill="#ff6f8f" {OUT}/>')
    return o + "</g>"


# --------------------------------------------------------------------- layout
def panel(alt, art, *lines, cap=None):
    """One panel. lines are (head_x, head_top, hindi, english[, "shout"]) in the order they are spoken.
    The first bubble sits high on its speaker's side, the reply lower on the other side,
    and an optional third one squeezes in beside the reply."""
    out, bottom = "", 0
    first_right = bool(lines) and lines[0][0] > 200
    if cap:
        w = max(96, max(text_width(t, 18) for t in cap) + 26)
        out += caption(cap[0], cap[1], 0 if first_right else W - w, 0, round(w))
    for i, (hx, top, hi, en, *kind) in enumerate(lines):
        right = first_right if i % 2 == 0 else not first_right
        w = (204, 190, 170)[i]
        inner, size = w - 28, 17
        rows = max(len(wrap(hi, inner, size)), len(wrap(en, inner, size)))
        h = rows * size * 1.18 + 26
        x = W - 12 - w if right else 12
        crowded = cap and W - w - 12 < text_width(max(cap, key=len), 18) + 34     # a wide caption pushes the first bubble down
        y = (54 if crowded else 16) if i == 0 else max(bottom + 6, top - 18 - h) if i == 1 else first_bottom + 34
        if i == 0:
            first_bottom = y + h
        if y + h > top - 2 or (cap and i == 0 and w + text_width(max(cap, key=len), 18) + 30 > W and y < 44):
            print(f"  tight bubble: {hi!r} (bottom {y + h:.0f}, head {top})")
        out += say(hi, en, x, round(y), w, (hx, top), shout="shout" in kind)
        bottom = y + h
    frame = f'<rect x="2.5" y="2.5" width="395" height="495" fill="none" stroke="{INK}" stroke-width="5" pointer-events="none"/>'
    svg = f'<svg viewBox="0 0 {W} {H}" role="group" aria-label="{html.escape(alt)}"><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{art}{out}{frame}</svg></svg>'
    return {"alt": alt, "svg": svg}
