"""Give every picture in docs/*.md a description: `![](img/g/x.png)` gets one from the card that shows the same
picture (its "Picture:" words, else its effect), else from the sentence the picture follows. Pictures that already
have a description are left alone, so it is safe to rerun.

    python tools/alt_text.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = re.compile(r"!\[\]\((img/([^/)]+)/([^)]+))\)")


def plain(s):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\s+", " ", s.replace("**", "").replace("`", "").replace("|", " "))
    return re.sub(r"^(?:★ ?New|Known|New|★)(?!\w)[\s:.,]*", "", s.strip(" -:;,")).strip(" -:;,")


def short(s, n=140):
    s = s.strip().rstrip(".")
    if len(s) <= n: return s
    return s[:n].rsplit(" ", 1)[0].rstrip(",;:(") + "…"


def from_text(lines, k, start):
    """The sentence a picture follows: the text before it in its paragraph, list item or table row."""
    if lines[k].lstrip().startswith("|"):
        before = plain(lines[k].split("|")[1])
    else:
        j = k   # a list item or paragraph can run over several lines
        while j > 0 and not lines[j].lstrip().startswith("- ") and plain(lines[j - 1]) and not lines[j - 1].lstrip().startswith(("#", "|")):
            j -= 1
        before = plain(" ".join(lines[j:k] + [lines[k][:start]]))
    if not before:
        j = k - 1
        while j >= 0 and not plain(lines[j]): j -= 1
        before = plain(lines[j]) if j >= 0 and not lines[j].startswith("#") else ""
    sents = [x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z★\"(])", before) if len(x) > 3]
    return short(sents[-1]) if sents else ""


REGION = {"jp": "Japan", "us": "US", "eu": "Europe", "demo": "demo", "wario": "Wario"}


def named(stem, folder, game):
    """A description from the file name: title_jp is "Title screen (Japan)", a logo is "<game> logo"."""
    w = stem.split("_")
    words = " ".join("title screen" if x == "title" else x for x in w if x not in REGION) or "picture"
    if folder == "logos": words = game + " logo"
    return words[0].upper() + words[1:] + "".join(" (%s)" % REGION[x] for x in w if x in REGION)


def main():
    changed = 0
    for md in sorted((ROOT / "docs").glob("*.md")):
        g = md.stem
        cj = ROOT / "docs" / (g + "_codes.json")
        cards = {}
        for e in (json.loads(cj.read_text(encoding="utf-8")) if cj.exists() else []):
            if e.get("img") and e["img"] not in cards: cards[e["img"]] = e
        raw = md.read_bytes().decode("utf-8")
        crlf = "\r\n" in raw
        lines = raw.replace("\r\n", "\n").split("\n")
        name = re.sub(r"^# |\s*\(.*$|:.*$", "", lines[0]).strip()
        top = next((i for i, x in enumerate(lines) if x.startswith("## ")), len(lines))
        for k, line in enumerate(lines):
            many = len(set(IMG.findall(line))) > 1
            def fill(m):
                e = cards.get(m.group(3)) if m.group(2) == g else None
                pic = (re.search(r"Pictures?: (.*?)\.(?:\s|$)", e.get("note", "")) or [None, ""])[1] if e else ""
                alt = short(f"{plain(e['code'])}: {plain(pic)}") if pic else short(plain(e["effect"])) if e else from_text(lines, k, m.start())
                stem = Path(m.group(3)).stem
                if not e and (k < top or m.group(2) in ("logos", "items") or many or not re.match(r"[A-Z0-9\"★(]", alt or "x") or len(alt) < 8):
                    alt = named(stem, m.group(2), name)   # under the heading, an icon, one of several, or no usable sentence
                return "![%s](%s)" % (alt.replace("[", "(").replace("]", ")"), m.group(1))
            new = IMG.sub(fill, line)
            if new != line: lines[k] = new; changed += 1
        out = "\n".join(lines)
        md.write_bytes((out.replace("\n", "\r\n") if crlf else out).encode("utf-8"))
    print("alt_text: %d lines given picture descriptions" % changed)


if __name__ == "__main__":
    main()
