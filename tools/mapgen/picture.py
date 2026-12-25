"""The picture of a finished map (SPEC 21): python -m tools.mapgen picture <map>

Writes zones/<zone>/<id>/renders/map.webp, the only file of that folder: the composed map (map.svg), whole since it has
the letters of the grid at its edges, LONG px a side; one composed before that, cropped to the drawing with its labels. It is committed at the end of a run and shown in the map's pull request
(prtext.py). The paper sheet, which map.svg only links to, is put in here (paper.embed). Only our own composed map goes in, never a picture of the game's.
"""
import io
import os
import subprocess
import tempfile

from PIL import Image

from .imgio import atomic_write

FILE = 'renders/map.webp'                   # in the map's folder
QUALITY = 80                                # of the WebP (Akaden, 2026-12-24): the paper's grain makes a lossless one 4.9 MB
LONG = 2048                                 # px of the longer side
LOOK = 1024                                 # px of the whole map, to find the drawing in it
PAD = 8                                     # map units left around the drawing
AROUND = ('paper', 'grid', 'texture', 'edge')       # map.svg's layers that cover the whole map: no part of the drawing
LETTERS = 'grid.letters'                    # draw.grid_letters
FAINT = 16                                  # of 255: less is the end of a fade


def path(bundle):
    return os.path.join(bundle.zone, *FILE.split('/'))


def _rsvg(root, box, size):
    """The map-unit `box` of the map as an RGBA picture of `size` px. The files are closed before another opens them."""
    from lxml import etree
    root.attrib.update({'width': str(size[0]), 'height': str(size[1]), 'preserveAspectRatio': 'none',      # whole px
                        'viewBox': f'{box[0]:g} {box[1]:g} {box[2] - box[0]:g} {box[3] - box[1]:g}'})
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = os.path.join(tmp, 'map.svg'), os.path.join(tmp, 'map.png')
        with open(src, 'wb') as fh:
            fh.write(etree.tostring(root))
        subprocess.run(['rsvg-convert', '-w', str(size[0]), '-h', str(size[1]), src, '-o', dst], check=True)
        with Image.open(dst) as im:
            return im.convert('RGBA')


def drawing_box(svg):
    """The box of what is drawn and written on the map, in map units, with PAD around it; the whole map when that is
    nothing, and when it has the letters of the grid, which stand along all four edges."""
    from lxml import etree
    root = etree.fromstring(svg, etree.XMLParser(huge_tree=True))
    if any(e.get('id') == LETTERS for e in root.iter()):
        return 0, 0, 512, 512
    for g in list(root):
        if g.get('id') in AROUND:
            root.remove(g)
    seen = _rsvg(root, (0, 0, 512, 512), (LOOK, LOOK)).getchannel('A').point(lambda a: 255 * (a > FAINT)).getbbox()
    if not seen:
        return 0, 0, 512, 512
    k = 512 / LOOK
    return tuple(max(0, t * k - PAD) for t in seen[:2]) + tuple(min(512, t * k + PAD) for t in seen[2:])


def render(svg, repo=None):
    """The picture of a composed map (map.svg's bytes): with the paper files of `repo`, or on flat paper. Outside a torn edge it is transparent."""
    from lxml import etree
    from . import edge, paper
    root = etree.fromstring(svg, etree.XMLParser(huge_tree=True))
    if repo is None:
        paper.flat(root)
    else:
        paper.embed(root, repo)
    box = drawing_box(svg)
    w, h = box[2] - box[0], box[3] - box[1]
    k = LONG / max(w, h)
    img = _rsvg(root, box, (max(1, round(w * k)), max(1, round(h * k))))
    if edge.drawn(svg[:4096].decode('utf-8', 'ignore')):
        return img
    out = Image.new('RGB', img.size, (255, 255, 255))
    out.paste(img, mask=img.getchannel('A'))
    return out


def build(bundle):
    """Write the map's picture. Returns its path."""
    src = os.path.join(bundle.zone, 'map.svg')
    if not os.path.exists(src):
        raise SystemExit(f'{src}: no composed map; run compose first')
    with open(src, 'rb') as fh:
        img = render(fh.read(), bundle.repo)
    data = io.BytesIO()
    img.save(data, 'WEBP', quality=QUALITY, method=6)
    os.makedirs(os.path.dirname(path(bundle)), exist_ok=True)
    atomic_write(path(bundle), data.getvalue())
    return path(bundle)
