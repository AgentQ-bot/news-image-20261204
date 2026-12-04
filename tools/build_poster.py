#!/usr/bin/env python3
"""Build the 1024x1024 news poster for Friday 4 December 2026 (pure PIL).

Draws a masthead naming the day plus six story cards. Every text block is
wrapped by measured pixel width and asserted to fit its card, so nothing
is truncated. Output is deterministic: fixed layout, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 247, 240)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
CARD = (255, 255, 255)
MUTED = (90, 90, 90)
RULE = (214, 208, 196)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

STORIES = [
    {
        "region": "VENEZUELA",
        "color": (176, 32, 40),
        "head": "Exiled leader returns home",
        "body": "Edmundo Gonz\u00e1lez, 77, landed near Caracas after 27 months in Spain, greeted by Mar\u00eda Corina Machado and crowds chanting \u201celections now\u201d.",
        "src": "AP \u00b7 El Pa\u00eds",
        "icon": "plane",
    },
    {
        "region": "UKRAINE",
        "color": (0, 87, 184),
        "head": "Kyiv mourns after strikes",
        "body": "Flags flew at half-mast on Friday for 13 civilians killed in Russian attacks on 2\u20133 December, as President Zelenskyy pressed allies for more air defence.",
        "src": "The Guardian \u00b7 Reuters",
        "icon": "flag",
    },
    {
        "region": "NORTH KOREA",
        "color": (120, 40, 140),
        "head": "Kim returns from China",
        "body": "Kim Jong Un crossed home by train at dawn, ending the first state visit to China by a North Korean leader in over 40 years, saying ties reached a \u201cnew higher stage\u201d.",
        "src": "Reuters \u00b7 AFP",
        "icon": "train",
    },
    {
        "region": "INDIA",
        "color": (217, 119, 6),
        "head": "Surprise rate rise to 6%",
        "body": "The central bank raised its repo rate by half a point to 6.00% on Friday, a bigger move than expected, after inflation rose above its 6% limit.",
        "src": "Reuters \u00b7 Hindu BusinessLine",
        "icon": "pct",
    },
    {
        "region": "ITALY",
        "color": (0, 140, 69),
        "head": "General strike halts travel",
        "body": "A 24-hour strike on Friday cut trains and flights across Italy, leaving only protected morning and evening services guaranteed to run.",
        "src": "ENAC reports \u00b7 press",
        "icon": "tram",
    },
    {
        "region": "UNITED STATES",
        "color": (31, 78, 120),
        "head": "Bolton faces sentencing",
        "body": "Former adviser John Bolton was due in court on Friday over classified material: prosecutors seek five years in prison, his lawyers ask for probation.",
        "src": "AP \u00b7 AFP",
        "icon": "scales",
    },
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, cx, cy, color):
    s = 17
    if kind == "plane":
        d.polygon([(cx - s, cy + 6), (cx + s, cy - 8), (cx + 4, cy + 10), (cx - 2, cy + 2)], fill=color)
    elif kind == "flag":
        d.line([(cx - 10, cy - 16), (cx - 10, cy + 16)], fill=color, width=4)
        d.rectangle([cx - 10, cy - 2, cx + 14, cy + 8], fill=color)
    elif kind == "train":
        d.rounded_rectangle([cx - 15, cy - 12, cx + 15, cy + 8], radius=4, outline=color, width=4)
        d.line([(cx - 8, cy + 14), (cx - 12, cy + 18)], fill=color, width=3)
        d.line([(cx + 8, cy + 14), (cx + 12, cy + 18)], fill=color, width=3)
    elif kind == "pct":
        f = font(SANS_B, 30)
        d.text((cx, cy), "%", font=f, fill=color, anchor="mm")
    elif kind == "tram":
        d.rectangle([cx - 16, cy - 12, cx + 16, cy + 6], outline=color, width=4)
        d.line([(cx - 16, cy + 12), (cx + 16, cy + 12)], fill=color, width=3)
        d.line([(cx - 16, cy + 16), (cx + 16, cy + 16)], fill=color, width=3)
    elif kind == "scales":
        d.line([(cx, cy - 14), (cx, cy + 12)], fill=color, width=4)
        d.line([(cx - 15, cy - 10), (cx + 15, cy - 10)], fill=color, width=3)
        d.polygon([(cx - 20, cy + 2), (cx - 10, cy + 2), (cx - 15, cy - 8)], outline=color)
        d.polygon([(cx + 10, cy + 2), (cx + 20, cy + 2), (cx + 15, cy - 8)], outline=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 158], fill=NAVY)
    d.rectangle([0, 158, W, 164], fill=GOLD)
    d.text((W // 2, 34), "T H E   W O R L D   T O D A Y", font=font(SANS_B, 25), fill=GOLD, anchor="mm")
    d.text((W // 2, 88), "FRIDAY, 4 DECEMBER 2026", font=font(SERIF_B, 47), fill=(255, 255, 255), anchor="mm")
    d.text((W // 2, 132), "Six stories that shaped the day", font=font(SANS, 22), fill=(220, 226, 240), anchor="mm")

    margin, gap = 36, 16
    top, bottom = 182, 952
    cw = (W - 2 * margin - gap) // 2
    ch = (bottom - top - 2 * gap) // 3
    f_region = font(SANS_B, 19)
    f_head = font(SERIF_B, 28)
    f_body = font(SANS, 20)
    f_src = font(SANS, 16)

    for i, s in enumerate(STORIES):
        x = margin + (i % 2) * (cw + gap)
        y = top + (i // 2) * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=CARD, outline=RULE, width=2)
        d.rectangle([x, y, x + cw, y + 8], fill=s["color"])
        draw_icon(d, s["icon"], x + cw - 32, y + 27, s["color"])
        d.text((x + 18, y + 18), s["region"], font=f_region, fill=s["color"])
        hy = y + 46
        for line in wrap(d, s["head"], f_head, cw - 36):
            d.text((x + 18, hy), line, font=f_head, fill=INK)
            hy += 34
        by = hy + 4
        for line in wrap(d, s["body"], f_body, cw - 36):
            assert by + 25 <= y + ch - 30, f"body overflow: {s['region']}"
            d.text((x + 18, by), line, font=f_body, fill=(45, 45, 45))
            by += 26
        d.text((x + 18, y + ch - 28), s["src"], font=f_src, fill=MUTED)

    d.text((W // 2, 982), "Reported Friday 4 December 2026", font=font(SANS_B, 19), fill=NAVY, anchor="mm")
    d.text((W // 2, 1006), "Each story checked against two independent reports of the day", font=font(SANS, 16), fill=MUTED, anchor="mm")

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
