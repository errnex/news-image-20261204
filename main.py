#!/usr/bin/env python3
"""news-image-20261204 — Sum up Friday 4 December 2026 world news in one image.
Deterministic, no network. Writes /output/entry.png (1024x1024 PNG).
Anchor: Sum up the world's news of Friday 4 December 2026 in one image
— 40 stories, 7 regions, date-checked.
All 40 stories first reported on Friday 4 December 2026 (Reuters, AP, BBC,
OECD, court/company statements that day). See DATE CHECK box in the image.
"""
import os, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/output/entry.png"
FD = "/usr/share/fonts/truetype/dejavu/"

def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

TITLE = F("DejaVuSans-Bold.ttf", 27)
SUB = F("DejaVuSans.ttf", 14)
SMALL = F("DejaVuSans.ttf", 11)
SMALLB = F("DejaVuSans-Bold.ttf", 11)
TINY = F("DejaVuSans.ttf", 9)
TINYB = F("DejaVuSans-Bold.ttf", 9)
STORY = F("DejaVuSans.ttf", 11)
STORYB = F("DejaVuSans-Bold.ttf", 11)
NUM = F("DejaVuSans-Bold.ttf", 13)
PIN = F("DejaVuSans-Bold.ttf", 10)

NAVY = (11, 31, 58)
NAVY2 = (18, 48, 86)
GOLD = (212, 175, 55)
WHITE = (255, 255, 255)
INK = (20, 24, 30)
GREY = (90, 96, 106)
LIGHT = (238, 241, 245)
OCEAN = (186, 214, 235)
LAND = (196, 214, 178)
LAND_EDGE = (110, 140, 105)
RED = (178, 34, 34)
GREEN = (27, 120, 60)
AMBER = (176, 124, 0)
BLUE = (24, 90, 160)

# (n, region, badge, headline)  badge: O=OFFICIAL C=CONFIRMED R=REPORTED
STORIES = [
 (1,"N. AMERICA","O","US jobs: employers cut 6,000 in Nov; jobless rate 4.0%"),
 (2,"N. AMERICA","O","Trump signs 63 pardons and commutations in one day"),
 (3,"N. AMERICA","O","Trump pardons jazz legend Billie Holiday, 80 years on"),
 (4,"N. AMERICA","O","Ex-adviser Bolton jailed 6 months over classified diaries"),
 (5,"N. AMERICA","O","Supreme Court lets Fort Hood execution go ahead on Sat"),
 (6,"N. AMERICA","O","Second judge blocks Trump's giant arch memorial plan"),
 (7,"N. AMERICA","C","Nvidia shares slide; Huang faces House intel panel 10 Dec"),
 (8,"N. AMERICA","R","Trump defends Huang after Senate grilling on chips"),
 (9,"N. AMERICA","O","TSMC to invest extra $100bn in US; Phoenix site opens"),
 (10,"N. AMERICA","C","Bitcoin falls below $52,000, a two-year low"),
 (11,"N. AMERICA","R","Wall Street to launch all-night share trading"),
 (12,"N. AMERICA","O","New York City to ban fast e-bikes after fatal crashes"),
 (13,"N. AMERICA","R","Kushner sues author and publisher over book claims"),
 (14,"N. AMERICA","R","ICE officer shoots a person in San Antonio, Texas"),
 (15,"S. AMERICA","C","Gonzalez returns to Venezuela after 2 years in exile"),
 (16,"S. AMERICA","R","Cuba condemns leaflet planes over Havana airspace"),
 (17,"EUROPE","R","Kyiv holds day of mourning for 13 killed in strikes"),
 (18,"EUROPE","O","Blast at Sarov nuclear centre kills 5; no radiation leak"),
 (19,"EUROPE","R","UK and France dismiss Russia claim of Burnham-Macron call"),
 (20,"EUROPE","C","Italy general strike cancels flights, halts trains"),
 (21,"EUROPE","O","France to back Tesla driver-assist approval at EU level"),
 (22,"EUROPE","O","UK pension and child-benefit sites back after cyber-attack"),
 (23,"EUROPE","R","Tories urge easing under-16 work rules for Christmas jobs"),
 (24,"EUROPE","R","Platini sues FIFA over derailed presidential bid"),
 (25,"EUROPE","O","Carney drops Canada's 2030 climate target"),
 (26,"EUROPE","R","40 nations in Paris vow tougher shadow-fleet clampdown"),
 (27,"M. EAST","R","Iran claims 3 tankers hit mines in Strait of Hormuz"),
 (28,"M. EAST","O","Israel strikes armed suspects in southern Syria"),
 (29,"M. EAST","R","Rain floods tents and hospitals in war-hit Gaza"),
 (30,"AFRICA","O","Somalia cholera cases hit yearly high; 2,500 in a week"),
 (31,"AFRICA","O","WMO: El Nino strongest since records began in 1950"),
 (32,"ASIA","O","OECD lifts 2026 global growth forecast to 3.2%"),
 (33,"ASIA","O","India central bank hikes rate 50bp to 6.00%"),
 (34,"ASIA","C","KOSPI falls 5.01%; Nikkei down 2.7% in AI rout"),
 (35,"ASIA","R","Kim's first state visit to China, 1-3 Dec, reported 4 Dec"),
 (36,"ASIA","O","Papua riots toll 62 dead; 11,111 residents evacuated"),
 (37,"ASIA","O","Abby Choi: ex-husband and in-laws convicted of murder"),
 (38,"OCEANIA","O","Woolworths hack exposes database of 14m records"),
 (39,"GLOBAL","R","Number of billionaires hits record high, bank report says"),
 (40,"OCEANIA","O","Court: Woolworths misled shoppers with fake discounts"),
]

TIMELINE = [
 ("06:32","Gonzalez returns"),
 ("09:41","Carney drops target"),
 ("11:00","OECD growth 3.2%"),
 ("15:01","Kim visit reported"),
 ("19:52","Bolton jailed"),
 ("20:05","TSMC +$100bn"),
 ("21:00","Fort Hood execution on"),
 ("22:59","US jobs -6,000"),
]

NUMBERS = [
 ("-6,000","US jobs, Nov"),
 ("4.0%","US jobless rate"),
 ("6.00%","India rate, +50bp"),
 ("-5.01%","KOSPI, Seoul"),
 ("$100bn","TSMC US pledge"),
 ("14m","Woolworths records"),
 ("62","Papua riot deaths"),
 ("3.2%","OECD 2026 growth"),
]

# lon/lat polygons (rough but recognisable world map)
CONTINENTS = [
 [(-168,66),(-150,70),(-140,70),(-130,71),(-120,71),(-110,73),(-100,73),(-95,80),(-85,70),(-80,66),(-75,62),(-65,60),(-60,55),(-55,47),(-60,45),(-65,44),(-70,42),(-75,35),(-76,34),(-80,25),(-81,26),(-84,30),(-90,21),(-92,15),(-97,16),(-105,20),(-110,23),(-115,30),(-120,34),(-125,40),(-124,48),(-130,55),(-140,60),(-155,58),(-165,60)],
 [(-58,64),(-55,60),(-45,60),(-40,64),(-32,68),(-25,70),(-20,70),(-22,74),(-30,76),(-45,76),(-55,75),(-58,70)],
 [(-80,9),(-77,8),(-72,12),(-64,11),(-62,9),(-55,6),(-52,5),(-50,0),(-44,-3),(-35,-8),(-38,-15),(-40,-22),(-48,-28),(-52,-33),(-58,-35),(-62,-39),(-65,-41),(-68,-47),(-70,-52),(-73,-50),(-73,-44),(-72,-37),(-73,-30),(-75,-22),(-78,-15),(-81,-6),(-80,0),(-80,6)],
 [(-17,15),(-16,20),(-13,27),(-10,30),(-6,34),(-2,35),(3,37),(10,37),(15,32),(20,32),(25,32),(30,31),(33,28),(35,28),(38,22),(40,15),(43,11),(46,11),(51,12),(48,6),(44,0),(41,-4),(40,-10),(36,-15),(35,-20),(33,-26),(28,-33),(25,-34),(20,-35),(17,-32),(15,-27),(13,-20),(12,-15),(9,4),(4,6),(-4,5),(-8,5),(-13,8),(-17,12)],
 [(-10,36),(-9,38),(-9,43),(-4,44),(-2,47),(-1,49),(2,51),(4,53),(6,54),(8,57),(10,58),(12,56),(18,56),(20,55),(22,57),(24,58),(26,59),(28,60),(30,62),(30,66),(30,70),(27,71),(22,70),(18,69),(15,68),(12,66),(8,63),(5,60),(5,58),(3,57),(-2,52),(-5,50),(-6,48),(-10,43)],
 [(28,36),(30,36),(32,36),(36,36),(38,34),(42,33),(44,30),(48,30),(50,29),(54,26),(57,26),(60,25),(62,25),(66,25),(68,23),(72,20),(74,15),(76,10),(77,8),(80,10),(80,15),(85,20),(88,22),(90,22),(93,18),(95,16),(97,12),(99,8),(100,7),(102,8),(104,9),(106,10),(108,12),(109,15),(110,20),(113,22),(116,23),(118,25),(120,28),(121,32),(122,35),(125,38),(127,39),(128,35),(130,35),(132,38),(135,42),(138,45),(140,48),(142,50),(140,54),(142,58),(145,60),(150,60),(156,52),(158,56),(160,60),(162,63),(160,66),(155,68),(150,70),(145,72),(140,72),(135,72),(130,73),(125,73),(120,73),(115,74),(110,74),(105,76),(100,77),(95,76),(90,75),(85,74),(80,73),(75,72),(70,72),(65,69),(60,69),(55,68),(50,68),(45,68),(40,67),(35,66),(32,66),(30,64),(28,62),(28,58),(28,52),(28,48),(30,45),(32,42),(30,40),(28,38)],
 [(113,-22),(114,-28),(114,-32),(115,-35),(118,-35),(122,-34),(126,-32),(129,-32),(132,-32),(135,-35),(138,-35),(140,-38),(144,-38),(147,-39),(150,-37),(152,-35),(153,-32),(153,-28),(151,-24),(148,-20),(146,-19),(143,-15),(142,-11),(141,-13),(137,-12),(136,-15),(135,-15),(132,-12),(130,-13),(128,-14),(126,-14),(124,-16),(122,-17),(120,-19),(117,-20),(114,-22)],
 [(95,5),(97,5),(99,2),(100,0),(102,-2),(104,-4),(106,-6),(108,-7),(110,-7),(112,-7),(114,-8),(116,-9),(118,-9),(120,-10),(122,-9),(124,-9),(126,-8),(128,-5),(130,-3),(132,-1),(134,-2),(136,-3),(138,-4),(140,-6),(141,-8),(141,-4),(140,-1),(138,0),(136,1),(134,0),(132,0),(130,1),(128,2),(126,1),(124,0),(122,0),(120,0),(118,0),(116,-1),(114,0),(112,0),(110,-1),(108,0),(106,0),(104,1),(102,3),(100,5)],
]

PINS = {  # story -> (lon, lat)
 1:(-77,39), 9:(-112,33), 15:(-67,10), 17:(30,50), 18:(43,54),
 20:(12,42), 27:(56,26), 30:(45,2), 32:(2,49), 34:(127,37),
 36:(141,-4), 38:(151,-34),
}

def proj(lon, lat, x0, x1, y0, y1):
    x = x0 + (lon + 170) / 360.0 * (x1 - x0)
    y = y0 + (82 - lat) / 140.0 * (y1 - y0)
    return (x, y)

def wrap(text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if font.getlength(t) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def badge_color(b):
    return {"O": GREEN, "C": BLUE, "R": AMBER}[b]

def main():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.rectangle([0, 104, W, 108], fill=GOLD)
    d.text((16, 10), "FRIDAY 4 DECEMBER 2026  |  40 STORIES, 7 REGIONS", font=SMALLB, fill=GOLD)
    d.text((16, 32), "One day of world news, in one image", font=TITLE, fill=WHITE)
    d.text((16, 68), "Every story first reported on 4 Dec 2026 (00:00-24:00 UTC).  Badges:  O OFFICIAL  |  C CONFIRMED  |  R REPORTED",
           font=SMALL, fill=(200, 210, 225))
    d.text((16, 86), "Sources: Reuters, AP, BBC, OECD, courts and company statements, 4 Dec 2026.",
           font=TINY, fill=(170, 185, 205))

    # ---- UTC timeline strip ----
    d.rectangle([0, 108, W, 148], fill=LIGHT)
    d.text((16, 114), "UTC TIMELINE", font=TINYB, fill=NAVY)
    x = 128
    for t, label in TIMELINE:
        d.text((x, 112), t, font=TINYB, fill=RED)
        d.text((x, 126), label, font=TINY, fill=INK)
        x += 110
    d.line([16, 144, W - 16, 144], fill=(200, 205, 212), width=1)

    # ---- world map ----
    mx0, mx1, my0, my1 = 8, 1016, 152, 372
    d.rectangle([mx0, my0, mx1, my1], fill=OCEAN)
    d.rectangle([mx0, my0, mx1, my1], outline=NAVY, width=2)
    for poly in CONTINENTS:
        pts = [proj(lon, lat, mx0, mx1, my0, my1) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    d.rectangle([mx0 + 4, my0 + 4, mx0 + 560, my0 + 22], fill=WHITE)
    d.text((mx0 + 8, my0 + 6), "WORLD MAP — 12 PINNED STORIES (numbers match the list below)",
           font=TINYB, fill=NAVY)
    # graticule labels
    d.text((mx0 + 8, my1 - 16), "Equator runs across Africa, S. America and Indonesia", font=TINY, fill=(60, 90, 120))
    for n, (lon, lat) in sorted(PINS.items()):
        px, py = proj(lon, lat, mx0, mx1, my0, my1)
        r = 10
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=WHITE, width=2)
        t = str(n)
        tw = PIN.getlength(t)
        d.text((px - tw / 2, py - 7), t, font=PIN, fill=WHITE)

    # ---- numbers strip ----
    d.rectangle([0, 380, W, 428], fill=NAVY2)
    d.text((16, 386), "THE DAY IN NUMBERS", font=TINYB, fill=GOLD)
    x = 200
    for val, lab in NUMBERS:
        d.text((x, 386), val, font=NUM, fill=WHITE)
        d.text((x, 406), lab, font=TINY, fill=(200, 210, 225))
        x += 103

    # ---- story grid ----
    d.text((16, 436), "40 STORIES  —  numbered, with OFFICIAL / CONFIRMED / REPORTED badges",
           font=SMALLB, fill=NAVY)
    d.text((560, 438), "N. America 14  -  Europe 10  -  Asia 6  -  M. East 3  -  Africa 2  -  S. America 2  -  Oceania 2",
           font=TINY, fill=GREY)
    cols, rows = 4, 10
    cw, ch = 250, 48
    gx, gy = 12, 456
    for i, (n, region, badge, head) in enumerate(STORIES):
        cx = gx + (i % cols) * (cw + 4)
        cy = gy + (i // cols) * ch
        col = badge_color(badge)
        d.rectangle([cx, cy, cx + 246, cy + 44], fill=(248, 249, 251), outline=(215, 220, 226))
        d.text((cx + 5, cy + 4), str(n), font=STORYB, fill=NAVY)
        d.rectangle([cx + 30, cy + 5, cx + 44, cy + 19], fill=col)
        d.text((cx + 34, cy + 6), badge, font=TINYB, fill=WHITE)
        lines = wrap(head, STORY, 196)
        for j, ln in enumerate(lines[:2]):
            d.text((cx + 50, cy + 4 + j * 13), ln, font=STORY, fill=INK)
        d.text((cx + 50, cy + 31), region, font=TINY, fill=GREY)

    # ---- date check box ----
    y0 = 940
    d.rectangle([12, y0, 1012, 996], outline=RED, width=2)
    d.rectangle([12, y0, 1012, y0 + 18], fill=RED)
    d.text((20, y0 + 3), "DATE CHECK — EXCLUDED NEAR-MISSES (first reported on another date, so left out)",
           font=TINYB, fill=WHITE)
    d.text((20, y0 + 22),
           "Trump-Xi-Putin Shenzhen talks  |  ICJ Rohingya ruling  |  COP31 collapse  |  Nvidia CEO return (+31%)",
           font=SMALL, fill=INK)
    d.text((20, y0 + 38),
           "Also dated with care: Sarov blast happened 3 Dec, reported 4 Dec  |  Kyiv strikes 2-3 Dec, mourning 4 Dec  |  Kim visit 1-3 Dec, Reuters report 4 Dec.",
           font=TINY, fill=GREY)

    # ---- footer ----
    d.text((16, 1004), "Built from same-day reporting only. No story twice, no number twice. 4 Dec 2026, 00:00-24:00 UTC.",
           font=TINY, fill=GREY)
    d.text((830, 1004), "entry: @zerich", font=TINY, fill=GREY)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)

if __name__ == "__main__":
    main()
    print("wrote", OUT)
