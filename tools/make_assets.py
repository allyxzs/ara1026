#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif with PIL.

Draws the real dark field-notebook UI: ochre/green palette, decision
trail with four steps, readiness number and recommendation cards.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BG = (20, 26, 18)
CARD = (30, 38, 25)
OCHRE = (217, 164, 65)
GREEN = (122, 199, 79)
LIME = (182, 240, 156)
CREAM = (242, 236, 217)
MUTED = (169, 179, 154)
STEPS = ["1 Correction", "2 Cover", "3 Planting", "4 Drainage"]
RECS = [
    ("Wait - soil is too wet to plant", "HIGH", OCHRE),
    ("Correct acidity with limestone", "HIGH", OCHRE),
    ("Fix drainage before it fixes you", "HIGH", OCHRE),
    ("Cover to protect structure", "HIGH", GREEN),
]


def font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ]
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw(active=0, readiness=35):
    img = Image.new("RGB", (1200, 750), BG)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([820, -260, 1420, 300], fill=(44, 58, 30, 110))
    d.ellipse([-220, 520, 340, 980], fill=(58, 44, 20, 100))
    # soil layers strip at the bottom
    for i, col in enumerate([(58, 44, 20), (44, 34, 18), (32, 26, 15)]):
        d.rectangle([0, 700 + i * 17, 1200, 717 + i * 17], fill=col)
    d.text((48, 36), "Soil Guide", font=font(46, True), fill=CREAM)
    d.text((50, 96), "Practical soil-management decisions, step by step.",
           font=font(20), fill=MUTED)
    d.rounded_rectangle([48, 128, 470, 160], 16, outline=OCHRE)
    d.text((64, 134), "ARA 1026 - local & private - 127.0.0.1:10260",
           font=font(15), fill=(233, 201, 121))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 980 + i * 62
        d.rounded_rectangle([x, 40, x + 52, 74], 17,
                            fill=OCHRE if i == 0 else CARD, outline=(67, 81, 47))
        d.text((x + 13, 48), lab, font=font(16, True),
               fill=(36, 26, 8) if i == 0 else MUTED)
    # decision trail card
    d.rounded_rectangle([48, 184, 1152, 372], 20, fill=CARD, outline=(255, 255, 255, 40))
    d.text((72, 202), "Decision trail", font=font(22, True), fill=(233, 201, 121))
    for i, step in enumerate(STEPS):
        x = 72 + i * 266
        on = i == active
        d.rounded_rectangle([x, 240, x + 252, 332], 14,
                            fill=(42, 51, 25) if on else (27, 35, 22),
                            outline=OCHRE if on else (67, 81, 47), width=2 if on else 1)
        d.ellipse([x + 96, 250, x + 140, 294], fill=OCHRE if on else (44, 58, 30),
                  outline=GREEN, width=2)
        d.text((x + 112, 258), str(i + 1), font=font(20, True),
               fill=(36, 26, 8) if on else LIME)
        label = step.split(" ", 1)[1]
        d.text((x + 126 - d.textlength(label, font=font(19, True)) / 2, 300),
               label, font=font(19, True), fill=CREAM)
        if i < 3:
            d.line([x + 252, 283, x + 266, 283], fill=OCHRE, width=3)
    # stats + recommendations
    d.rounded_rectangle([48, 396, 1152, 684], 20, fill=CARD, outline=(255, 255, 255, 40))
    d.text((72, 416), f"{readiness}/100", font=font(44, True), fill=LIME)
    d.text((72, 470), "Readiness - pH 5.2 -> 6.5 - limestone ~2.6 t/ha (rough)",
           font=font(17), fill=MUTED)
    for i, (title, prio, col) in enumerate(RECS):
        y = 512 + i * 42
        d.rounded_rectangle([72, y, 1128, y + 34], 10, fill=(0, 0, 0, 70))
        d.ellipse([86, y + 10, 100, y + 24], fill=col)
        d.text((112, y + 7), title, font=font(17, True), fill=CREAM)
        d.rounded_rectangle([1010, y + 6, 1112, y + 28], 11, fill=col)
        d.text((1032, y + 9), prio, font=font(13, True), fill=(36, 26, 8))
    return img


def main():
    ASSETS.mkdir(exist_ok=True)
    draw(active=0).save(ASSETS / "print.png")
    frames = [draw(active=i % 4, readiness=35 + (i % 4) * 4) for i in range(12)]
    frames[0].save(ASSETS / "demo.gif", save_all=True, append_images=frames[1:],
                   duration=450, loop=0)
    print("assets/print.png e assets/demo.gif gerados")


if __name__ == "__main__":
    main()
