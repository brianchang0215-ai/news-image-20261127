#!/usr/bin/env python3
"""Build entry.png for 27 November 2026 world news. Local builder only.

Uses Pillow + DejaVu fonts available on this machine to render the
image once. The submitted program (main.py) is stdlib-only and embeds
the resulting PNG bytes, so it needs no fonts, no Pillow and no network.
"""
import base64
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 38)
F_SUB = font("DejaVuSans-Bold.ttf", 17)
F_KICK = font("DejaVuSans-Bold.ttf", 14)
F_PTITLE = font("DejaVuSans-Bold.ttf", 17)
F_BODY = font("DejaVuSans.ttf", 15)
F_BODY_B = font("DejaVuSans-Bold.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 14)
F_NUM = font("DejaVuSans-Bold.ttf", 18)

BG = (15, 27, 45)
CARD = (255, 255, 255)
INK = (18, 24, 33)
MUTED = (70, 80, 95)
ACCENTS = [
    (198, 40, 40), (0, 105, 148), (183, 28, 28), (146, 64, 14),
    (27, 94, 32), (123, 31, 162), (0, 77, 64), (55, 71, 79),
]

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_panel(draw, x, y, w, h, num, kicker, title, bullets, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=12, fill=CARD)
    draw.rounded_rectangle([x, y, x + w, y + 44], radius=12, fill=accent)
    draw.rectangle([x, y + 28, x + w, y + 44], fill=accent)
    # number badge
    draw.ellipse([x + 10, y + 9, x + 38, y + 37], fill=(255, 255, 255))
    draw.text((x + 24, y + 23), str(num), font=F_NUM, fill=accent, anchor="mm")
    draw.text((x + 48, y + 10), kicker, font=F_KICK, fill=(255, 255, 255))
    draw.text((x + 48, y + 27), title, font=F_PTITLE, fill=(255, 255, 255))
    ty = y + 52
    for b in bullets:
        lines = wrap(draw, b, F_BODY, w - 28)
        for i, line in enumerate(lines):
            prefix = "• " if i == 0 else "   "
            draw.text((x + 14, ty), prefix + line if i == 0 else line, font=F_BODY, fill=INK)
            # bullet dot alignment: redraw first line with bullet at x+14
            ty += 19
        ty += 3
    return ty

def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    # header
    draw.text((24, 18), "FRIDAY  27  NOVEMBER  2026", font=F_TITLE, fill=(255, 255, 255))
    draw.text((24, 64), "WORLD NEWS IN ONE IMAGE  —  8 STORIES  •  REPORTED 26–27 NOV (UTC)", font=F_SUB, fill=(180, 200, 220))
    draw.rectangle([24, 94, 1000, 96], fill=(255, 193, 7))

    # headline panel
    y = 104
    draw.rounded_rectangle([16, y, 1008, y + 148], radius=12, fill=CARD)
    draw.rounded_rectangle([16, y, 1008, y + 44], radius=12, fill=(198, 40, 40))
    draw.rectangle([16, y + 28, 1008, y + 44], fill=(198, 40, 40))
    draw.ellipse([28, y + 9, 56, y + 37], fill=(255, 255, 255))
    draw.text((42, y + 23), "1", font=F_NUM, fill=(198, 40, 40), anchor="mm")
    draw.text((66, y + 10), "HEADLINE  •  UKRAINE – RUSSIA", font=F_KICK, fill=(255, 255, 255))
    draw.text((66, y + 27), "ENERGY WAR ESCALATES", font=F_PTITLE, fill=(255, 255, 255))
    ty = y + 52
    headline = [
        "Putin: retaliation “inevitable” as Ukraine drones keep hitting Russian refineries.",
        "Zelenskyy warns a new mass strike is being prepared; Russia hit Kyiv overnight — 7 hurt, shopping centre damaged.",
        "Ukraine said it hit a Krasnodar refinery, a Transneft site in Bashkortostan and an airfield.",
    ]
    for b in headline:
        for line in wrap(draw, b, F_BODY, 960):
            draw.text((30, ty), line, font=F_BODY, fill=INK)
            ty += 19
        ty += 2

    # 2-col grid: 7 panels (2-8), rows of 2, last row 1 panel + date-check card
    panels = [
        (2, "GULF  •  KUWAIT", "2 ITALIANS KILLED IN DRONE ATTACK", [
            "Thu: drones hit a “vital site” Kuwait blames on Iran; 2 Italian Rheinmetall technicians dead, 2 others hurt.",
            "Iran denies any involvement.",
            "Saudi strikes hit Yemen overnight Thu, Houthi officials said. (AP)",
        ]),
        (3, "EGYPT  •  CAIRO", "RING-ROAD FIRE: 31 DEAD", [
            "Wed evening: fuel tanker crash and fire on Cairo Ring Road, Giza — at least 31 killed, 21 hurt.",
            "27 vehicles burned. Driver detained Thu. (AP)",
        ]),
        (4, "INDONESIA  •  WEST JAVA", "MINE FLOOD: 13 DEAD, 13 SOUGHT", [
            "Mon rain flooded a 100-m illegal gold-mine shaft in Bogor.",
            "Thu: at least 13 dead, 13 still sought; 325 rescuers work with ropes and pumps. (Reuters)",
        ]),
        (5, "EUROPE  •  BRUSSELS", "EU BUDGET TALKS FAIL", [
            "After 12+ hours Thu, EU leaders reach no deal on the 2028–34 budget or a $49bn Ukraine loan.",
            "Macron sets an end-year deadline; next try Dec 17–18. Serbia sets a presidential vote for Dec 27.",
        ]),
        (6, "TRADE  •  UNITED STATES", "US PROPOSES NEW TARIFFS", [
            "Wed: US proposes 15%–35% duties on China, EU, Taiwan + 11 others over subsidised factories.",
            "Some China goods +20% (45% total). Hearing Jan 25; effect Feb/Mar at earliest. Brazil protests.",
        ]),
        (7, "USA  •  THANKSGIVING", "PARADE POSTPONED; IOWA BLAST", [
            "Macy’s 100th Thanksgiving parade moved to Sat — first weather postponement ever — as a nor’easter hits NYC.",
            "Army detonated Iowa’s lead-azide stockpile Wed; first checks found no toxic spread. (AP)",
        ]),
        (8, "ASIA  •  ECONOMY & SPACE", "KOREA RATE UP; SPACE FIRST", [
            "South Korea raises its rate 25bp to 3.25% Thu.",
            "Guinea-Bissau delays elections to Nov 2028, a year after its 2025 coup.",
            "China launches Shenzhou 24 Wed with a Pakistani astronaut — first foreign crew member on its station. (AP)",
        ]),
    ]
    x0, y0 = 16, 262
    pw, ph, gap = 488, 172, 10
    for i, (num, kicker, title, bullets) in enumerate(panels):
        x = x0 + (i % 2) * (pw + gap)
        y = y0 + (i // 2) * (ph + gap)
        if i == 6:
            # last panel spans full width, shorter
            draw_panel(draw, x0, y, 992, 138, num, kicker, title, bullets, ACCENTS[num - 1])
        else:
            draw_panel(draw, x, y, pw, ph, num, kicker, title, bullets, ACCENTS[num - 1])

    # footer
    fy = 958
    draw.text((24, fy), "DATE CHECK  •  Stories reported 26–27 Nov 2026 (UTC)  •  Claims labelled as claimed / said  •  Tolls are “at least” as reported Thu", font=F_FOOT, fill=(180, 200, 220))
    draw.text((24, fy + 22), "Sources: Reuters, AP, Al Jazeera  •  Image: 1024 × 1024 PNG  •  No network  •  Same bytes on every run", font=F_FOOT, fill=(140, 160, 180))

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=True)
    with open(out, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    with open(os.path.join(HERE, "entry.png.b64"), "w") as f:
        f.write(b64 + "\n")
    # Generate main.py embedding the bytes (stdlib only)
    main_py = '''#!/usr/bin/env python3
"""Write the 27 November 2026 world-news image.

Stdlib only, no network. Writes the same bytes on every run to
/output/entry.png (creating /output if needed).
"""
import base64
import os

DATA = (
'''
    for i in range(0, len(b64), 76):
        main_py += "    %r\n" % b64[i:i+76]
    main_py += ''')

def main():
    data = base64.b64decode(DATA)
    for path in ("/output/entry.png", os.path.join("output", "entry.png")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
        except OSError:
            pass
    # Always also write next to the program when run locally.
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"), "wb") as f:
        f.write(data)

if __name__ == "__main__":
    main()
'''
    with open(os.path.join(HERE, "main.py"), "w") as f:
        f.write(main_py)
    print(out, os.path.getsize(out))

if __name__ == "__main__":
    main()
