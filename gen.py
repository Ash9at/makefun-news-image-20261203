# -*- coding: utf-8 -*-
"""news-image-20261203: one-page broadsheet, Thursday 3 December 2026.
PIL only, drawn locally. Every story was date-checked against a source
published on 3 Dec 2026 (UTC); status tags show that source's confidence.
Counts printed on the page are computed from the lists in this file.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 248, 240)
INK = (18, 18, 18)
RED = (178, 24, 24)
BLUE = (24, 62, 140)
GREY = (105, 105, 105)
LIGHT = (232, 228, 216)
GOLD = (176, 128, 20)
FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SR = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"


def F(p, s):
    return ImageFont.truetype(p, s)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def rect(x, y, x2, y2, fill=None, outline=None, width=1):
    d.rectangle([x, y, x2, y2], fill=fill, outline=outline, width=width)


def txt(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


def wrap(s, font, maxw):
    out, cur = [], ""
    for w_ in s.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                out.append(cur)
            cur = w_
    if cur:
        out.append(cur)
    return out


# leads: (headline, body, source-status, region, field)
LEADS = [
    ("UKRAINE COUNTS 24 DEAD",
     "Russian drone & missile strikes kill 24 across Ukraine, 10 in Kyiv, 90 hurt; German embassy & National Opera damaged",
     "Al Jazeera / NHK - confirmed", "E Europe", "War"),
    ("224 FEARED DEAD OFF MAURITANIA",
     "Boat from Bargny, Senegal: 395 aboard, 171 survived near Nouadhibou; toll provisional - IOM confirms only 4 so far",
     "DPA via Qatar Tribune - provisional", "W Africa", "Migration"),
    ("KIM WRAPS UP BEIJING VISIT",
     "Kim Jong Un ends first state visit to China: Xi summit in Beijing, then Tianjin port & planning hall, home by train",
     "MK / Xinhua - confirmed", "E Asia", "Diplomacy"),
    ("NOVEMBER BREAKS 2C - A FIRST",
     "November 2026 averaged 2.05C above pre-industrial - first month ever over 2C; 15 days at/above 2C, Nov 28 hit 2.3C",
     "Copernicus via CNN - provisional", "Global", "Climate"),
]

# grid stories: (place, headline, source, status, region, field)
STORIES = [
    ("KYIV, UA", "Strike hits Obolon shopping centre Thu morning, at least 4 killed", "BBC/Reuters", "confirmed", "E Europe", "War"),
    ("BLACK SEA", "Russia says it struck 2 cargo ships carrying arms SW of Odesa", "Reuters", "claim", "E Europe", "War"),
    ("UKRAINE", "Zelenskyy seeks air defence; 60 Patriot interceptors await US OK", "Reuters", "confirmed", "E Europe", "Defence"),
    ("GERMANY", "Berlin summons Russia's ambassador after Kyiv embassy damaged", "BBC", "confirmed", "W Europe", "Diplomacy"),
    ("HORMUZ, IRAN", "IRGC: tanker hit a sea mine leaving Hormuz by southern route", "Reuters", "claim", "Gulf", "Energy"),
    ("KUWAIT", "Army review: radars missed drone in attack that killed 6 soldiers", "AP", "confirmed", "Gulf", "Defence"),
    ("UAE/PAKISTAN", "US cuts UBL UAE branches' dollar access over Iran sanctions", "Reuters", "confirmed", "Gulf", "Finance"),
    ("ISRAEL", "6 Bennett-faction MKs break away to negotiate with Eisenkot", "Reuters", "confirmed", "Middle East", "Politics"),
    ("GAZA", "Winter storms flood over 20,000 tents; families exposed", "OpenChron/UN", "reported", "Middle East", "Humanitarian"),
    ("RIYADH, SAUDI", "Houthi missile debris injures 4 in Riyadh, officials say", "OpenChron", "reported", "Middle East", "War"),
    ("SYRIA/USA", "Trump determination makes Syria eligible for US military aid", "The Hill", "confirmed", "Middle East", "Diplomacy"),
    ("DENMARK/FRANCE", "Frederiksen & Macron to sign nuclear-deterrence intent", "Reuters", "confirmed", "Scandinavia", "Defence"),
    ("NORWAY", "Nobel Peace Prize chair removed by Labour - first in 125 years", "BBC", "confirmed", "Scandinavia", "Politics"),
    ("VATICAN", "Abuse commission faults Church help for clergy-abuse survivors", "Reuters", "confirmed", "W Europe", "Religion"),
    ("EU", "EU ministers agree tougher visa checks for Russian nationals", "OpenChron", "reported", "W Europe", "Politics"),
    ("SPAIN", "Post-election coalition talks tangle over migration & defence", "OpenChron", "reported", "W Europe", "Politics"),
    ("FRANCE", "Le Pen: would reverse Palestinian statehood recognition if elected", "OpenChron", "reported", "W Europe", "Politics"),
    ("NEPAL", "3,915 missing from August floods declared dead; toll now 5,366", "BBC", "confirmed", "S Asia", "Disaster"),
    ("INDIA", "Parliament approves expansion & electoral-boundary redraw", "OpenChron", "reported", "S Asia", "Politics"),
    ("S KOREA", "Court upholds 5-year prison term for former first lady", "OpenChron", "reported", "E Asia", "Courts"),
    ("VIETNAM", "State-secrecy scope widened to big economic & corruption cases", "OpenChron", "reported", "SE Asia", "Law"),
    ("CHINA", "Regulators weigh rules for humanoid robots & dependency", "OpenChron", "reported", "E Asia", "Technology"),
    ("SUDAN", "Khartoum welcomes UAE exit from 4-party mediation group", "OpenChron", "reported", "E Africa", "Diplomacy"),
    ("NE AFRICA", "UN chief seeks $2.8bn to avert famine in Sudan, S Sudan, Somalia", "OpenChron", "reported", "E Africa", "Humanitarian"),
    ("NIGERIA", "Suspected Boko Haram attack on travellers in the north-east", "OpenChron", "reported", "W Africa", "Security"),
    ("SOUTH AFRICA", "Ramaphosa: DA must decide its future in governing coalition", "OpenChron", "reported", "S Africa", "Politics"),
    ("VENEZUELA", "Earthquake reconstruction bill put at $21.95bn, UN figure cited", "OpenChron", "reported", "Latin Am", "Economy"),
    ("BRAZIL", "Criminal groups expand grip across Amazon municipalities", "OpenChron", "reported", "Latin Am", "Security"),
    ("BOLIVIA", "Ex-army commander guilty over the 2024 armed uprising", "OpenChron", "reported", "Latin Am", "Courts"),
    ("ARGENTINA", "Explosions & major fire at a petrochemical plant", "OpenChron", "reported", "Latin Am", "Industry"),
    ("PERU", "Workers uncover pre-Hispanic burials about 700 years old", "OpenChron", "reported", "Latin Am", "Archaeology"),
    ("USA/COURTS", "Epstein estate to pay $35m to settle class suit over advisers", "Reuters", "confirmed", "N America", "Courts"),
    ("OHIO, USA", "2,500+ Toledo ballots left out of tally flip a state race", "AP", "confirmed", "N America", "Elections"),
    ("CALIFORNIA", "AG Bonta sues Kalshi as illegal sports-gambling platform", "The Hill", "confirmed", "N America", "Law"),
    ("USA/AI", "OpenAI, Anthropic, Microsoft, Google +4 urge encryption upgrades", "BBC", "confirmed", "N America", "AI"),
    ("USA/TECH", "Nvidia GC Teter's testimony contradicts CEO Huang in Congress", "AP/Politico", "reported", "N America", "Technology"),
    ("USA/ENERGY", "House passes permitting overhaul 249-176; signing expected", "Reuters", "reported", "N America", "Energy"),
    ("GLOBAL/FOOD", "FAO: farm output +62% since 2000, yet 645m hungry in 2025", "UN News/FAO", "confirmed", "Global", "Food"),
    ("GLOBAL/CRYPTO", "Bitcoin falls below $55,000, down over 10% in one day", "CoinDesk", "confirmed", "Global", "Crypto"),
    ("GLOBAL/MUSIC", "Spotify Wrapped: Bad Bunny most-streamed, record 5th time", "AP", "confirmed", "Global", "Music"),
    ("EU/TECH", "Commission: Meta may have failed on scam ads under the DSA", "OpenChron", "provisional", "W Europe", "Technology"),
    ("UK/CYBER", "UK to bar hospitals & schools from paying hacker ransoms", "OpenChron", "reported", "W Europe", "Cyber"),
    ("FIJI/PACIFIC", "Drought deepens in Fiji as record El Nino bites the Pacific", "Le Monde", "reported", "Oceania", "Climate"),
    ("AUSTRALIA", "Major coal-mine expansion approved despite climate criticism", "OpenChron", "reported", "Oceania", "Energy"),
]

TOTAL = len(LEADS) + len(STORIES)
REGIONS = sorted(set([s[3] for s in LEADS] + [s[4] for s in STORIES]))
FIELDS = sorted(set([s[4] for s in LEADS] + [s[5] for s in STORIES]))
SCENES_N = 12

# ---------------------------------------------------------------- masthead
rect(0, 0, W, 78, fill=INK)
txt(512, 4, "THE WORLD IN ONE DAY", F(SB, 40), fill=(255, 255, 255), anchor="ma")
txt(512, 50, "THURSDAY 3 DECEMBER 2026  -  ALL STORIES DATED 3 DEC 2026 (UTC)  -  DATE CHECKED",
    F(FB, 14), fill=(255, 214, 120), anchor="ma")
txt(14, 84, "%d dated stories  |  %d regions  |  %d fields  |  %d drawn scenes  |  map + UTC timeline  |  audited: sources & status on every story"
    % (TOTAL, len(REGIONS), len(FIELDS), SCENES_N), F(FB, 14), fill=RED)
d.line([0, 104, W, 104], fill=INK, width=3)

# ------------------------------------------------------------------- leads
for i, (h, b, s, rg, fl) in enumerate(LEADS):
    x = 14 + (i % 2) * 504
    y = 110 + (i // 2) * 108
    rect(x, y, x + 492, y + 102, fill=(255, 255, 255), outline=INK, width=2)
    rect(x, y, x + 492, y + 27, fill=RED if i < 2 else BLUE)
    txt(x + 9, y + 4, h, F(FB, 18), fill=(255, 255, 255))
    yy = y + 33
    for ln in wrap(b, F(SR, 15), 474):
        txt(x + 9, yy, ln, F(SR, 15))
        yy += 19
    txt(x + 9, y + 84, "%d. %s | %s / %s" % (i + 1, s, rg, fl), F(FB, 11), fill=GREY)

# ------------------------------------------------------------- scenes strip
SY = 332
txt(14, SY, "12 DRAWN SCENES:", F(FB, 12))
SCENES = ["Kyiv opera", "Nouadhibou boat", "Tianjin train", "2C thermometer",
          "Hormuz tanker", "Gaza tents", "Delhi parliament", "Bitcoin chart",
          "FAO wheat", "Wrapped phones", "Gaia stars", "Sei whale"]
sw = (W - 28 - 11 * 4) // 12
for i, name in enumerate(SCENES):
    x = 14 + i * (sw + 4)
    rect(x, SY + 16, x + sw, SY + 56, fill=LIGHT, outline=INK, width=1)
    cx, cy = x + sw // 2, SY + 34
    if i == 0:
        d.arc([cx - 14, cy - 12, cx + 14, cy + 10], 180, 360, fill=RED, width=2)
        d.line([cx - 16, cy + 10, cx + 16, cy + 10], fill=INK, width=2)
    elif i == 1:
        d.polygon([(cx - 16, cy + 4), (cx + 16, cy + 4), (cx + 8, cy + 12), (cx - 8, cy + 12)], outline=BLUE, width=2)
        d.line([cx, cy + 4, cx, cy - 12], fill=INK, width=2)
    elif i == 2:
        rect(cx - 16, cy - 8, cx + 16, cy + 6, outline=INK, width=2)
        d.line([cx - 16, cy + 12, cx + 16, cy + 12], fill=RED, width=2)
    elif i == 3:
        d.ellipse([cx - 5, cy + 2, cx + 5, cy + 12], fill=RED)
        rect(cx - 2, cy - 12, cx + 2, cy + 6, fill=RED)
    elif i == 4:
        d.polygon([(cx - 17, cy + 2), (cx + 17, cy + 2), (cx + 10, cy + 11), (cx - 10, cy + 11)], outline=INK, width=2)
        rect(cx - 8, cy - 8, cx + 8, cy + 2, outline=BLUE, width=2)
    elif i == 5:
        d.polygon([(cx, cy - 12), (cx - 16, cy + 10), (cx + 16, cy + 10)], outline=INK, width=2)
    elif i == 6:
        d.arc([cx - 13, cy - 10, cx + 13, cy + 12], 180, 360, fill=INK, width=2)
        d.line([cx, cy - 10, cx, cy - 15], fill=RED, width=2)
    elif i == 7:
        d.line([cx - 16, cy - 10, cx - 4, cy - 2, cx + 4, cy + 2, cx + 16, cy + 12], fill=RED, width=3)
    elif i == 8:
        d.line([cx, cy + 12, cx, cy - 12], fill=GOLD, width=2)
        for k in range(3):
            d.line([cx, cy - 10 + k * 7, cx - 7, cy - 14 + k * 7], fill=GOLD, width=2)
            d.line([cx, cy - 10 + k * 7, cx + 7, cy - 14 + k * 7], fill=GOLD, width=2)
    elif i == 9:
        d.arc([cx - 13, cy - 12, cx + 13, cy + 12], 180, 360, fill=BLUE, width=3)
        rect(cx - 15, cy - 2, cx - 9, cy + 8, fill=BLUE)
        rect(cx + 9, cy - 2, cx + 15, cy + 8, fill=BLUE)
    elif i == 10:
        for (dx, dy) in [(-10, -8), (0, -12), (11, -6), (-5, 2), (7, 6), (-13, 8)]:
            d.line([cx + dx - 3, cy + dy, cx + dx + 3, cy + dy], fill=INK, width=1)
            d.line([cx + dx, cy + dy - 3, cx + dx, cy + dy + 3], fill=INK, width=1)
    else:
        d.arc([cx - 17, cy - 10, cx + 13, cy + 12], 300, 140, fill=BLUE, width=3)
        d.polygon([(cx + 10, cy - 4), (cx + 18, cy - 10), (cx + 17, cy + 1)], outline=BLUE, width=2)
    for j, ln in enumerate(wrap(name, F(FB, 8), sw - 2)):
        txt(cx, SY + 58 + j * 9, ln, F(FB, 8), fill=INK, anchor="ma")

# ---------------------------------------------------------- map + timeline
MY = 418
rect(14, MY, 500, MY + 84, fill=(238, 242, 248), outline=INK, width=2)
txt(22, MY + 4, "MAP - WHERE TODAY HAPPENED (schematic)", F(FB, 12), fill=BLUE)
d.ellipse([36, MY + 30, 118, MY + 58], outline=GREY)
txt(77, MY + 38, "N.America", F(FR, 8), fill=GREY, anchor="ma")
d.ellipse([92, MY + 56, 132, MY + 78], outline=GREY)
d.ellipse([188, MY + 26, 258, MY + 52], outline=GREY)
txt(223, MY + 34, "Europe", F(FR, 8), fill=GREY, anchor="ma")
d.ellipse([200, MY + 50, 262, MY + 78], outline=GREY)
txt(231, MY + 60, "Africa", F(FR, 8), fill=GREY, anchor="ma")
d.ellipse([262, MY + 24, 416, MY + 58], outline=GREY)
txt(339, MY + 36, "Asia", F(FR, 8), fill=GREY, anchor="ma")
d.ellipse([372, MY + 56, 424, MY + 76], outline=GREY)
PINS = [(240, MY + 30, "Kyiv"), (208, MY + 64, "Nouadhibou"), (398, MY + 30, "Beijing"),
        (300, MY + 60, "Hormuz"), (266, MY + 50, "Gaza"), (344, MY + 42, "Nepal"),
        (52, MY + 34, "Washington"), (452, MY + 44, "Fiji")]
for px, py, lab in PINS:
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
    txt(px + 5, py - 5, lab, F(FB, 9))
txt(430, MY + 62, "Oceania", F(FR, 8), fill=GREY)

rect(514, MY, 1010, MY + 84, fill=(255, 255, 255), outline=INK, width=2)
txt(522, MY + 4, "UTC TIMELINE - 3 DEC 2026 (date check strip)", F(FB, 12), fill=BLUE)
for hh in range(0, 25, 3):
    x = 530 + hh * 19
    d.line([x, MY + 30, x, MY + 38], fill=INK, width=1)
    txt(x, MY + 40, "%02d" % hh, F(FR, 9), fill=GREY, anchor="ma")
d.line([530, MY + 34, 530 + 24 * 19, MY + 34], fill=INK, width=2)
bx = 530 + 15 * 19
d.ellipse([bx - 4, MY + 30, bx + 4, MY + 38], fill=RED)
txt(bx, MY + 54, "15:03 UTC Bitcoin intraday low $50,827 (TradingView)", F(FB, 10), fill=RED, anchor="ma")
txt(522, MY + 68, "Other items: dated 3 Dec 2026 by their named source; no time invented.", F(FR, 9), fill=GREY)

# -------------------------------------------------------------------- grid
GY = 512
cols = 3
colw = (W - 28 - (cols - 1) * 10) // cols
per = (len(STORIES) + cols - 1) // cols
HF = F(FB, 9)
SF = F(FR, 8)
for c in range(cols):
    x = 14 + c * (colw + 10)
    y = GY
    for idx in range(c * per, min((c + 1) * per, len(STORIES))):
        place, head, src, status, region, field = STORIES[idx]
        txt(x, y, "%d. %s | %s-%s | %s/%s" % (idx + 5, place, src, status, region, field), SF, fill=BLUE)
        yy = y + 10
        for ln in wrap(head, HF, colw - 4)[:2]:
            txt(x, yy, ln, HF)
            yy += 10
        y = yy + 2

# ------------------------------------------------------------------ footer
d.line([0, 988, W, 988], fill=INK, width=2)
txt(14, 994, "AUDIT: sources & status on every story (1-%d). Leads 1-4 above; stories 5-%d below. Date check: each item dated 3 Dec 2026 by its named source."
    % (TOTAL, TOTAL), F(FB, 10))
txt(14, 1008, "Figures as reported 3 Dec; 'provisional / claim / reported' tags mark unconfirmed items. Drawn in code (PIL); no AI imagery.",
    F(FR, 9), fill=GREY)

img.save("entry.png")
print("saved", TOTAL, "stories;", len(REGIONS), "regions", REGIONS)
print(len(FIELDS), "fields", FIELDS)
print("grid rows per col:", per)
