"""Render entry.png: a newspaper front page summing up the world news of
Saturday 28 November 2026.

Run: python3 gen_image.py  (writes entry.png next to this file)
The picture is drawn with Pillow from the STORIES data below, which was
researched from AP / Reuters / AFP reporting of 28 November 2026.
The entrypoint main.py only copies the finished image; it runs on the
standard library alone, so the image must be rendered here, in advance.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 40
PAPER = (246, 241, 231)
INK = (26, 26, 26)
RED = (179, 38, 30)
NAVY = (31, 42, 55)
GREY = (110, 105, 95)
BLUE = (31, 78, 121)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


LEAD = {
    "tag": "AFGHANISTAN",
    "headline": "Blast beside Afghan school kills 10, wounds 110",
    "body": (
        "An explosives depot beside a middle school in Asadabad, Kunar, "
        "exploded on Saturday morning, killing 10 people, most of them "
        "students. Officials blame negligence at the depot."
    ),
}

STORIES = [
    {
        "tag": "UKRAINE",
        "color": BLUE,
        "headline": "Russia claims record 1,246 drones downed",
        "body": (
            "Ukraine says Russia launched 162 drones overnight, and Kyiv "
            "proposes a Black Sea ceasefire to keep grain moving."
        ),
    },
    {
        "tag": "TAIWAN",
        "color": BLUE,
        "headline": "Taiwan votes as China circles the island",
        "body": (
            "The KMT holds Taipei and New Taipei in local elections; China "
            "sends 33 warplanes and 8 warships around Taiwan."
        ),
    },
    {
        "tag": "AUSTRALIA",
        "color": BLUE,
        "headline": "Victoria turns after 12 years of Labor",
        "body": (
            "The Liberal-National Coalition wins a landslide; Jess Wilson "
            "is set to become premier."
        ),
    },
    {
        "tag": "GAZA",
        "color": RED,
        "headline": "Israeli strike kills two MSF staff",
        "body": (
            "The medical charity says 17 of its staff have now been killed "
            "in Gaza."
        ),
    },
    {
        "tag": "MYANMAR",
        "color": RED,
        "headline": "Airstrike hits wedding; about 20 killed",
        "body": (
            "Witnesses say children are among the dead in a conflict-zone "
            "attack on a wedding venue."
        ),
    },
    {
        "tag": "FALKLANDS",
        "color": BLUE,
        "headline": "Tribunal rejects Argentina's oil-drilling bid",
        "body": (
            "Judges vote 18-3 that the court lacks jurisdiction over "
            "sovereignty."
        ),
    },
]

TICKER_LINES = [
    "Spain votes Sunday  \u00b7  Germany \u20ac556bn budget  \u00b7  Kenya cult "
    "guilty: 123 dead",
    "Peru crash kills 8  \u00b7  US hits Iran-blockade ship  \u00b7  Argentina "
    "bans money printing",
]


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.line([(MARGIN, 26), (W - MARGIN, 26)], fill=INK, width=3)
    f_mast = font(SERIF_B, 96)
    d.text((W / 2, 34), "THE WORLD", font=f_mast, fill=INK, anchor="ma")
    f_sub = font(SANS_B, 30)
    d.text((W / 2, 142), "IN ONE IMAGE", font=f_sub, fill=INK, anchor="ma")
    f_date = font(SANS_B, 28)
    d.text((W / 2, 180), "SATURDAY 28 NOVEMBER 2026", font=f_date,
           fill=RED, anchor="ma")
    d.line([(MARGIN, 222), (W - MARGIN, 222)], fill=INK, width=2)
    d.line([(MARGIN, 227), (W - MARGIN, 227)], fill=INK, width=1)

    # Lead story
    y = 244
    f_tag = font(SANS_B, 18)
    d.text((MARGIN, y), LEAD["tag"] + "  \u00b7  LEAD STORY", font=f_tag,
           fill=RED)
    y += 30
    f_head = font(SERIF_B, 44)
    for line in wrap(d, LEAD["headline"], f_head, W - 2 * MARGIN):
        d.text((MARGIN, y), line, font=f_head, fill=INK)
        y += 50
    f_body = font(SANS, 22)
    for line in wrap(d, LEAD["body"], f_body, W - 2 * MARGIN):
        d.text((MARGIN, y), line, font=f_body, fill=INK)
        y += 28
    y += 6
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=2)

    # Story grid: 2 columns x 3 rows
    col_w = (W - 2 * MARGIN - 16) // 2
    row_h = 140
    y0 = y + 14
    for i, s in enumerate(STORIES):
        cx = MARGIN + (i % 2) * (col_w + 16)
        cy = y0 + (i // 2) * row_h
        d.rectangle([cx, cy + 4, cx + 5, cy + row_h - 18], fill=s["color"])
        tx = cx + 18
        d.text((tx, cy), s["tag"], font=f_tag, fill=s["color"])
        f_h = font(SERIF_B, 26)
        hy = cy + 24
        for line in wrap(d, s["headline"], f_h, col_w - 18)[:2]:
            d.text((tx, hy), line, font=f_h, fill=INK)
            hy += 30
        f_b = font(SANS, 19)
        by = hy + 4
        for line in wrap(d, s["body"], f_b, col_w - 18)[:2]:
            d.text((tx, by), line, font=f_b, fill=INK)
            by += 22

    # Ticker band
    ty = y0 + 3 * row_h + 8
    d.rectangle([MARGIN, ty, W - MARGIN, ty + 58], fill=NAVY)
    f_tick = font(SANS, 19)
    f_tick_b = font(SANS_B, 19)
    d.text((MARGIN + 14, ty + 7), "ALSO TODAY", font=f_tick_b, fill=(255, 255, 255))
    lx = MARGIN + 14 + d.textlength("ALSO TODAY  ", font=f_tick_b)
    ly = ty + 7
    for line in TICKER_LINES:
        d.text((lx, ly), line, font=f_tick, fill=(235, 235, 235))
        ly += 24

    # Footer
    f_foot = font(SANS, 16)
    d.text((W / 2, H - 26), "Sources: AP  \u00b7  Reuters  \u00b7  AFP",
           font=f_foot, fill=GREY, anchor="ma")
    return img


if __name__ == "__main__":
    im = draw()
    im.save("entry.png", optimize=True)
    print("wrote entry.png", im.size)
