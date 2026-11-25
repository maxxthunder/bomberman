"""Rebuild the site in one go, stopping at the first step that fails:
the given scripts (a game's notes-and-pictures script, for instance), then the picture descriptions in docs/*.md, the WebP copies, the link-preview picture,
index.html, each game's own page for link previews, and the page check.

    python tools/pipeline.py [script.py ...]
"""
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent


def run(*cmd):
    print("==>", " ".join(str(c) for c in cmd), flush=True)
    if subprocess.run([str(c) for c in cmd]).returncode:
        sys.exit("stopped: %s failed" % Path(str(cmd[1])).name)


def main():
    for script in sys.argv[1:]:   # each runs from its own folder, as the scripts expect
        p = Path(script).resolve()
        print("==>", p, flush=True)
        if subprocess.run([sys.executable, p.name], cwd=p.parent).returncode:
            sys.exit("stopped: %s failed" % p.name)
    run(sys.executable, TOOLS / "alt_text.py")
    run(sys.executable, TOOLS / "webp.py")
    run(sys.executable, TOOLS / "og_image.py")
    run(sys.executable, TOOLS / "build_page.py")
    run(sys.executable, TOOLS / "game_pages.py")
    run("node", TOOLS / "check_page.mjs")
    print("all steps passed")


if __name__ == "__main__":
    main()
