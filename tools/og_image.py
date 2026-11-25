"""docs/img/og.png: the 1200x630 picture link previews show (Discord, Reddit, chat apps): the site's name over the
games' logos.

    python tools/og_image.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

from build_page import GAMES, MERGED

ROOT = Path(__file__).resolve().parent.parent
LOGOS = ["sb1_us", "sb2_us", "sb3_eu", "sb4_jp", "sb5_jp", "pbw", "b64", "hero", "b642", "mega_us", "ssb", "pce90_us",
         "pce93_us", "pce94_jp", "pbcd", "nes1_us", "nes2_us", "gb1_wario", "gb2_us", "gb3_jp", "pocket", "max_blue",
         "tourn", "max2", "quest", "pbvb", "bdaman", "b64j"]
W, H, BG, PINK, INK, MUTED = 1200, 630, (12, 18, 48), (255, 92, 157), (242, 244, 255), (170, 179, 222)


def main():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    big = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 92)
    small = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 30)
    d.text((60, 44), "Bomberman", font=big, fill=INK)
    d.text((60 + d.textlength("Bomberman ", font=big), 44), "Codes", font=big, fill=PINK)
    d.text((62, 160), "Every password and secret for %d games, read from their code" % len(set(GAMES) - set(MERGED)), font=small, fill=MUTED)
    cols, cw, ch, top = 7, 156, 92, 236   # the logos, scaled by whole steps so their pixels stay square
    for i, name in enumerate(LOGOS):
        logo = Image.open(ROOT / "docs/img/logos" / (name + ".png")).convert("RGBA")
        s = max(1, min((cw - 16) // logo.width, (ch - 14) // logo.height)) if logo.width < cw else 0
        logo = logo.resize((logo.width * s, logo.height * s), Image.NEAREST) if s else logo
        logo.thumbnail((cw - 16, ch - 14), Image.LANCZOS)
        x = 60 + i % cols * cw + (cw - logo.width) // 2
        y = top + i // cols * ch + (ch - logo.height) // 2
        im.paste(logo, (x, y), logo)
    im.save(ROOT / "docs/img/og.png", optimize=True)
    print("docs/img/og.png", im.size)


if __name__ == "__main__":
    main()
