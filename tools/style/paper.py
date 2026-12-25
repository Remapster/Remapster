"""Make the paper files of the maps, assets/paper/<theme>-dark.jpg and -light.jpg, from assets/paper/sheet.webp and the `themes`
in assets/style/tokens.json (docs/mapgen/SPEC.md, section 47). After a change of either:

    ./mgpy tools/style/paper.py
"""
import os
import pathlib
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))

from tools.mapgen import compose, paper  # noqa: E402

if __name__ == '__main__':
    for path in paper.make(compose.load_tokens(REPO), REPO):
        print(f'{path} ({os.path.getsize(REPO / path) // 1024} KB)')
