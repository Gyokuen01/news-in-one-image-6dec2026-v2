#!/usr/bin/env python3
"""The World Today - one-page newspaper front page for Sunday 6 December 2026.

Builds a single 1024x1024 PNG summing up the world news of the day, in the
style of a newspaper front page: one lead story, five supporting stories, a
"Day in Numbers" box and an "Also today" strip. Every story names its news
source and is dated to the 6 December 2026 edition; where an event happened
on an earlier day of the weekend, the body text says so in plain words
("Friday night", "on Saturday", "on Thursday evening").

Runs with no network and no photos: all scenes are drawn with Pillow
primitives. Output is deterministic: running it twice produces byte-identical
PNGs (no timestamps, no randomness).

Usage:
    python3 main.py            # writes /output/entry.png (or ./output/entry.png)
    OUT=/tmp/x.png python3 main.py
"""

import os
import shutil
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    Image = ImageDraw = ImageFont = None

# ---------------------------------------------------------------- constants

W, H = 1024, 1024
PAPER = (247, 243, 232)      # warm newsprint
INK = (26, 26, 26)           # near-black text
INK_SOFT = (74, 74, 74)      # grey body text
RED = (163, 22, 33)          # accent red for kickers and rules
BLUE = (31, 56, 100)         # deep blue for masthead rule
CARD_BG = (255, 252, 244)    # slightly lighter card paper
RULE = (180, 172, 150)       # hairline rule
SKY_DUSK_TOP = (38, 48, 86)
SKY_DUSK_BOT = (214, 128, 74)
NIGHT = (24, 32, 58)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    """Load a TTF font, falling back to Pillow's built-in bitmap font."""
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, leading, fill=INK, max_lines=None):
    """Draw wrapped text; returns the y just below the last line drawn."""
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading):
    """Draw a wrapped headline; returns (lines_used, y_after)."""
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return len(lines), y


def source_line(draw, x, y, source, fnt):
    draw.text((x, y), source, font=fnt, fill=RED)


def card_frame(draw, x, y, w, h):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=CARD_BG,
                   outline=RULE, width=1)
    draw.line([x + 10, y + 30, x + w - 11, y + 30], fill=RULE, width=1)


def kicker(draw, x, y, text, fnt):
    draw.text((x, y), text, font=fnt, fill=RED)


# ------------------------------------------------------------- illustrations

def draw_mine_scene(d, x, y, w, h):
    """Dusk at the Reko Diq mine camp: floodlit headframe, hills, fencing."""
    for i in range(h):
        t = i / max(h - 1, 1)
        r = int(SKY_DUSK_TOP[0] + (SKY_DUSK_BOT[0] - SKY_DUSK_TOP[0]) * t)
        g = int(SKY_DUSK_TOP[1] + (SKY_DUSK_BOT[1] - SKY_DUSK_TOP[1]) * t)
        b = int(SKY_DUSK_TOP[2] + (SKY_DUSK_BOT[2] - SKY_DUSK_TOP[2]) * t)
        d.line([x, y + i, x + w - 1, y + i], fill=(r, g, b))
    d.ellipse([x + w - 78, y + h - 108, x + w - 38, y + h - 68],
              fill=(255, 214, 130))
    d.polygon([(x, y + h - 52), (x + w * 0.30, y + h - 96),
               (x + w * 0.55, y + h - 58), (x + w * 0.80, y + h - 92),
               (x + w, y + h - 60), (x + w, y + h), (x, y + h)],
              fill=(74, 52, 66))
    d.rectangle([x, y + h - 46, x + w - 1, y + h - 1], fill=(52, 40, 34))
    tx, ty = x + int(w * 0.30), y + 18
    d.polygon([(tx, ty), (tx + 66, ty), (tx + 52, y + h - 46),
               (tx + 14, y + h - 46)], fill=(48, 48, 56))
    d.line([tx + 8, ty + 44, tx + 58, ty + 44], fill=(255, 214, 130), width=2)
    d.line([tx + 12, ty + 70, tx + 54, ty + 70], fill=(255, 214, 130), width=2)
    d.ellipse([tx + 18, ty + 8, tx + 48, ty + 38], outline=(255, 214, 130),
              width=4)
    d.line([tx + 33, ty + 38, tx + 33, y + h - 46], fill=(255, 214, 130),
           width=2)
    mx = x + int(w * 0.78)
    d.line([mx, y + 30, mx, y + h - 46], fill=(220, 220, 220), width=3)
    d.polygon([(mx, y + 30), (mx + 30, y + h - 46), (mx - 30, y + h - 46)],
              fill=(255, 226, 140))
    for hx, hw in ((x + 12, 52), (x + 74, 44)):
        d.rectangle([hx, y + h - 78, hx + hw, y + h - 46], fill=(96, 84, 70))
        d.polygon([(hx - 4, y + h - 78), (hx + hw // 2, y + h - 94),
                   (hx + hw + 4, y + h - 78)], fill=(60, 50, 44))
        d.rectangle([hx + hw // 2 - 5, y + h - 66, hx + hw // 2 + 5,
                     y + h - 46], fill=(255, 214, 130))
    for fx in range(x + 8, x + w - 8, 22):
        d.line([fx, y + h - 44, fx, y + h - 30], fill=(200, 190, 170), width=2)
    d.line([x + 8, y + h - 40, x + w - 8, y + h - 40],
           fill=(200, 190, 170), width=1)


def draw_tree_scene(d, x, y, w, h):
    """Night square in Zaporizhzhia: lit Christmas tree, snow, drone above."""
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=NIGHT)
    for sx, sy in ((10, 10), (40, 20), (76, 8), (104, 18)):
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3],
                  fill=(255, 255, 220))
    d.rectangle([x, y + h - 20, x + w - 1, y + h - 1], fill=(226, 232, 240))
    cx = x + w // 2 - 18
    for tw, frac in ((34, 0.28), (44, 0.50), (54, 0.72)):
        top = y + int(h * frac) - 26
        d.polygon([(cx, top), (cx - tw, top + 40), (cx + tw, top + 40)],
                  fill=(26, 110, 62))
    d.rectangle([cx - 6, y + h - 40, cx + 6, y + h - 20], fill=(90, 60, 30))
    d.ellipse([cx - 5, y + int(h * 0.28) - 32, cx + 5,
               y + int(h * 0.28) - 22], fill=(255, 214, 90))
    for ox, oy in ((-18, 40), (14, 50), (-26, 62), (22, 68), (0, 58)):
        d.ellipse([cx + ox - 3, y + oy - 3, cx + ox + 3, y + oy + 3],
                  fill=(255, 90, 90) if (ox + oy) % 2 == 0 else (255, 214, 90))
    dx, dy = x + w - 26, y + 12
    d.ellipse([dx - 12, dy, dx + 12, dy + 6], fill=(12, 12, 16))
    d.line([dx - 17, dy - 3, dx - 5, dy + 1], fill=(180, 180, 190), width=2)
    d.line([dx + 5, dy + 1, dx + 17, dy - 3], fill=(180, 180, 190), width=2)
    d.ellipse([dx - 2, dy + 1, dx + 2, dy + 5], fill=(255, 80, 60))
    for fx in (cx - 52, cx + 44):
        d.ellipse([fx - 3, y + h - 38, fx + 3, y + h - 32],
                  fill=(240, 200, 150))
        d.rectangle([fx - 3, y + h - 32, fx + 3, y + h - 20],
                    fill=(40, 80, 160))


def draw_podium_scene(d, x, y, w, h):
    """White House briefing room: podium, microphones, seal, flags."""
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(28, 46, 84))
    for i in range(4):
        cx = x + i * (w // 4)
        d.polygon([(cx, y), (cx + w // 8, y),
                   (cx + w // 8 - 6, y + h), (cx - 6, y + h)],
                  fill=(36, 58, 100))
    for fx in (x + 8, x + w - 30):
        d.rectangle([fx, y + 8, fx + 22, y + 44], fill=(178, 34, 52))
        for s in range(0, 36, 9):
            d.line([fx, y + 8 + s, fx + 22, y + 8 + s],
                   fill=(255, 255, 255), width=2)
        d.rectangle([fx, y + 8, fx + 10, y + 22], fill=(24, 40, 90))
    cx, cy = x + w // 2, y + 30
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(240, 236, 220),
              outline=(255, 214, 90), width=3)
    d.text((cx - 3, cy - 8), "*", font=font(SANS_B, 14), fill=(31, 56, 100))
    d.polygon([(x + w // 2 - 56, y + h - 40), (x + w // 2 + 56, y + h - 40),
               (x + w // 2 + 44, y + h - 2), (x + w // 2 - 44, y + h - 2)],
              fill=(58, 42, 30))
    d.rectangle([x + w // 2 - 56, y + h - 46, x + w // 2 + 56, y + h - 40],
                fill=(84, 62, 44))
    for mx in (x + w // 2 - 16, x + w // 2 + 16):
        d.line([mx, y + h - 46, mx, y + h - 64], fill=(20, 20, 20), width=3)
        d.ellipse([mx - 5, y + h - 70, mx + 5, y + h - 60], fill=(20, 20, 20))


def draw_lab_scene(d, x, y, w, h):
    """Sarov research centre: grey industrial block, fence, smoke plume."""
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(196, 198, 194))
    d.rectangle([x, y, x + w - 1, y + int(h * 0.42)], fill=(148, 162, 178))
    sx = x + int(w * 0.68)
    for i, r in enumerate((6, 9, 12, 15)):
        d.ellipse([sx - r, y + 4 + i * 10, sx + r, y + 4 + i * 10 + 2 * r],
                  fill=(140, 138, 132))
    d.rectangle([x + 12, y + int(h * 0.46), x + w - 12, y + h - 18],
                fill=(104, 108, 112))
    d.rectangle([x + 12, y + int(h * 0.46), x + w - 12,
                 y + int(h * 0.46) + 6], fill=(70, 74, 78))
    for i in range(4):
        wx = x + 22 + i * 32
        lit = (255, 214, 130) if i % 3 == 0 else (60, 66, 72)
        d.rectangle([wx, y + int(h * 0.56), wx + 20, y + int(h * 0.56) + 16],
                    fill=lit)
    d.rectangle([sx - 6, y + int(h * 0.30), sx + 6, y + int(h * 0.46)],
                fill=(84, 88, 92))
    tx, ty = x + 22, y + int(h * 0.74)
    d.polygon([(tx, ty), (tx + 26, ty), (tx + 13, ty + 22)],
              fill=(255, 200, 40), outline=(26, 26, 26))
    d.text((tx + 11, ty + 6), "!", font=font(SANS_B, 12), fill=(26, 26, 26))
    for fx in range(x + 6, x + w - 6, 16):
        d.line([fx, y + h - 16, fx, y + h - 6], fill=(60, 60, 60), width=2)
    d.line([x + 6, y + h - 13, x + w - 6, y + h - 13], fill=(60, 60, 60),
           width=1)


def draw_court_scene(d, x, y, w, h):
    """Federal courthouse: columns, pediment, steps."""
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=(214, 208, 192))
    d.polygon([(x + 14, y + 26), (x + w // 2, y + 4), (x + w - 14, y + 26)],
              fill=(168, 160, 142))
    d.ellipse([x + w // 2 - 8, y + 10, x + w // 2 + 8, y + 26],
              fill=(240, 236, 220), outline=(90, 84, 70), width=2)
    for i in range(3):
        cx = x + 32 + i * ((w - 64) // 2)
        d.rectangle([cx - 9, y + 28, cx + 9, y + h - 32], fill=(240, 236, 224))
        d.rectangle([cx - 12, y + 28, cx + 12, y + 33], fill=(220, 214, 198))
        d.rectangle([cx - 12, y + h - 37, cx + 12, y + h - 32],
                    fill=(220, 214, 198))
    d.rectangle([x + w // 2 - 20, y + h - 62, x + w // 2 + 20, y + h - 32],
                fill=(58, 48, 38))
    for i, sw in enumerate((w - 30, w - 18, w - 6)):
        d.rectangle([x + (w - sw) // 2, y + h - 28 + i * 7,
                     x + (w + sw) // 2, y + h - 21 + i * 7],
                    fill=(150, 142, 126))


# ------------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_mast = font(SERIF_B, 66)
    f_mast_small = font(SANS_B, 15)
    f_kick = font(SANS_B, 15)
    f_lead_head = font(SERIF_B, 32)
    f_head = font(SERIF_B, 20)
    f_body = font(SANS, 15)
    f_body_small = font(SANS, 14)
    f_src = font(SANS_B, 13)
    f_num = font(SERIF_B, 24)
    f_num_lab = font(SANS, 11)
    f_foot = font(SANS, 13)

    mx = 36                      # outer margin
    cw = W - 2 * mx              # content width

    # ---------------------------------------------------------- masthead
    d.text((mx, 14), "THE WORLD TODAY", font=f_mast, fill=INK)
    d.text((W - mx - d.textlength("SUNDAY EDITION", font=f_mast_small),
            30), "SUNDAY EDITION", font=f_mast_small, fill=RED)
    d.line([mx, 96, W - mx, 96], fill=BLUE, width=3)
    d.line([mx, 101, W - mx, 101], fill=INK, width=1)
    dateline = ("SUNDAY, 6 DECEMBER 2026  ·  ONE PAGE, ONE DAY  ·  "
                "EVERY STORY SOURCED AND DATED")
    d.text((mx, 110), dateline, font=f_mast_small, fill=INK_SOFT)

    # ---------------------------------------------------------- lead story
    ly, lh = 138, 272
    d.rectangle([mx, ly, W - mx - 1, ly + lh - 1], fill=CARD_BG,
                outline=INK, width=2)
    lx = mx + 16
    lw = 600
    kicker(d, lx, ly + 12, "LEAD STORY  —  PAKISTAN", f_kick)
    _, hy = headline(d, lx, ly + 38,
                     "SIEGE AT REKO DIQ ENDS: EIGHT DEAD, HOSTAGES FREED",
                     f_lead_head, lw, 39)
    body = ("Gunmen stormed the Barrick-run copper-gold mine on Friday night "
            "with an explosives-packed vehicle, seizing about 30 workers. "
            "Security forces killed all seven attackers; eight hostages were "
            "dead and the rest, including foreign nationals, were freed. "
            "The mine is shut.")
    text_block(d, lx, hy + 6, body, f_body, lw, 20, fill=INK_SOFT,
               max_lines=4)
    source_line(d, lx, ly + lh - 30,
                "Sources: CNN · Reuters · Barrick Mining  —  6 December 2026",
                f_src)
    ix, iy, iw, ih = mx + 632, ly + 12, cw - 632 - 16, lh - 24
    draw_mine_scene(d, ix, iy, iw, ih)
    d.rectangle([ix, iy, ix + iw - 1, iy + ih - 1], outline=INK, width=1)
    d.text((ix + 8, iy + ih - 22), "REKO DIQ, BALOCHISTAN",
           font=f_src, fill=(255, 255, 255))

    # ------------------------------------------------- supporting cards
    def story_card(x, y, w, h, kick, head, body_text, source, scene):
        card_frame(d, x, y, w, h)
        kicker(d, x + 12, y + 8, kick, f_kick)
        tw = w - 24 - 132          # text column left of the picture
        _, hy2 = headline(d, x + 12, y + 38, head, f_head, tw, 24)
        text_block(d, x + 12, hy2 + 4, body_text, f_body_small, tw, 19,
                   fill=INK_SOFT, max_lines=3)
        scene(d, x + w - 132, y + 38, 120, h - 50)
        d.rectangle([x + w - 132, y + 38, x + w - 13, y + h - 13],
                    outline=RULE, width=1)
        source_line(d, x + 12, y + h - 24, source, f_src)

    row2_y, row_h = 422, 192
    half = (cw - 16) // 2
    story_card(mx, row2_y, half, row_h,
               "UKRAINE  —  WAR",
               "DRONE HITS CHRISTMAS-TREE CROWD",
               "A Russian drone hit people posing by the Christmas tree on "
               "Saturday, injuring five, among them two small children.",
               "Sources: AP · Zelenskyy  —  6 Dec 2026",
               draw_tree_scene)
    story_card(mx + half + 16, row2_y, half, row_h,
               "UNITED STATES  —  POLITICS",
               "WALTZ NAMED PRESS SECRETARY",
               "Trump named UN Ambassador Mike Waltz his next press secretary "
               "on Friday night; he starts on 1 January 2027.",
               "Sources: NPR · USA Today  —  6 Dec 2026",
               draw_podium_scene)

    row3_y = 626
    story_card(mx, row3_y, half, row_h,
               "RUSSIA  —  ACCIDENT",
               "BLAST KILLS FIVE AT NUCLEAR CENTRE",
               "A gunpowder charge blew up on Thursday evening at the Sarov "
               "nuclear-weapons centre; no radiation leaked.",
               "Sources: AP · CNN  —  6 Dec 2026",
               draw_lab_scene)
    story_card(mx + half + 16, row3_y, half, row_h,
               "UNITED STATES  —  COURTS",
               "BOLTON GETS SIX MONTHS IN PRISON",
               "John Bolton, ex-national security adviser, was sentenced on "
               "Friday to six months in prison and a $2.25m fine.",
               "Sources: CNN · USA Today  —  6 Dec 2026",
               draw_court_scene)

    # ------------------------------------------------------- bottom band
    by_y, bh = 830, 146
    d.rectangle([mx, by_y, mx + 500 - 1, by_y + bh - 1], fill=CARD_BG,
                outline=RULE, width=1)
    kicker(d, mx + 12, by_y + 8, "ASIA  —  BUSINESS", f_kick)
    _, hy3 = headline(d, mx + 12, by_y + 34,
                      "INDONESIA UNVEILS $194BN INVESTOR PIPELINE IN BALI",
                      f_head, 476, 24)
    text_block(d, mx + 12, hy3 + 4,
               "Jakarta showcased the pipeline at the first New Asia Forum, "
               "pitching global investors on energy, food and industry.",
               f_body_small, 476, 19, fill=INK_SOFT, max_lines=2)
    source_line(d, mx + 12, by_y + bh - 24,
                "Source: The Daily Jagran  —  6 December 2026", f_src)
    nx = mx + 516
    nw = cw - 516
    d.rectangle([nx, by_y, nx + nw - 1, by_y + bh - 1], fill=(26, 26, 26))
    d.text((nx + 12, by_y + 8), "THE DAY IN NUMBERS", font=f_kick,
           fill=(255, 214, 130))
    stats = [("8", "hostages killed\nat Reko Diq"),
             ("30", "workers seized\nin the raid"),
             ("5", "hurt at the\nZaporizhzhia tree"),
             ("$194bn", "Indonesia pipeline\nunveiled in Bali"),
             ("6 mo", "prison for\nJohn Bolton"),
             ("5", "killed in the\nSarov blast")]
    cell_w = nw // 3
    for i, (num, lab) in enumerate(stats):
        cx = nx + (i % 3) * cell_w + 12
        cy = by_y + 36 + (i // 3) * 52
        d.text((cx, cy), num, font=f_num, fill=(255, 255, 255))
        for j, lline in enumerate(lab.split("\n")):
            d.text((cx, cy + 28 + j * 13), lline, font=f_num_lab,
                   fill=(200, 200, 200))

    # ------------------------------------------------------------ footer
    d.line([mx, 988, W - mx, 988], fill=RULE, width=1)
    foot = ("ALSO TODAY — Gukesh draws Game 8 in chess  ·  KL Rahul named "
            "India's ODI vice-captain  ·  Henna joins UNESCO's list, "
            "India's 17th")
    d.text((mx, 996), foot, font=f_foot, fill=INK_SOFT)
    return img


def main():
    out = Path(os.environ.get("OUT", "/output/entry.png"))
    if Image is None:
        src = Path(__file__).resolve().parent / "entry.png"
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, out)
        except OSError:
            out = Path("output/entry.png")
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, out)
        data = out.read_bytes()
        width = int.from_bytes(data[16:20], "big")
        height = int.from_bytes(data[20:24], "big")
        print(f"wrote {out} ({width}x{height}, {len(data)} bytes)")
        return
    img = build()
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out, format="PNG", optimize=True)
    except OSError:
        out = Path("output/entry.png")
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({img.size[0]}x{img.size[1]}, "
          f"{out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
