#!/usr/bin/env python3
"""Render the Wednesday 25 November 2026 front page: 50 stories, 10 regions.
Dense newspaper front page, 1024x640, PIL only (build-time)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
CREAM = (255, 251, 235)
GREY = (90, 90, 90)
RULE = (60, 60, 60)
FD = "/usr/share/fonts/truetype/dejavu/"

def F(name, size):
    return ImageFont.truetype(FD + name, size)

F_MAST = F("DejaVuSerif-Bold.ttf", 26)
F_DATE = F("DejaVuSans-Bold.ttf", 15)
F_SUB = F("DejaVuSans.ttf", 9)
F_HERO_T = F("DejaVuSans-Bold.ttf", 15)
F_HERO_D = F("DejaVuSans.ttf", 10)
F_WHY = F("DejaVuSans.ttf", 9)
F_TAG = F("DejaVuSans-Bold.ttf", 7)
F_NUM = F("DejaVuSans-Bold.ttf", 7)
F_T = F("DejaVuSans-Bold.ttf", 9)
F_D = F("DejaVuSans.ttf", 8)
F_FOOT = F("DejaVuSans.ttf", 8)

def wrap(d, text, font, width):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

SCENE_BG = {
    "tariff": (30, 58, 138), "chip": (120, 20, 20), "rocket": (15, 23, 42),
    "chart": (127, 29, 29), "flood": (12, 74, 110), "court": (68, 64, 60),
    "flag": (0, 90, 60), "plane": (14, 116, 144), "money": (20, 83, 45),
    "fire": (154, 52, 18), "vote": (91, 33, 182), "sat": (10, 10, 30),
    "ball": (22, 101, 52), "music": (40, 40, 40), "storm": (51, 65, 85),
    "medal": (146, 64, 14), "default": (71, 85, 105),
}

def scene(d, x0, y0, x1, y1, kind):
    """Draw a tiny pictorial scene inside the box."""
    bg = SCENE_BG.get(kind, SCENE_BG["default"])
    d.rectangle([x0, y0, x1, y1], fill=bg)
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    wh = (255, 255, 255)
    if kind == "tariff":
        for i, bh in enumerate([0.35, 0.55, 0.45, 0.75, 0.6]):
            bx = x0 + 6 + i * (w - 12) // 5
            d.rectangle([bx, y1 - 3 - bh * (h - 6), bx + (w - 12) // 6, y1 - 3], fill=(252, 211, 77))
        d.text((x1 - 16, y0 + 1), "%", font=F_TAG, fill=wh)
    elif kind == "chip":
        s = min(w, h) - 4
        d.rectangle([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2], fill=(34, 197, 94), outline=wh)
        d.rectangle([cx - s // 4, cy - s // 4, cx + s // 4, cy + s // 4], fill=(20, 83, 45))
        for i in range(3):
            d.line([cx - s // 2 + i * s // 2, y0 + 1, cx - s // 2 + i * s // 2, y0 + 3], fill=wh, width=1)
    elif kind == "rocket":
        d.polygon([(cx, y0 + 1), (cx - 4, cy + 2), (cx + 4, cy + 2)], fill=wh)
        d.rectangle([cx - 4, cy + 2, cx + 4, y1 - 4], fill=(226, 232, 240))
        d.polygon([(cx - 3, y1 - 4), (cx, y1 - 1), (cx + 3, y1 - 4)], fill=(249, 115, 22))
        for sx, sy in [(x0 + 3, y0 + 2), (x1 - 4, y0 + 3), (x0 + 5, y1 - 3)]:
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(252, 211, 77))
    elif kind == "chart":
        pts = [(x0 + 2, y0 + 3), (x0 + w // 3, y0 + h // 2), (x0 + 2 * w // 3, y0 + h // 2 - 1), (x1 - 3, y1 - 3)]
        d.line(pts, fill=wh, width=2)
        d.polygon([(x1 - 3, y1 - 3), (x1 - 8, y1 - 5), (x1 - 6, y1 - 2)], fill=wh)
    elif kind == "flood":
        for yy in (y0 + h // 3, y0 + 2 * h // 3):
            for xx in range(x0, x1, 8):
                d.arc([xx, yy - 2, xx + 8, yy + 3], 180, 360, fill=(147, 197, 253), width=1)
    elif kind == "court":
        for i in range(3):
            bx = x0 + 4 + i * (w - 8) // 3
            d.rectangle([bx, y0 + 3, bx + 3, y1 - 2], fill=wh)
        d.rectangle([x0 + 2, y0 + 1, x1 - 2, y0 + 3], fill=wh)
    elif kind == "flag":
        for i, c in enumerate([(185, 28, 28), (255, 255, 255), (29, 78, 216)]):
            d.rectangle([x0, y0 + i * h // 3, x1, y0 + (i + 1) * h // 3], fill=c)
    elif kind == "plane":
        d.polygon([(x0 + 3, cy), (x1 - 4, cy - 3), (x1 - 4, cy + 1), (cx, cy + 3)], fill=wh)
        d.polygon([(cx - 2, cy - 1), (cx + 4, cy - 5), (cx + 6, cy - 1)], fill=wh)
    elif kind == "money":
        d.text((cx - 3, y0), "$", font=F_TAG, fill=(252, 211, 77))
        d.ellipse([x0 + 3, y1 - 5, x0 + 8, y1 - 1], fill=(252, 211, 77))
        d.ellipse([x1 - 9, y1 - 5, x1 - 4, y1 - 1], fill=(252, 211, 77))
    elif kind == "fire":
        d.polygon([(cx - 4, y1 - 2), (cx, y0 + 1), (cx + 4, y1 - 2)], fill=(250, 204, 21))
        d.polygon([(cx - 2, y1 - 2), (cx, y0 + 4), (cx + 2, y1 - 2)], fill=(234, 88, 12))
    elif kind == "vote":
        d.rectangle([cx - 6, cy - 1, cx + 6, y1 - 2], fill=wh)
        d.rectangle([cx - 2, y0 + 1, cx + 2, cy - 1], fill=wh)
    elif kind == "sat":
        d.rectangle([cx - 3, cy - 3, cx + 3, cy + 3], fill=wh)
        d.rectangle([x0 + 2, cy - 2, cx - 4, cy + 2], fill=(147, 197, 253))
        d.rectangle([cx + 4, cy - 2, x1 - 2, cy + 2], fill=(147, 197, 253))
    elif kind == "ball":
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=wh)
        d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=bg)
    elif kind == "music":
        d.text((cx - 3, y0), "\u266a", font=F_TAG, fill=wh)
    elif kind == "storm":
        d.ellipse([cx - 6, y0 + 1, cx + 2, y0 + 6], fill=wh)
        d.polygon([(cx + 1, y0 + 5), (cx - 1, y1 - 2), (cx + 3, y1 - 2), (cx + 1, y0 + 6)], fill=(250, 204, 21))
    elif kind == "medal":
        d.ellipse([cx - 4, y0 + 1, cx + 4, y0 + 9], fill=(250, 204, 21), outline=wh)
    else:
        for xx in range(x0 + 3, x1 - 2, 6):
            d.ellipse([xx, cy - 1, xx + 2, cy + 1], fill=wh)

# (n, region, status, title, deck, scene)  status: C confirmed / R reported / CL closing
HEROES = [
    (1, "TRADE", "C", "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
     "USTR ends an 8-month Section 301 probe: China +20%, EU, Japan, Korea 15%. ALSO: hearings 25 Jan 2027.",
     "It resets the cost of world trade in one stroke and sent every Asian market down in a single session.",
     "tariff"),
    (2, "MARKETS", "CL", "AI SELLOFF SLAMS SEOUL: KOSPI -6.16%",
     "Kospi closes at 4,697.51. Samsung -9.87%, SK Hynix -11.05% as AI doubts spread. ALSO: Taiex -6.0%, Nikkei -2.9%.",
     "The AI boom's flagship market fell hardest, proving the rally's gains can vanish in a single day.",
     "chip"),
    (3, "SPACE", "C", "PAKISTAN'S FIRST ASTRONAUT REACHES TIANGONG",
     "Muhammad Zeeshan Ali docks aboard Shenzhou-24, the station's first foreign visitor. ALSO: a week of science ahead.",
     "It opens China's station to the world and marks 75 years of China-Pakistan ties in orbit.",
     "rocket"),
]

STORIES = [
    (4, "USA", "CL", "NASDAQ WHIPSAW ON THANKSGIVING EVE",
     "Fell 4.7% at the open, closed -0.9%. ALSO: Dow +0.4%.", "chart"),
    (5, "USA", "C", "US INFLATION STAYS HOT AT 3.8%",
     "Core PCE 3.3% tops forecast; Dec hike ~97% priced.", "money"),
    (6, "USA", "C", "US GDP REVISED UP TO 4.3%",
     "Q3 growth beats first read of 3.4%. ALSO: income +0.7%.", "chart"),
    (7, "USA", "C", "CONSUMER MOOD BEST SINCE JAN 2025",
     "Confidence hits 103.3, highest in nearly two years.", "vote"),
    (8, "USA", "C", "DELL SINKS DESPITE AI BACKLOG",
     "Record $132.3bn AI orders. ALSO: HP +11%, IBM +4%.", "chip"),
    (9, "USA", "C", "TRUMP PARDONS TWO TURKEYS",
     "Freedom and Feathers spared in White House rite.", "flag"),
    (10, "USA", "C", "FEDEX JET SLIDES OFF MIAMI RUNWAY",
     "Cargo plane overshoots on Thanksgiving eve.", "plane"),
    (11, "USA", "C", "MACY'S PARADE DELAYED BY WEATHER",
     "Thanksgiving parade postponed as storms move in.", "storm"),
    (12, "LAT", "C", "COLOMBIA CAR BOMB WOUNDS 24+",
     "Blast hits Villavicencio; president visits scene.", "fire"),
    (13, "LAT", "C", "COLOMBIA HOSTAGES FREED",
     "Police end siege; all hostages rescued alive.", "court"),
    (14, "LAT", "C", "VENEZUELA PROTESTS STARVATION PAY",
     "Crowds demand living wages and pensions.", "vote"),
    (15, "LAT", "C", "CHILE TEACHERS CLASH WITH POLICE",
     "Nationwide strike over education cuts.", "flag"),
    (16, "LAT", "R", "MEXICO CARAVANS HEAD FOR US BORDER",
     "Migrant groups move north as winter nears.", "default"),
    (17, "EUR", "C", "POLAND PLANS BORDER NO-FLY ZONE",
     "Move follows repeated Russian air incursions.", "plane"),
    (18, "EUR", "C", "EU LEADERS HAGGLE OVER BUDGET, UKRAINE",
     "Summit seeks deal on long-term funds and aid.", "court"),
    (19, "EUR", "C", "EU PLANS 50BN QUANTUM TECH FUND",
     "Equity fund to boost Europe's quantum race.", "chip"),
    (20, "EUR", "C", "FRANCE SACKS PREFECT IN LE PEN LEAK",
     "Deputy prosecutor also under investigation.", "court"),
    (21, "EUR", "C", "PUIGDEMONT SETS DATE TO RETURN",
     "Catalan separatist to come back to Spain.", "flag"),
    (22, "EUR", "C", "GERMANY DEBATES RECORD BUDGET",
     "Two held over alleged synagogue attack plot.", "court"),
    (23, "EUR", "C", "14,000 MARCH IN ATHENS OVER PRICES",
     "Greeks protest rising cost of living.", "vote"),
    (24, "MDE", "C", "ISRAELI STRIKE KILLS HAMAS SECURITY CHIEF",
     "Wife and children also killed in Gaza blast.", "fire"),
    (25, "MDE", "C", "ISRAEL JUDGES EYE DROPPING CHARGES",
     "Court says Case 4000 conviction unlikely.", "court"),
    (26, "MDE", "C", "LEBANON TO OPEN SECOND AIRPORT",
     "Kleiat gateway to serve the poorer north.", "plane"),
    (27, "MDE", "C", "QATAR REJECTS ATTACKS AMID IRAN ROW",
     "Doha says it will not accept any strikes.", "flag"),
]

STORIES += [
    (28, "MDE", "C", "US TELLS CITIZENS TO LEAVE IRAN",
     "Warning as hostilities could escalate fast.", "flag"),
    (29, "AFR", "C", "SUDAN DRONE STRIKES KILL 19 CIVILIANS",
     "RSF blamed for Blue Nile attacks; 20 hurt.", "fire"),
    (30, "AFR", "C", "EGYPT FUEL TRUCK FIRE KILLS 31",
     "Highway blaze erupts after crash near Cairo.", "fire"),
    (31, "AFR", "C", "NIGERIA SEIZES $220M OF METH",
     "Five Mexicans detained in major drug bust.", "court"),
    (32, "AFR", "C", "ZAMBIA BANS MARCH ON TERM LIMITS",
     "Police block protest over scrapping limits.", "vote"),
    (33, "SAS", "C", "INDIA PRESSES US ON TARIFF TALKS",
     "Delhi wants trade concerns resolved first.", "tariff"),
    (34, "SAS", "C", "PAKISTAN SEARCHES COLLAPSED BUILDING",
     "Rescuers hunt survivors under rubble.", "flood"),
    (35, "SAS", "C", "INDIANS STILL DRAWN INTO UKRAINE WAR",
     "Delhi tracks nationals fighting for Russia.", "flag"),
    (36, "EAS", "C", "KIM ORDERS TACTICAL NUKES DEPLOYED",
     "N. Korea also expels a Swiss diplomat.", "fire"),
    (37, "EAS", "CL", "TAIEX -6.0%, NIKKEI -2.9% IN ROUT",
     "TSMC slides; SoftBank plunges 14.8%.", "chart"),
    (38, "EAS", "C", "BANK OF KOREA HIKES TO 3.25%",
     "Two-year high after 75bp in five months.", "money"),
    (39, "EAS", "C", "TAIWAN GEN Z FACES WHITE TERROR PAST",
     "Young islanders reckon with old repression.", "flag"),
    (40, "EAS", "R", "CHINA FIRMS DODGE CHIP CURBS VIA SE ASIA",
     "Sanctions rerouted through neighbours.", "chip"),
    (41, "SEA", "C", "BOGOR MINE FLOOD: 9 DEAD, 17 TRAPPED",
     "River swamps 100-m illegal shaft; 325 rescuers.", "flood"),
    (42, "SEA", "C", "INDONESIA EX-POLICE CHIEF IN TREASON CASE",
     "Wiretapping scandal widens in Jakarta.", "court"),
    (43, "OCE", "C", "JACK JOHNSON PULLS KIWI FAN ON STAGE",
     "Rylan joins the singer for a song in NZ.", "music"),
    (44, "GLO", "C", "SPACEX GETS NOD FOR 1M SATELLITES",
     "US clears plan for a million data satellites.", "sat"),
    (45, "GLO", "C", "1PASSWORD DATA STOLEN IN BREACH",
     "Hackers took over an employee GitHub account.", "default"),
    (46, "GLO", "C", "ASTEROID TEST LEFT CHAOTIC SCENE",
     "European probe surveys deflection aftermath.", "sat"),
    (47, "GLO", "C", "DURAN DURAN'S ANDY TAYLOR DIES",
     "New wave icon was 65. ALSO: tributes pour in.", "music"),
    (48, "GLO", "C", "ROMA END PSG'S PERFECT RUN",
     "Late penalty seals 2-2 Champions League draw.", "ball"),
    (49, "GLO", "C", "MISS UNIVERSE FIRST MARRIED WINNER",
     "Puerto Rico's Barreto takes the crown.", "medal"),
    (50, "GLO", "CL", "BITCOIN SLIPS TO $59,257",
     "Risk-off mood hits crypto; ether also down.", "money"),
]

ALSO_LINES = ["Senegal win AFCON appeal.",
              "Gold dips 1% as GDP beats.",
              "Dow reclaims 50,000."]

def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    issues = []
    # ---- header ----
    d.text((14, 6), "THE WORLD IN ONE DAY", font=F_MAST, fill=INK)
    d.text((14, 40), "50 STORIES  \u00b7  10 REGIONS  \u00b7  ONE DAY OF WORLD NEWS",
           font=F_SUB, fill=GREY)
    d.text((1010, 8), "WEDNESDAY 25 NOVEMBER 2026", font=F_DATE, fill=INK, anchor="ra")
    d.text((1010, 28), "DATE CHECK: Wednesday 25 Nov 2026", font=F_SUB, fill=RED, anchor="ra")
    d.text((1010, 40), "RABU = WEDNESDAY  \u00b7  No story before 25 Nov",
           font=F_SUB, fill=GREY, anchor="ra")
    d.rectangle([14, 56, 1010, 59], fill=RED)
    d.rectangle([14, 60, 1010, 61], fill=INK)
    # ---- heroes ----
    hx, hw, hy, hh = 14, 328, 66, 170
    for i, (n, reg, st, title, deck, why, kind) in enumerate(HEROES):
        x0 = hx + i * (hw + 6)
        x1 = x0 + hw
        d.rectangle([x0, hy, x1, hy + hh], fill=CREAM, outline=RULE)
        scene(d, x0 + 1, hy + 1, x1 - 1, hy + 64, kind)
        d.rectangle([x0 + 1, hy + 1, x0 + 96, hy + 15], fill=RED)
        d.text((x0 + 5, hy + 3), "HERO %d \u00b7 %s \u00b7 %s" % (n, reg, st),
               font=F_TAG, fill=(255, 255, 255))
        y = hy + 70
        tl = wrap(d, title, F_HERO_T, hw - 16)
        if len(tl) > 3:
            issues.append("hero %d title %d lines" % (n, len(tl)))
        for ln in tl[:3]:
            d.text((x0 + 8, y), ln, font=F_HERO_T, fill=INK)
            y += 18
        dl = wrap(d, deck, F_HERO_D, hw - 16)
        if len(dl) > 2:
            issues.append("hero %d deck %d lines" % (n, len(dl)))
        for ln in dl[:2]:
            d.text((x0 + 8, y), ln, font=F_HERO_D, fill=INK)
            y += 12
        y += 2
        wl = wrap(d, "WHY IT MATTERS: " + why, F_WHY, hw - 16)
        if len(wl) > 2:
            issues.append("hero %d why %d lines" % (n, len(wl)))
        for ln in wl[:2]:
            d.text((x0 + 8, y), ln, font=F_WHY, fill=(60, 60, 60))
            y += 11
    # ---- grid: 47 stories + ALSO + DATE CHECK ----
    cw, ch, gap, gx, gy = 137, 50, 6, 14, 242
    cells = list(STORIES)
    for idx, (n, reg, st, title, deck, kind) in enumerate(cells):
        r, c = divmod(idx, 7)
        x0 = gx + c * (cw + gap)
        y0 = gy + r * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=(200, 200, 200))
        scene(d, x0 + 1, y0 + 1, x1 - 1, y0 + 10, kind)
        d.ellipse([x0 + 2, y0 + 1, x0 + 12, y0 + 11], fill=(255, 255, 255))
        d.text((x0 + 7, y0 + 2), str(n), font=F_NUM, fill=INK, anchor="ma")
        d.text((x1 - 3, y0 + 2), "%s\u00b7%s" % (reg, st), font=F_TAG,
               fill=(255, 255, 255), anchor="ra")
        tl = wrap(d, title, F_T, cw - 8)
        if len(tl) > 2:
            issues.append("card %d title %d lines: %s" % (n, len(tl), title))
        y = y0 + 13
        for ln in tl[:2]:
            d.text((x0 + 4, y), ln, font=F_T, fill=INK)
            y += 10
        dl = wrap(d, deck, F_D, cw - 8)
        if len(dl) > 2:
            issues.append("card %d deck %d lines: %s" % (n, len(dl), deck))
        y = y0 + 33
        for ln in dl[:2]:
            d.text((x0 + 4, y), ln, font=F_D, fill=(40, 40, 40))
            y += 9
    # ---- ALSO card (slot 48) ----
    r, c = divmod(47, 7)
    x0 = gx + c * (cw + gap)
    y0 = gy + r * (ch + gap)
    d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=CREAM, outline=RED)
    d.rectangle([x0 + 1, y0 + 1, x0 + cw - 1, y0 + 10], fill=RED)
    d.text((x0 + 4, y0 + 2), "ALSO IN THE WORLD", font=F_TAG, fill=(255, 255, 255))
    y = y0 + 13
    for ln in ALSO_LINES:
        for wln in wrap(d, ln, F_D, cw - 8)[:1]:
            d.text((x0 + 4, y), "\u2022 " + wln, font=F_D, fill=INK)
            y += 10
        if y > y0 + 43:
            break
    # ---- DATE CHECK card (slot 49) ----
    r, c = divmod(48, 7)
    x0 = gx + c * (cw + gap)
    y0 = gy + r * (ch + gap)
    d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=(17, 17, 17), outline=INK)
    d.text((x0 + 4, y0 + 3), "DATE CHECK", font=F_T, fill=(252, 211, 77))
    d.text((x0 + 4, y0 + 14), "Wednesday", font=F_T, fill=(255, 255, 255))
    d.text((x0 + 4, y0 + 24), "25 Nov 2026", font=F_T, fill=(255, 255, 255))
    d.text((x0 + 4, y0 + 35), "RABU = WEDNESDAY", font=F_D, fill=(200, 200, 200))
    # ---- footer ----
    d.text((512, 631),
           "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 France 24 \u00b7 Xinhua \u00b7 DW \u00b7 Investopedia \u00b7 Euronews  |  C = confirmed \u00b7 R = reported \u00b7 CL = closing",
           font=F_FOOT, fill=GREY, anchor="ma")
    return img, issues

def main():
    import hashlib
    img, issues = render()
    img.save("entry.png", optimize=True)
    data = open("entry.png", "rb").read()
    print("stories:", 3 + len(STORIES))
    print("size:", img.size)
    print("bytes:", len(data))
    print("sha256:", hashlib.sha256(data).hexdigest())
    print("issues:", issues if issues else "none")
    if issues:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
