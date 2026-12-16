"""Nakreslí ikony appky (stromček, hviezda, nápis 9.B). Spusti: python3 nastroje/ikony.py"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
S = 1024
NIGHT, NIGHT2 = (15, 42, 74), (29, 74, 122)
GREEN, GREEN2 = (44, 110, 73), (60, 140, 92)
RED, GOLD, SNOW = (214, 40, 57), (255, 196, 61), (244, 248, 255)


def star(d, cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)


def draw():
    img = Image.new("RGB", (S, S), NIGHT)
    d = ImageDraw.Draw(img)
    # jemný prechod hore
    for y in range(S):
        t = max(0.0, 1 - y / (S * 0.7))
        c = tuple(int(NIGHT[i] + (NIGHT2[i] - NIGHT[i]) * t) for i in range(3))
        d.line([(0, y), (S, y)], fill=c)
    rnd = random.Random(9)
    for _ in range(70):
        x, y, r = rnd.randint(0, S), rnd.randint(0, S), rnd.randint(4, 11)
        d.ellipse([x - r, y - r, x + r, y + r], fill=SNOW)
    # sneh dole
    d.ellipse([-200, 830, S + 200, 1300], fill=SNOW)
    # kmeň
    d.rectangle([462, 720, 562, 840], fill=(110, 66, 38))
    # tri poschodia stromčeka
    for top, bot, half, col in ((210, 470, 190, GREEN2), (330, 620, 260, GREEN), (450, 760, 330, GREEN2)):
        d.polygon([(512, top), (512 - half, bot), (512 + half, bot)], fill=col)
    # gule
    for x, y, c in ((450, 420, RED), (590, 450, GOLD), (400, 580, GOLD), (560, 560, RED),
                    (640, 690, RED), (330, 720, RED), (500, 690, GOLD)):
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=c)
    star(d, 512, 200, 95, GOLD)
    # nápis 9.B
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 150)
    txt = "9.B"
    w = d.textlength(txt, font=font)
    d.text(((S - w) / 2 + 6, 846), txt, font=font, fill=(0, 0, 0, 80))
    d.text(((S - w) / 2, 840), txt, font=font, fill=RED)
    return img


def main():
    img = draw()
    out = ROOT / "icons"
    out.mkdir(exist_ok=True)
    for size, name in ((180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")):
        img.resize((size, size), Image.LANCZOS).save(out / name)


if __name__ == "__main__":
    main()
