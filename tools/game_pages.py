"""A page of its own for each game, g/<id>/index.html, so a shared link shows that game in its preview (Discord,
Reddit, chat apps read the page's og: tags and never see the #game part of the main page's address). The page sends
the reader straight on to the game on the main page, keeping a card's #slug. Its preview picture, docs/og/<id>.jpg,
is the game's logo, name, system and year, card count and title screen. Also writes sitemap.xml and robots.txt.

    python tools/game_pages.py   (after build_page.py: it reads the games from index.html)
"""
import html
import json
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://maxxthunder.github.io/bomberman/"
W, H, BG, PINK, INK, MUTED = 1200, 630, (12, 18, 48), (255, 92, 157), (242, 244, 255), (170, 179, 222)
# the games as the page has them: name, system, year, logo and title picture for the version shown first, cards listed
READ = r"""
const html = require('fs').readFileSync(process.argv[1], 'utf8');
const src = html.match(/<script id="data">([\s\S]*?)<\/script>/)[1];
const out = new Function(src + `
  return GAMES.map(g => { const v = defaultVer(g), [dir, pic, byVer] = TITLE_SHOT[g.id];
    return { id: g.id, name: g.name, family: SHORT[g.family] || g.family, year: g.year, intro: g.intro || "",
      logo: logoFor(g, v), shot: dir + "/" + ((byVer && byVer[(v || "").toLowerCase()]) || pic), cards: CODES[g.id].filter(listed).length }; });`)();
console.log(JSON.stringify(out));
"""


def scaled(im, w, h):
    """Fit in w x h: whole-number steps for small pixel art, so pixels stay square; otherwise a smooth resize to fill."""
    s = min(w // im.width, h // im.height)
    if s >= 2: return im.resize((im.width * s, im.height * s), Image.NEAREST)
    f = min(w / im.width, h / im.height)
    return im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)


def wrap(d, text, font, width):
    lines, line = [], ""
    for word in text.split():
        t = (line + " " + word).strip()
        if d.textlength(t, font=font) <= width: line = t
        else: lines.append(line); line = word
    return lines + [line] if line else lines


def picture(g, out):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    brand = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 44)
    name = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 46)
    small = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 30)
    d.text((56, 40), "Bomberman", font=brand, fill=INK)
    d.text((56 + d.textlength("Bomberman ", font=brand), 40), "Codes", font=brand, fill=PINK)
    shot = scaled(Image.open(ROOT / "docs/img" / (g["shot"] + ".png")).convert("RGB"), 560, 470)
    im.paste(shot, (W - 56 - shot.width, (H - shot.height) // 2 + 20))
    left = W - 56 - shot.width - 56 - 56
    logo = scaled(Image.open(ROOT / "docs/img/logos" / (g["logo"] + ".png")).convert("RGBA"), left, 150)
    im.paste(logo, (56, 130), logo)
    y = 130 + logo.height + 28
    for line in wrap(d, g["name"], name, left)[:3]:
        d.text((56, y), line, font=name, fill=INK); y += 58
    d.text((56, y + 6), "%s · %s" % (g["family"], g["year"]), font=small, fill=MUTED)
    d.text((56, H - 86), "%d codes and secrets" % g["cards"], font=small, fill=PINK)
    im.save(out, quality=88, optimize=True)


def page(g):
    e = lambda s: html.escape(str(s), quote=True)
    first = g["intro"].split(". ")[0].rstrip(".")
    desc = ("%s. " % first if first else "") + "%d codes and secrets, read from the game's own code and tested in emulators." % g["cards"]
    title = "%s: codes and secrets" % g["name"]
    to = "../../#" + g["id"]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · Bomberman Codes</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Bomberman Codes">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}g/{g['id']}/">
<meta property="og:image" content="{SITE}docs/og/{g['id']}.jpg">
<meta property="og:image:width" content="{W}">
<meta property="og:image:height" content="{H}">
<meta property="og:image:alt" content="{e(g['name'])}: its logo and title screen">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../../favicon.ico" sizes="any">
<meta http-equiv="refresh" content="0; url={to}">
<script>location.replace("{to}" + (location.hash.length > 1 ? "/" + location.hash.slice(1) : ""));</script>
</head>
<body><p><a href="{to}">{e(title)}</a></p></body>
</html>
"""


def main():
    games = json.loads(subprocess.run(["node", "-e", READ, str(ROOT / "index.html")], capture_output=True, text=True,
                                      encoding="utf-8", check=True).stdout)
    pages, pics = ROOT / "g", ROOT / "docs" / "og"
    for d in (pages, pics):   # made fresh each time, so a game that leaves the page takes its files with it
        shutil.rmtree(d, ignore_errors=True); d.mkdir()
    for g in games:
        (pages / g["id"]).mkdir()
        (pages / g["id"] / "index.html").write_bytes(page(g).encode("utf-8"))
        picture(g, pics / (g["id"] + ".jpg"))
    # for search engines: every game page (robots.txt is only read at the host's root, so the sitemap is also
    # submitted by hand, once, in Google Search Console)
    urls = [SITE] + [SITE + "g/%s/" % g["id"] for g in games]
    (ROOT / "sitemap.xml").write_bytes(('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join("  <url><loc>%s</loc></url>\n" % u for u in urls) + "</urlset>\n").encode("utf-8"))
    (ROOT / "robots.txt").write_bytes(("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % SITE).encode("utf-8"))
    print("game pages: %d (g/<id>/, docs/og/<id>.jpg), sitemap.xml, robots.txt" % len(games))


if __name__ == "__main__":
    main()
