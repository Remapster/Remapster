"""The paper of the maps for the pack (docs/mapgen/SPEC.md, 47): one picture for each theme, the blank sheet in the theme's colours.

mapgen lays the sheet over a map as two pictures, one that darkens and one that lightens. The addon needs only this one: the map times
the picture, over the flat colour of the paper. It is half as wide as the sheet, which loses only the finest grain."""
import io
import json
import os

import numpy as np
from PIL import Image

from tools.mapgen import paper as P

from .rules import Stop

SHEET, TOKENS = f'{P.FOLDER}/sheet.webp', 'assets/style/tokens.json'
HALF = 2
QUALITY = 92                  # at 85 the blocks of the JPEG show where the map is zoomed in all the way


def file(theme):
    """Its name in the pack, before it is packed."""
    return f'paper-{theme}.jpg'


def themes(tokens):
    """{theme: what the index says of it}. paper: its colour without stains, as compose writes it. tint: a colour's new red, green and
    blue, each from four numbers (tools/mapgen/paper.py)."""
    def paper(name):
        return '#%02x%02x%02x' % tuple(int(v) for v in np.round(P.Theme(tokens, name).paper * 255))
    return {name: {'paper': paper(name), **{k: v for k, v in said.items() if k == 'tint'}} for name, said in P.themes(tokens).items()}


def make(sheet, tokens):
    """{name in the pack: its bytes}, for every theme. `sheet`: the bytes of SHEET."""
    with Image.open(io.BytesIO(sheet)) as im:
        whole = np.asarray(im.convert('RGB')) / 255
    share, made = whole / np.median(whole.reshape(-1, 3), 0), {}
    h, w = (n // HALF for n in share.shape[:2])
    for name in P.themes(tokens):
        theme = P.Theme(tokens, name)
        small = (theme.sheet(share) * theme.paper).reshape(h, HALF, w, HALF, 3).mean((1, 3))
        out = io.BytesIO()
        Image.fromarray(np.uint8(np.round(small * 255))).save(out, 'JPEG', quality=QUALITY, subsampling=0, optimize=True)
        made[file(name)] = out.getvalue()
    return made


def read(repo):
    """(the sheet's bytes, the tokens) of a checkout."""
    try:
        with open(os.path.join(repo, SHEET), 'rb') as sheet, open(os.path.join(repo, TOKENS), encoding='utf-8') as tokens:
            return sheet.read(), json.load(tokens)
    except FileNotFoundError as e:
        raise Stop(f'the paper of the maps is missing: {e.filename}') from None
