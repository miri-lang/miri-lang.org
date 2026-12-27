#!/usr/bin/env python3
"""Compile the programs of the game tutorial, and check what its pages quote.

Run from anywhere:  python3 tools/gen_game_tutorial.py

Each step of docs/game/index.html is a whole program, `_includes/examples/game-*.mi`.
This script compiles every one with `miri build --target web-gpu` and vendors the
manifest to `assets/demos/bundles/`, where assets/js/miri-demos.js finds it. It also
checks that each excerpt a page shows stands in that step's program, at any depth of
indentation, so an edit to a program cannot leave the text behind.

Expects the Miri repo checked out as a sibling directory named `miri`, with a release
compiler built.
"""
import html
import pathlib
import re
import sys
import tempfile
import textwrap

from gen_demo_bundles import BUNDLES, COMPILER, RUNTIME_JS_DST, SITE, compiler_env, run

PROGRAMS = SITE / "_includes" / "examples"
GUIDE = SITE / "docs" / "game" / "index.html"
EXCERPT = re.compile(r'<pre><code class="language-miri">(.*?)</code></pre>', re.DOTALL)
STEP = re.compile(r'game-step\.html step="([^"]+)"')


def check_excerpts() -> int:
    """Each excerpt is in the program of the last step shown before it."""
    # The first section of the page is the intro, which shows the finished game.
    program, count = "", 0
    for section in GUIDE.read_text().split("<h2 ")[1:]:
        step = STEP.search(section)
        if step:
            program = (PROGRAMS / f"{step.group(1)}.mi").read_text()
        for excerpt in EXCERPT.findall(section):
            code = html.unescape(excerpt)
            if not any(textwrap.indent(code, " " * depth) + "\n" in program for depth in (0, 4, 8, 12)):
                sys.exit(f"not in the program of its step:\n{code}")
            count += 1
    return count


def main() -> None:
    print(f"{check_excerpts()} excerpts match their programs")
    with tempfile.TemporaryDirectory() as folder:
        for source in sorted(PROGRAMS.glob("game-*.mi")):
            out = pathlib.Path(folder) / source.stem
            run([str(COMPILER), "build", "--release", "--target", "web-gpu",
                 "--out", str(out), str(source)], env=compiler_env())
            if (out / "miri-gpu.js").read_bytes() != RUNTIME_JS_DST.read_bytes():
                sys.exit("the compiler has a newer runtime than the site: "
                         "run tools/gen_demo_bundles.py first")
            manifest = (out / f"{source.stem}.json").read_bytes()
            (BUNDLES / f"{source.stem}.json").write_bytes(manifest)
            print(f"  {source.stem:<16} {len(manifest) / 1000:6.1f} kB")


if __name__ == "__main__":
    main()
