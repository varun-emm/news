#!/usr/bin/env python3
"""All the comic strips. Run from the repo root:

    python3 tools/comics/strips.py      writes comics.json and comics/<id>.json

The first seven strips are drawn by hand below. All the others are short scripts in stories.txt, staged by stage.py;
add new strips there. One strip = one continuous story in six panels.
Each spoken line is (head_x, head_top, "Hinglish", "English"), in the order it is said.
Aarav: Gen Z, curly hair, fun and flirty; the women always answer back.
Hijo: Gen Z, side fade with a spiked top, easy social charm; mixes new friends, social skills, gang plans, light flirting.
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *  # noqa: E402,F403

STRIPS = []


def strip(id, char, title, color, *panels):
    assert len(panels) == 6, id
    STRIPS.append({"id": id, "char": char, "title": title, "color": color, "panels": list(panels)})


TOP = 254   # top of a standard head drawn at y=330

# ======================================================================= AARAV
strip("aarav-01", "aarav", "Beta Version", "#8c3f7f",
    panel("A rooftop party. Aarav and Ira bump into each other and her drink splashes on him.",
        rooftop(0) + person("aarav", 112, 332, "oops", 1, (-62, 60), (40, 130), tilt=-8, stain=True)
        + person("ira", 296, 334, "oops", -1, (-46, 96), (58, 70), tilt=8) + splash(206, 412) + glass(238, 450, -50),
        (300, 268, "Arre! Dekh ke nahi chal sakte?", "Hey! Can't you look where you're going?"),
        (116, 250, "Dekh hi raha tha. Tabhi toh takraya.", "I was looking. At you. That's why we crashed."), cap=("Party, 10 baje", "Party, 10 pm")),
    panel("Ira hands Aarav a tissue, unimpressed.",
        rooftop(40) + person("aarav", 104, 344, "gaze", 1, (-50, 150), (56, 98), s=1.35, tilt=4, stain=True)
        + person("ira", 306, 348, "cold", -1, (-62, 88), (40, 140), s=1.3, tilt=-3) + tissue(210, 456),
        (306, 270, "Smooth. Yeh line kitno pe try ki?", "Smooth. How many people got that line?"),
        (106, 244, "Beta version hai. Tum pehli tester ho!", "It's the beta version. You're my first tester!")),
    panel("Ira folds her arms and rates him while his friends watch.",
        rooftop(80) + person("bunty", 176, 322, "oops", 1, (-50, 130), (44, 60), s=.72) + person("neha", 236, 326, "oops", -1, (-30, 60), (34, 60), s=.72)
        + person("aarav", 88, 336, "grin", 1, (-50, 150), (46, 74), s=1.15, tilt=-4, stain=True) + person("ira", 320, 338, "cold", -1, (18, 122), (-20, 112), s=1.15, tilt=5),
        (316, 268, "Rating:\n10 mein se 2.", "Rating:\n2 out of 10."),
        (90, 250, "Do? Matlab scope hai!", "Two? So there's scope!")),
    panel("Ten minutes later at the bar, she almost smiles.",
        rooftop(130, moon=(300, 96)) + person("aarav", 112, 332, "wink", 1, (-50, 100), (52, 72), s=1.2, tilt=6, stain=True)
        + person("ira", 296, 338, "smirk", -1, (-46, 88), (40, 96), s=1.18, tilt=-6) + bar(),
        (296, 268, "Tum na, walking red flag ho.", "You are a walking red flag."),
        (114, 246, "Red flag nahi, red carpet. Welcome!", "Not a red flag, a red carpet. Welcome!"), cap=("10 minute baad", "10 minutes later")),
    panel("Ira bursts out laughing and Aarav catches it.",
        rooftop(130, moon=(70, 214)) + person("aarav", 94, 342, "grin", 1, (-50, 150), (58, 52), s=1.25, tilt=-5, stain=True)
        + person("ira", 296, 346, "laugh", -1, (-20, 62), (40, 130), s=1.38, tilt=8),
        (92, 250, "Ruko! Tum hasi. Maine dekha!", "Wait! You laughed. I saw that!"),
        (300, 262, "Lowkey funny ho. Highkey annoying.", "You're lowkey funny. Highkey annoying.")),
    panel("Ira hands him a tissue with her number on it. His friends cheer.",
        rooftop(170, moon=(210, 200)) + person("bunty", 176, 326, "laugh", -1, (-50, 20), (50, 20), s=.68) + person("neha", 232, 330, "laugh", -1, (-36, 24), (36, 24), s=.68)
        + person("aarav", 92, 336, "grin", 1, (-50, 150), (62, 104), s=1.18, tilt=4, stain=True) + person("ira", 314, 340, "smirk", -1, (-64, 92), (42, 140), s=1.18, tilt=-6) + tissue(202, 452, number=True),
        (312, 270, "Mera number. Shirt ka bill bhej dena.", "My number. Send me the bill for the shirt."),
        (94, 248, "Bill nahi, dinner ka invite aayega.", "No bill. You're getting a dinner invite."), cap=("Raat 1 baje", "1 am")))

strip("aarav-02", "aarav", "Flight Mode", "#b4492f",
    panel("Sunset at a beach cafe. Zoya, an air hostess, has been waiting. Aarav arrives late.",
        beach() + person("aarav", 110, 332, "grin", 1, (-50, 150), (30, 20), tilt=-6) + person("zoya", 298, 336, "cold", -1, (18, 120), (-18, 112), tilt=3),
        (298, 272, "Tum 10 minute late ho.", "You're 10 minutes late."),
        (112, 250, "Flight delay thi. Mere baal ready nahi the.", "Flight delay. My hair wasn't ready."), cap=("Beach, shaam", "Beach, evening")),
    panel("Zoya raises an eyebrow. She hears excuses for a living.",
        beach() + person("aarav", 104, 344, "gaze", 1, (-50, 150), (50, 96), s=1.32, tilt=5) + person("zoya", 304, 348, "smirk", -1, (-46, 120), (40, 140), s=1.3, tilt=-4),
        (304, 272, "Main air hostess hoon. Bahane roz sunti hoon.", "I'm an air hostess. I hear excuses every day."),
        (106, 246, "Toh mera wala business class maan lo.", "Then count mine as business class.")),
    panel("They sit down with coconuts. Aarav looks around nervously for show.",
        beach("dusk") + person("aarav", 108, 332, "oops", 1, (-50, 104), (30, 58), tilt=-3) + person("zoya", 296, 336, "smile", -1, (-46, 92), (40, 104), tilt=4) + table() + coconut(172, 420) + coconut(232, 420),
        (110, 250, "Emergency exit kis taraf hai?", "Which way is the emergency exit?"),
        (296, 270, "Kyun? Abhi se bhaag rahe ho?", "Why? Running away already?")),
    panel("Aarav leans in with a line. Zoya is amused but not sold.",
        beach("dusk") + person("aarav", 108, 332, "wink", 1, (-50, 104), (44, 76), s=1.18, tilt=7) + person("zoya", 296, 338, "laugh", -1, (-20, 66), (40, 104), s=1.16, tilt=6) + table() + coconut(196, 420),
        (110, 246, "Nahi. Tum hasi, toh dil crash land ho gaya.", "No. You smiled and my heart crash-landed."),
        (296, 268, "Yeh line pakka economy class ki thi.", "That line was definitely economy class.")),
    panel("Aarav's phone lights up. Zoya points at it and he hands it over.",
        beach("night") + person("aarav", 106, 332, "gaze", 1, (-50, 104), (58, 84), tilt=3) + person("zoya", 298, 336, "smirk", -1, (-56, 78), (40, 104), tilt=-4) + table() + phone(200, 404, 12) + coconut(270, 420),
        (298, 270, "Phone flight mode pe. Tab baat karungi.", "Phone on flight mode. Then we'll talk."),
        (108, 250, "Done. Ab poora signal tumhari taraf.", "Done. Now my full signal is on you."), cap=("Thodi der baad", "A little later")),
    panel("Under the moon, Zoya gets up to leave. She is smiling.",
        beach("night") + person("aarav", 104, 334, "grin", 1, (-50, 150), (40, 24), s=1.16, tilt=-4) + person("zoya", 304, 338, "smile", -1, (-46, 130), (46, 40), s=1.14, tilt=5),
        (304, 270, "Kal Dubai ki flight hai. Parso milein?", "I fly to Dubai tomorrow. Day after?"),
        (106, 248, "Parso pakka. Is baar on-time departure!", "Day after, for sure. On-time departure!"),
        (304, 270, "Dekhte hain.", "We'll see.")))

strip("aarav-03", "aarav", "Dog Mom", "#1f6f5c",
    panel("A match on a dating app. Aarav texts from the office, Tara from the park.",
        split(office(), park()) + person("aarav", 100, 336, "gaze", 1, (-46, 110), (34, 92), s=1.1) + person("tara", 302, 340, "smile", -1, (-28, 92), (40, 140), s=1.1) + phone(142, 428, 8) + phone(268, 430, -8),
        (102, 256, "Bio mein 'dog mom' likha hai. Interview kab hai?", "Your bio says 'dog mom'. When's my interview?"),
        (302, 276, "Pehle apna CV bhejo.", "Send me your CV first."), cap=("It's a match", "It's a match")),
    panel("Aarav types his skills with full confidence.",
        split(office(), park()) + person("aarav", 100, 336, "grin", 1, (-46, 110), (30, 84), s=1.1, tilt=-5) + person("tara", 302, 340, "smirk", -1, (-28, 88), (40, 140), s=1.1, tilt=4) + phone(136, 420, 8) + phone(268, 426, -8),
        (102, 256, "Skills: chai banana, curls sambhalna, hasana.", "Skills: making chai, managing curls, making you laugh."),
        (302, 276, "Aur weakness?", "And your weakness?")),
    panel("He admits a weakness. Tara refuses to use it.",
        split(office(), park()) + person("aarav", 100, 336, "wink", 1, (-46, 110), (26, 22), s=1.1, tilt=6) + person("tara", 302, 340, "laugh", -1, (-20, 60), (40, 140), s=1.1, tilt=6),
        (102, 256, "Koi baalon ki tareef kare, toh pighal jaata hoon.", "One compliment on my hair and I melt."),
        (302, 276, "Theek hai. Main bilkul nahi karungi.", "Noted. I will never give you one.")),
    panel("Neha catches Aarav smiling at his phone in the office.",
        office() + person("aarav", 106, 334, "oops", 1, (-46, 96), (40, 84), tilt=-4) + person("neha", 300, 340, "cold", -1, (18, 120), (-18, 112), tilt=4) + desk() + phone(172, 420, 14),
        (300, 274, "Meeting mein kise dekh ke muskura rahe ho?", "Who are you smiling at in a meeting?"),
        (108, 252, "Client hai. Bahut tough client.", "It's a client. A very tough client.")),
    panel("Tara sets the final round. Aarav is worried about the judge.",
        split(office(), park()) + person("aarav", 100, 336, "oops", 1, (-22, 24), (26, 24), s=1.1, tilt=-4) + person("tara", 292, 336, "smirk", -1, (-34, 110), (40, 140), s=1.02, tilt=-4) + dog(356, 440, .9, -1),
        (296, 270, "Shaam ko park aao. Final round Bruno lega.", "Come to the park. Bruno takes the final round."),
        (102, 256, "Dog ko impress karna? Yeh toh hard mode hai.", "Impress the dog? That's hard mode.")),
    panel("In the park, Bruno the dog leans happily on Aarav.",
        park() + petals() + person("aarav", 100, 334, "laugh", 1, (-50, 150), (52, 108), s=1.14, tilt=5) + person("tara", 314, 338, "smile", -1, (-46, 130), (40, 140), s=1.12, tilt=-4) + dog(206, 432, 1.08, -1),
        (314, 268, "Congrats. Bruno ne tumhe pass kar diya.", "Congrats. Bruno has passed you."),
        (102, 250, "Aur Bruno ki mom ne?", "And Bruno's mom?"),
        (314, 268, "Probation pe ho.", "You're on probation."), cap=("Shaam, park", "Evening, park")))

strip("aarav-04", "aarav", "Galat Seat", "#a8323e",
    panel("At the theatre, Aarav is already sitting in Meera's seat.",
        theatre() + person("aarav", 108, 336, "gaze", 1, (-50, 120), (48, 60), tilt=4) + seats(452, "#d8365c", (-30, 112, 254, 396), 134) + person("meera", 304, 318, "cold", -1, (18, 118), (-18, 110), tilt=3),
        (304, 250, "Excuse me, yeh meri seat hai.", "Excuse me, this is my seat."),
        (110, 254, "Matlab hamara taste same hai.", "So we have the same taste."), cap=("Friday, 9 baje", "Friday, 9 pm")),
    panel("Meera shows him her ticket. Aarav is one seat off.",
        theatre() + person("aarav", 104, 346, "oops", 1, (-50, 130), (40, 60), s=1.3, tilt=-4) + person("meera", 304, 348, "smirk", -1, (-62, 80), (40, 140), s=1.28, tilt=-4)
        + f'<g transform="translate(212 446) rotate(-8)"><rect x="-32" y="-17" width="64" height="34" rx="4" fill="#ffd34d" {OUT}/><text x="0" y="7" class="prop" font-size="18">G 11</text></g>',
        (304, 274, "Yeh G11 hai. Tum G12 ho.", "This is G11. You are G12."),
        (106, 250, "Ek seat ki galti. Destiny ne typing mistake kar di.", "One seat off. Destiny made a typo.")),
    panel("They sit. Aarav has been eating from the wrong popcorn tub.",
        theatre() + person("aarav", 108, 336, "grin", 1, (-50, 120), (62, 90), tilt=5) + person("meera", 292, 340, "cold", -1, (-30, 120), (40, 120), tilt=-5) + seats(456, "#d8365c", (-30, 112, 254, 396), 134) + popcorn(204, 428),
        (292, 274, "Yeh popcorn bhi mera hai.", "This popcorn is mine too."),
        (110, 254, "Sorry! Main toh quality check kar raha tha.", "Sorry! I was only doing a quality check.")),
    panel("The lights go down. Aarav plays the brave one.",
        theatre() + person("aarav", 108, 336, "wink", 1, (-50, 120), (58, 98), tilt=6) + person("meera", 292, 340, "smirk", -1, (-34, 120), (40, 120), tilt=4) + seats(456, "#d8365c", (-30, 112, 254, 396), 134) + popcorn(210, 432),
        (110, 254, "Horror film hai. Darr lage toh haath pakad lena.", "It's a horror film. Hold my hand if you get scared."),
        (292, 274, "Main nahi darti. Tum dekh lo.", "I don't get scared. Worry about yourself."), cap=("Film shuru", "Film starts")),
    panel("A jump scare. Popcorn flies everywhere. Aarav screams and Meera laughs.",
        theatre() + person("aarav", 108, 338, "oops", 1, (-42, 10), (44, 10), s=1.18, tilt=-10) + person("meera", 294, 342, "laugh", -1, (-54, 84), (40, 120), s=1.14, tilt=6) + seats(462, "#d8365c", (-30, 112, 254, 396), 134)
        + "".join(dot(x, y, 8, "#fff3b0", OUT) for x, y in ((186, 280), (214, 318), (176, 356), (236, 262), (204, 392), (226, 430), (30, 286), (190, 440))),
        (108, 252, "AAAA! Yeh kya tha?!", "AAAH! What was that?!", "shout"),
        (294, 272, "Haath chahiye?", "Need a hand?")),
    panel("After the film they walk out. Meera has decided the next one.",
        mall() + person("aarav", 104, 334, "grin", 1, (-50, 150), (30, 26), s=1.16, tilt=-4) + person("meera", 304, 338, "smirk", -1, (-46, 130), (40, 140), s=1.14, tilt=-5),
        (304, 270, "Next time comedy. Ticket main book karungi.", "Comedy next time. I'll book the tickets."),
        (106, 248, "G11 aur G12. Fixed!", "G11 and G12. Locked in!"), cap=("Film ke baad", "After the film")))

# ======================================================================== HIJO
strip("hijo-01", "hijo", "Naya Banda", "#4a5fa8",
    panel("At the office, Neha points out a new colleague sitting alone and silent.",
        office() + person("sameer", 206, 334, "cold", 0, (-30, 100), (30, 100), s=.68) + person("hijo", 92, 334, "gaze", 1, (-50, 104), (40, 104), tilt=3) + person("neha", 320, 340, "smile", -1, (-40, 96), (40, 104)) + desk(),
        (320, 272, "Woh naya hai. Subah se chup hai.", "He's new. He's been quiet since morning."),
        (94, 252, "Chup nahi, buffering ho raha hai.", "Not quiet. Just buffering."), cap=("Office, 11 baje", "Office, 11 am")),
    panel("Hijo walks over with two cups and an easy question.",
        office() + person("hijo", 106, 332, "smile", 1, (-50, 104), (52, 86), tilt=5) + person("sameer", 298, 336, "oops", -1, (-40, 110), (40, 110), tilt=-4) + desk(),
        (108, 250, "Hi! Main Hijo. Chai ya coffee?", "Hi! I'm Hijo. Chai or coffee?"),
        (298, 262, "Umm... chai.", "Umm... chai.")),
    panel("Hijo asks who makes the best chai at home. Sameer softens.",
        office() + person("hijo", 104, 344, "grin", 1, (-50, 110), (44, 110), s=1.3, tilt=4) + person("sameer", 300, 348, "gaze", -1, (-46, 120), (46, 120), s=1.26, tilt=-3),
        (106, 250, "Sahi jawab! Sabse achhi chai kaun banata hai?", "Right answer! Who makes the best chai?"),
        (300, 266, "Meri Nani. Adrak wali.", "My Nani. With ginger.")),
    panel("One more question and Sameer lights up.",
        office() + person("hijo", 104, 334, "smile", 1, (-50, 104), (40, 100), tilt=6) + person("sameer", 298, 336, "laugh", -1, (-56, 60), (56, 60), s=1.16, tilt=5) + desk(),
        (106, 250, "Nani kahan rehti hain?", "Where does your Nani live?"),
        (298, 262, "Indore! Wahan ka poha khaya hai? Life badal jaati hai!", "Indore! Had the poha there? It changes your life!")),
    panel("Hijo introduces Sameer to everyone by something he loves.",
        office() + person("bunty", 300, 322, "laugh", -1, (-50, 100), (50, 24), s=.98) + person("neha", 364, 338, "smile", -1, (-36, 104), (36, 104), s=.9) + person("sameer", 200, 336, "soft", 1, (-44, 110), (44, 110), s=.98) + person("hijo", 84, 334, "grin", 1, (-50, 104), (76, 72)) + desk(),
        (88, 250, "Guys, yeh Sameer hai. Poha expert, Indore se!", "Guys, this is Sameer. Poha expert from Indore!"),
        (300, 252, "Bhai! Breakfast wala dost mil gaya!", "Bro! We've found our breakfast friend!")),
    panel("The next day Sameer brings poha for the whole team.",
        office() + person("neha", 200, 330, "laugh", 1, (-36, 24), (36, 24), s=.74) + person("hijo", 94, 334, "soft", 1, (-50, 104), (40, 100), tilt=3) + person("sameer", 306, 336, "laugh", -1, (-60, 92), (50, 104), s=1.14, tilt=4) + desk() + tiffin(222, 412),
        (306, 260, "Poha laya hoon. Sabke liye!", "I brought poha. For everyone!"),
        (96, 250, "Dekha? Bas teen sawaal chahiye the.", "See? It only took three questions."), cap=("Agle din", "The next day")))

strip("hijo-02", "hijo", "Teen Se Chhe", "#2f7a4b",
    panel("On the rooftop, Bunty announces another cancelled trip. Neha sighs.",
        rooftop(20) + person("neha", 214, 330, "cold", -1, (-30, 110), (30, 110), s=.8) + person("bunty", 310, 330, "cold", -1, (-50, 130), (56, 60), tilt=-4) + person("hijo", 96, 332, "gaze", 1, (-50, 150), (46, 80), tilt=4),
        (310, 262, "Goa plan phir cancel. Sab busy hain.", "Goa is cancelled again. Everyone's busy."),
        (98, 250, "Goa cancel hai, Sunday nahi. Kal park!", "Goa is cancelled, Sunday isn't. Park tomorrow!")),
    panel("Sunday in the park. Hijo turns up with a cricket bat.",
        park() + petals() + person("bunty", 354, 330, "smile", -1, (-50, 150), (50, 150), s=.96) + person("neha", 274, 340, "cold", -1, (18, 120), (-18, 112)) + person("hijo", 98, 334, "grin", 1, (-50, 150), (58, 92), tilt=-4) + bat(166, 420, 12),
        (276, 272, "Teen log hain. Isme hoga kya?", "There are three of us. What can we even do?"),
        (100, 252, "Wahi jo bachpan mein hota tha. Cricket!", "What we did as kids. Cricket!"), cap=("Sunday, park", "Sunday, park")),
    panel("The ball rolls away and Tara's dog Bruno grabs it.",
        park() + petals() + person("hijo", 98, 334, "laugh", 1, (-50, 150), (54, 70), tilt=5) + person("tara", 324, 338, "oops", -1, (-46, 130), (40, 140)) + dog(214, 436, 1.05, 1, ballin=True),
        (324, 270, "Sorry! Bruno ne aapki ball le li.", "Sorry! Bruno took your ball."),
        (100, 252, "Sorry kyun? Humein fielder mil gaya!", "Why sorry? We just found a fielder!")),
    panel("Hijo recruits Meera, who was reading nearby, as umpire.",
        park() + petals() + person("hijo", 102, 334, "smile", 1, (-50, 150), (54, 80), s=1.16, tilt=5) + person("meera", 302, 338, "smirk", -1, (-46, 120), (40, 140), s=1.14, tilt=-3),
        (104, 248, "Hi! Umpire chahiye. Aap fair lagti ho.", "Hi! We need an umpire. You look fair."),
        (302, 270, "Fair hoon. Friendly nahi.", "Fair, yes. Friendly, no.")),
    panel("Meera gives Bunty out at once. Bunty is outraged.",
        park() + petals() + person("hijo", 206, 322, "laugh", -1, (-44, 24), (44, 24), s=.78) + person("meera", 98, 338, "cold", 1, (-46, 130), (30, 4), tilt=3) + person("bunty", 308, 332, "oops", -1, (-52, 60), (54, 60), s=1.14, tilt=-6) + bat(252, 428, -24),
        (100, 264, "Out! Next batsman.", "Out! Next batter."),
        (308, 260, "Kya?! Abhi toh bat pakda tha!", "What?! I'd only just picked up the bat!", "shout")),
    panel("Sunset. The group has doubled, dog included.",
        ground("#ffb38a") + dot(200, 300, 44, "#ffe07a", OUT) + f'<path d="M-6 380Q90 340 200 372Q310 336 406 374V506H-6Z" fill="#7fb35c" {OUT}/>'
        + person("tara", 158, 326, "laugh", 1, (-36, 100), (36, 100), s=.8) + person("meera", 230, 326, "soft", -1, (-36, 100), (36, 100), s=.8) + person("bunty", 366, 330, "laugh", -1, (-50, 120), (50, 120), s=.9)
        + person("neha", 304, 344, "smile", -1, (-40, 120), (40, 120), s=1.04) + person("hijo", 86, 336, "soft", 1, (-50, 150), (50, 130), s=1.12, tilt=4) + dog(196, 446, .86, 1, ballin=True),
        (304, 278, "Teen aaye the. Chhe ho gaye!", "Three of us came. Now we're six!"),
        (88, 254, "Plan chhota rakho, gang badi ban jaati hai.", "Keep the plan small. The gang gets big."), cap=("Shaam", "Evening")))

strip("hijo-03", "hijo", "Didi ka Gift", "#8e4a9e",
    panel("In a boutique at the mall, Hijo asks Riya, a stranger, for help.",
        mall() + person("hijo", 106, 334, "smile", 1, (-50, 150), (44, 70), tilt=5) + person("riya", 300, 338, "cold", -1, (-28, 96), (30, 92), tilt=-3),
        (108, 252, "Hi, aapka taste accha hai. Ek help chahiye.", "Hi, you have good taste. I need some help."),
        (300, 270, "Yeh pickup line hai ya problem?", "Is this a pickup line or a problem?"), cap=("Mall, 5 baje", "Mall, 5 pm")),
    panel("Hijo confesses last year's gift disaster.",
        mall() + person("hijo", 104, 344, "oops", 1, (-50, 150), (30, 30), s=1.3, tilt=-5) + person("riya", 302, 348, "oops", -1, (-28, 96), (30, 92), s=1.28, tilt=4),
        (106, 248, "Problem. Pichhle saal Didi ko mop gift kiya tha.", "Problem. Last year I gave my sister a mop."),
        (302, 272, "Mop?! Okay, case serious hai.", "A mop?! Okay, this case is serious.")),
    panel("Riya takes charge and asks about his sister.",
        mall() + person("hijo", 106, 334, "grin", 1, (-50, 150), (46, 74), tilt=4) + person("riya", 300, 338, "smile", -1, (-46, 84), (34, 100), tilt=-4),
        (300, 270, "Didi kaisi hain? Calm ya loud?", "What's your sister like? Calm or loud?"),
        (108, 252, "Ghar pe calm. Traffic mein very loud.", "Calm at home. Very loud in traffic.")),
    panel("Riya picks an orange dupatta. Hijo listens and thanks her properly.",
        mall() + person("hijo", 104, 334, "smile", 1, (-50, 150), (40, 100), s=1.16, tilt=5) + person("riya", 302, 338, "smile", -1, (-28, 92), (30, 88), s=1.16, tilt=-5),
        (302, 268, "Toh yeh orange. Bold hai, par soft.", "Then this orange. Bold, but soft."),
        (106, 250, "Wah! Aapne toh Didi ko bina mile samajh liya.", "Wow! You get her without even meeting her.")),
    panel("Hijo offers a thank-you coffee. Riya sets one condition.",
        mall() + person("hijo", 106, 334, "soft", 1, (-50, 150), (56, 96), tilt=4) + person("riya", 300, 338, "smirk", -1, (-28, 96), (30, 92), tilt=-4) + bag(176, 444),
        (108, 252, "Thank you coffee? Sirf paanch minute.", "A thank-you coffee? Just five minutes."),
        (300, 270, "Ek shart. Didi ka reaction dikhana padega.", "One condition. I get to see her reaction.")),
    panel("Over coffee, his sister's reply arrives. Riya laughs.",
        mall() + person("hijo", 104, 334, "oops", 1, (-50, 104), (56, 88), s=1.14, tilt=-3) + person("riya", 300, 338, "laugh", -1, (-20, 66), (40, 104), s=1.12, tilt=6) + table("#8e2f6b") + phone(176, 408, 10) + cup(222) + cup(262),
        (106, 250, "Didi bol rahi hai: 'Jisne choose kiya, use ghar lao!'", "She says: 'Bring home whoever chose this!'"),
        (300, 270, "Pehle coffee khatam karo, Hijo.", "Finish your coffee first, Hijo."), cap=("40 min baad", "40 min later")))


# ============================================================ strips written in stories.txt
import stage  # noqa: E402

for t in stage.load():
    strip(t["id"], t["id"].split("-")[0], t["title"], t["color"], *[stage.draw(p, n, t["id"]) for n, p in enumerate(t["panels"], 1)])


def build(root="."):
    root = pathlib.Path(root)
    (root / "comics").mkdir(exist_ok=True)
    index = []
    for s in sorted(STRIPS, key=lambda s: (s["id"].split("-")[1], s["char"])):   # Aarav and Hijo take turns
        for p in s["panels"]:       # trim long decimals and gaps to keep the files small
            p["svg"] = re.sub(r"(\d\.\d)\d+", r"\1", re.sub(r">\s+<", "><", p["svg"]))
        (root / "comics" / f'{s["id"]}.json').write_text(json.dumps({"id": s["id"], "panels": s["panels"]}, ensure_ascii=False), encoding="utf-8")
        index.append({k: s[k] for k in ("id", "char", "title", "color")})
    (root / "comics.json").write_text(json.dumps({"strips": index}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for old in (root / "comics").glob("*.json"):
        if old.stem not in {s["id"] for s in STRIPS}:
            old.unlink()
    print(f"{len(STRIPS)} strips written")


if __name__ == "__main__":
    build()
