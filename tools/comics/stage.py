"""Turns stories.txt into drawn panels: picks positions, gestures, camera distance and props."""
import pathlib
import random

from kit import *  # noqa: F401,F403
import kit

FULL = {"hijo": 79, "aarav": 73, "sameer": 60, "bunty": 57, "uncle": 48, "aunty": 72, "kiara": 58}
FRONTS = {"table", "desk", "seats"}
MOODS = {"gaze", "smile", "soft", "grin", "laugh", "wink", "smirk", "cold", "oops"}


def place(name, rnd):
    if "/" in name:
        a, b = name.split("/")
        return split(place(a, rnd), place(b, rnd))
    if name == "rooftop":
        return rooftop(rnd.choice((0, 40, 80, 130, 170)), moon=(rnd.choice((60, 200, 330)), 226))
    if name == "blackout":
        return blackout()
    if name in ("beach", "dusk", "night"):
        return beach({"beach": "sunset"}.get(name, name))
    if name == "park":
        return park() + petals()
    if name == "tapriwet":
        return tapri(True)
    return getattr(kit, name)()


def hands(mood, rnd, near):
    """Where the hands go. `near` is the hand closest to the other person; sides are mirrored later."""
    far = (52, rnd.choice((104, 130, 150)))
    pose = {
        "laugh": rnd.choice(((-16, 62), (44, 70))), "oops": rnd.choice(((40, 24), (50, 56))), "grin": rnd.choice(((46, 74), (58, 92), (38, 24))),
        "wink": rnd.choice(((44, 76), (52, 88))), "soft": (30, 104), "smile": rnd.choice(((44, 96), (54, 84), (34, 104))),
        "gaze": rnd.choice(((40, 100), (56, 90), (30, 34))), "smirk": rnd.choice(((36, 98), (50, 82))), "cold": (-16, 114),
    }[mood]
    if mood == "cold":
        return pose, (-18, 122)
    if mood == "oops" and rnd.random() < .5:
        far = (46, 40)
    return pose, far


def prop(name, i):
    """Centre-stage props. On a table they stand on it; otherwise they are held."""
    t = i["table"]
    y = 420 if t else 440
    return {
        "cups": lambda: cup(176) + cup(226), "cupsL": lambda: cup(180, 432) + cup(222, 432), "coco": lambda: coconut(200, y), "phone": lambda: phone(172, 412, 10),
        "phoneR": lambda: phone(228, 420, -10), "phones": lambda: phone(144, 428, 8) + phone(262, 428, -8), "dog": lambda: dog(204, 436, 1.02, -1),
        "bag": lambda: bag(200, 444), "tiffin": lambda: tiffin(202, 440), "ball": lambda: ball(200, 452), "bat": lambda: bat(200, 436, 14),
        "book": lambda: book(190, 440, "#2f7f8f"), "bookred": lambda: book(214, 440), "bookboard": lambda: f'<rect x="170" y="400" width="66" height="84" rx="3" fill="#a8622f" {OUT}/><rect x="176" y="410" width="54" height="68" fill="#fff" {OUT}/>' + line("M186 440q10 -20 20 0t18 -4M188 458h28", 2.4),
        "samosaboard": lambda: f'<rect x="166" y="394" width="72" height="92" rx="3" fill="#a8622f" {OUT}/><rect x="172" y="404" width="60" height="76" fill="#fff" {OUT}/>' + samosa(202, 446),
        "samosa": lambda: samosa(200, 416), "roti": lambda: roti(200, 420), "burnt": lambda: roti(200, 420, True), "cake": lambda: cake(200, 422),
        "bill": lambda: f'<rect x="180" y="398" width="42" height="42" rx="2" fill="#fff" {OUT}/>' + line("M188 410H212M188 420H206", 2.4) + line("M188 431H214", 2.4, "#c4243f"),
        "letter": lambda: f'<rect x="170" y="424" width="64" height="42" rx="3" fill="#ffd34d" {OUT}/>' + line("M170 426L202 450L234 426", 3) + dot(202, 450, 6, "#c4243f", OUT),
        "fries": lambda: "".join(f'<rect x="{x}" y="{390 + abs(x - 197) // 3}" width="6" height="30" fill="#ffd34d" stroke="{INK}" stroke-width="1.6"/>' for x in range(178, 220, 7)) + f'<path d="M172 408H226L218 438H180Z" fill="#c4243f" {OUT}/>',
        "popcorn": lambda: popcorn(204, 430), "glass": lambda: glass(204, 440), "mic": lambda: mic(238, 412), "micL": lambda: mic(166, 400), "dumbbell": lambda: dumbbell(204, 470),
        "trash": lambda: trash(170, 460) + trash(232, 460),
    }[name]()


def draw(spec, n, seed):
    rnd = random.Random(f"{seed}-{n}")
    names = []
    for who, mood, *_ in spec["lines"]:
        if who not in names:
            names.append(who)
    hero = seed.split("-")[0]
    names.sort(key=lambda w: w != hero)            # the hero stands on the left
    assert 1 <= len(names) <= 2, (seed, n, names)
    moods = {}
    for who, mood, *_ in spec["lines"]:
        moods[who] = mood                          # the last thing they feel is what we draw
    props, twin = spec["props"], "/" in spec["place"]
    info = {"table": bool(FRONTS & set(props))}
    close = not props and not spec["behind"] and not twin and n in (2, 5) and rnd.random() < .75
    s = 1.3 if close else 1.1 if twin else rnd.choice((1.12, 1.16))
    art = place(spec["place"], rnd)
    if "umbrella" in props:
        art += umbrella(200, 262)
    spots = {1: (202,), 2: (166, 236)}.get(len(spec["behind"]), ())
    for (who, mood), x in zip(spec["behind"], spots):
        near, far = hands(mood, rnd, 1)
        art += person(who, x, 330, mood, 1 if x < 200 else -1, (-abs(far[0]), far[1]), (abs(near[0]), near[1]), s=.7)
    tops = {}
    for i, who in enumerate(names):
        side = 1 if i == 0 else -1
        x = (104, 300)[i]
        y = (346 if close else 334) + (4 if who in WOMEN else 0)
        near, far = hands(moods[who], rnd, side)
        if info["table"]:
            near, far = (near[0], min(near[1], 100)), (far[0], min(far[1], 100))
        phone_hand = {"phone": 0, "phones": i, "phoneR": 1}
        if any(p in phone_hand and phone_hand[p] == i for p in props):
            near = (44 if twin else 60, 84)
        if "micL" in props and who == hero:
            near = (52, 62)
        if "mic" in props and i == 1:
            near = (58, 80)
        holds = {"umbrellaL": (0, 56), "umbrellaR": (1, 56), "umbrella": (0, 82)}   # who holds the umbrella, and how far they reach
        for p, (holder, reach) in holds.items():
            if p in props and holder == i:
                near = (reach, 74)
        left, right = ((-far[0], far[1]), near) if side == 1 else ((-near[0], near[1]), far)
        tilt = side * {"laugh": 6, "oops": -5, "cold": -2, "wink": 6, "grin": rnd.choice((-4, 4))}.get(moods[who], rnd.choice((3, 5)))
        art += person(who, x, y, moods[who], side, left, right, s=s, tilt=tilt)
        tops[who] = (x, round(y - FULL.get(who, 54) * s - 4))
    if "umbrellaR" in props:
        art += umbrella(236, 262)
    if "umbrellaL" in props:
        art += umbrella(168, 262)
    if "table" in props:
        art += table(random.Random(seed).choice(("#c4243f", "#2f7f8f", "#8e2f6b")) if spec["place"] == "cafe" else "#a8622f")
    if "desk" in props:
        art += f'<rect x="-8" y="446" width="416" height="64" fill="#8a4b34" {OUT}/><rect x="-8" y="434" width="416" height="18" fill="#c47d52" {OUT}/>'
    if "seats" in props:
        art += seats(456, "#d8365c", (-30, 112, 254, 396), 134)
    for p in props:
        if p not in FRONTS and not p.startswith("umbrella"):
            art += prop(p, info)
    said = [(tops[w][0], tops[w][1], hi, en, *(["shout"] if loud else [])) for w, m, hi, en, loud in spec["lines"] if hi]
    where = {"dusk": "beach at dusk", "night": "beach at night", "tapri": "chai stall", "tapriwet": "chai stall in the rain", "books": "bookshop"}.get(spec["place"], spec["place"].replace("/", " and "))
    alt = f"Panel {n}: {' and '.join(w.title() for w in names)}, {where}."
    return panel(alt, art, *said, cap=spec["cap"])


def load(path=pathlib.Path(__file__).with_name("stories.txt")):
    strips, cur = [], None
    for no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        t = raw.strip()
        if not t or (t.startswith("#") and not t.startswith("##")):
            continue
        try:
            if t.startswith("##"):
                sid, title, color = (x.strip() for x in t[2:].split("|"))
                cur = {"id": sid, "title": title, "color": color, "panels": []}
                strips.append(cur)
            elif t.startswith(">"):
                cap, where, props, *behind = (x.strip() for x in t[1:].split("|"))
                cur["panels"].append({"cap": tuple(x.strip() for x in cap.split(" = ")) if cap else None, "place": where, "props": props.split(),
                                      "behind": [tuple(b.split(".")) for b in (behind[0].split() if behind else [])], "lines": []})
            else:
                head, text = t.split(":", 1)
                who, mood = head.split(".")
                loud, mood = mood.endswith("!"), mood.rstrip("!")
                hi, _, en = text.strip().partition(" = ")
                assert who in kit.LOOKS and mood in MOODS and bool(hi) == bool(en), "unknown name or mood, or no translation"
                cur["panels"][-1]["lines"].append((who, mood, hi, en, loud))
        except Exception as e:
            raise SystemExit(f"stories.txt line {no}: {t!r}: {e}")
    for s in strips:
        if len(s["panels"]) != 6:
            raise SystemExit(f'{s["id"]} has {len(s["panels"])} panels, not 6')
    return strips
