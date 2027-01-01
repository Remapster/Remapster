"""The `compose` stage (SPEC.md 10, 11): the agent's drawing.svg, the height maps and the labels into map.svg.

`python -m tools.mapgen compose <map>` reads zones/<zone>/<id>/drawing.svg (the cartographer's), decor.svg and
labels.json (the decorator's, SPEC 19) and writes map.svg and map.png beside them. decor.svg's `stairs`, `landmarks` and
`decorations` go to steps.gen.stairs, buildings.gen.landmarks and decorations.gen.decor, above the drawing's. Stairs are
the decorator's thin, faint lines again since 2026-12-23 (SPEC 39); the map draws no door symbols (2026-12-19). A `doors`
group, a door symbol, a tread outside the decor's `stairs`, and any stairs in drawing.svg are skipped and named in
compose.json (`decor_skipped`); buildings.gen.doors stays in the layer contract, empty. It writes the layer contract (every layer of the tokens with its `.gen` groups and,
for owner `both`, an `.art` sublayer), moves the drawing's groups into it (table below), then adds:

- the height shading of SPEC 10 in `shading.gen`: flat tone regions between the drawn walls in towns and dungeons
  (darker isobands where a region spans more than one band; every step where it holds levels of different steps,
  such as two terraces joined by a stair, or a deck over a street parted from it by a drop no wall follows), 12-band
  isobands in fields;
- the darker edge of natural ground, the shadow at the foot of drops (SPEC 39, relief.py);
- roads under the height tone, with a soft edge; the lines of what carries `data-unreached` at half their opacity; the
  two fades of the open sea (SPEC 39), and the fill of holes (W-11) and pits (W-12);
- the token wobble on natural `rm-m-wall` lines in fields, and on every such line of an area-layout drawing;
- the tapered ends of wall lines that end in the open (relief.open_ends), and what all lines need where they meet
  (`drawn_lines`, joints.py, SPEC 40);
- a line between treads that lie farther apart than the style guide says (`close_treads`), and the outline of the land as
  a natural wall (`draw_coast`, `land_edges`);
- the red dashed lines of the zone's jumps, with a sack where one needs an item and a key where one needs a key item (jumps.py, SPEC 58);
- the title and the compass, by title.json and compass.json alone (title.py, SPEC 43; compass.py, SPEC 45), in `ornaments.gen`; not in
  a preview, and no map without the file has one;
- the signs at many ways into one zone and their legend, by signs.json alone (signs.py, SPEC 57), in `ornaments.gen`; a way that has one ends
  at it. As the title, not in a preview;
- the grid, on top of everything and multiplied, and the labels with leaders and line breaks: the exit ornaments of zones/<zone>/<id>/ornaments.json plus the
  agent's labels, which are written into its `generated` section with the rule `mapgen.agent`. An exit label in
  labels.json (the exit's id, type `exit`; agent-in seeds the missing ones, `exit_labels`) replaces the generated one
  on the map only: the ornament file keeps the generated one. The passage stubs stay.

What goes in as a picture, a mask or a blur goes in a second time as plain shapes, hidden, for the addon (vectors.py, SPEC 41);
not in a preview.

compose.json reports, besides the counts, the layer contract ids map.svg lacks (`contract_missing`) and why the addon could
not draw the map (`addon_problem`, SPEC 41): report rows, never a failure.

Then, from the previous map.svg: every `.art` subtree, unknown top-level layers, `<defs>` children not named `rm-*`
and Inkscape's namedview are copied through, and the hide hook (`hidden` in zones/<zone>/<id>/settings.json) sets
display="none" on the generated elements it lists.

The heights, the tone and what relief.py works out from them depend on drawing.svg, the height maps, the frame, the tokens and the code
alone, and take most of compose's time. `shading` keeps them in the map's cache (<cache>/shading/), so a compose of
the same drawing with other decor or labels (the decorator's previews, the final map after them) takes them from
there. Losing that folder costs only time.

`--preview` reads a role's sandbox instead (the cartographer's agent-in/out/drawing.svg; the decorator's
decor-in/drawing.svg with decor-in/out/decor.svg and labels.json), skips the copy-through and the hide hook, and
writes only <sandbox>/preview/map.png and map.svg (which `ximap`'s `map` draws): nothing in zones/ or metadata/.
"""
import ast
import base64
import collections
import copy
import functools
import glob
import hashlib
import io
import itertools
import json
import logging
import math
import os
import pickle
import re
import subprocess
import tempfile
import time
import zlib
from concurrent.futures import ThreadPoolExecutor
from xml.sax.saxutils import escape, quoteattr

import numpy as np
import PIL
import scipy
import shapely
from lxml import etree
from PIL import Image, ImageDraw
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import nearest_points, substring

from tools.style import arrows as red_arrows

from . import arrowfade as AF
from . import draw as D
from . import glow as G
from . import imgio
from . import joints as J
from . import jumps as JP
from . import layout as LY
from . import made as MADE
from . import mapnumbers as MN
from . import osys
from . import svgread as SR
from . import tone as TN
from . import vectors as V
from .bundle import file_hash, polygons
from .params import load_settings

log = logging.getLogger('mapgen')

TOKENS = 'assets/style/tokens.json'
TOKENS_CSS = 'assets/style/tokens.css'
NS = {'svg': 'http://www.w3.org/2000/svg', 'inkscape': 'http://www.inkscape.org/namespaces/inkscape',
      'sodipodi': 'http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd', 'rm': 'urn:remapster',
      'xlink': 'http://www.w3.org/1999/xlink'}
INK = '{%s}' % NS['inkscape']
SVG = '{%s}' % NS['svg']

# Fixed .gen groups per layer. Level-numbered groups are added per drawn level.
GEN_GROUPS = {
    'paper': ['fill'],
    'terrain': ['walkable-L{level}', 'edge', 'roads', 'tone', 'context', 'holes'],
    'shading': ['tone', 'drops', 'holes'],
    'water': ['fill', 'edge'],
    'walls': ['L{level}', 'hidden', 'interiors'],
    'steps': ['slopes', 'stairs'],
    'buildings': ['blocks', 'doors', 'landmarks'],
    'decorations': ['stencils', 'decor'],
    'labels': [],
    'ornaments': [],
    'grid': [],
    'texture': [],
}
# drawing.svg group -> map.svg group (SPEC 11); `walls` goes to walls.gen.L<k> by the floor it bounds
GROUP_MAP = {'context': 'terrain.gen.context', 'interiors': 'walls.gen.interiors',
             'buildings': 'buildings.gen.blocks', 'walls-hidden': 'walls.gen.hidden',
             'slopes': 'steps.gen.slopes', 'decorations': 'decorations.gen.stencils'}
# What the addon shows as it is in the game now, such as a ship at its dock: the mark in decor.svg and map.svg, and their group in map.svg
LIVE, LIVE_GROUP = 'data-live', 'decorations.gen.live'
BANNER, BANNER_GROUP = '#rm-banner-', 'ornaments.gen.banner'      # a nation's banner (style guide N-16): its stencils, and where it goes
BANNER_SOFT, BANNER_NEAR = 8, 24      # px: how softly its glow goes over from one ground to the other, and how far round it that is looked at
# drawing.svg groups older drawings may have that the map no longer draws (2026-12-19), named in `decor_skipped`
DRAWING_DROPPED = ('doors',)
# decor.svg group (the decorator's, SPEC 19, 20, 23) -> map.svg group: water under the floor (its outlines, stroke-only
# classes, to water.gen.edge), the rest above the cartographer's
DECOR_MAP = {'water': 'water.gen.fill', 'stairs': 'steps.gen.stairs', 'landmarks': 'buildings.gen.landmarks',
             'decorations': 'decorations.gen.decor'}
CLOSE_GAP = 2.0           # yalm: wall ends this close to another wall or the floor edge are joined for the tone
WALL_STRIP = 0.25         # yalm: walls buffered by this split the tone regions
WALL_CLEAR = 0.75         # yalm: heights this close to a drawn wall are left out, the nearest ones beyond stand in
FILLS = {False: ('floor_built',), True: ('floor_field', 'floor_edge')}    # floor fills the tone of laid, of natural ground lies on
MIN_DROP = 1.0            # yalm: a lower raise gets no tone of its own, whatever people step over (params.py)
MIN_PATCH = 40.0          # square yalm: nor does a smaller patch inside a region, whatever its height. On 230 and
                          # 245 the scraps reach 31, the one real patch (230's sunken street) is 1,095
STEEP = 1.2               # yalm for each yalm: floor steeper than this over about a yalm is the side of something
CLIFF_LONG = 12.0         # yalm: a shorter drop with no line, of less than a tone step, is a bump in the floor, no edge of a terrace
TONE_STRAIGHT = 5.0       # yalm: over this the edges of the tones are drawn straight
SCRAP = 2.0               # yalm: heights in a strip no wider than this on the wrong side of a wall are those of the floor behind it
STRAY_SLOPE = 0.5         # yalm for each yalm: so much may a floor climb between two pieces of it that the data parts
NEAR_EDGE = 0.5           # yalm: a level this near the edge between two tones, and flatter than this, has one of the two
LEVEL_FLAT = 0.5          # yalm: a patch whose heights lie within this (10th to 90th percentile) and within a third of
                          # a tone step is a level, not a slope
ROOF_EDGE = 3.0           # yalm: how far past its room's outline a roof may reach (239's manors: 1.6 to 2.8)
PROP_WIDE = 5.0           # yalm: a raised thing narrower than this, no larger than PROP_AREA, that no drawn line touches
PROP_AREA = 80.0          # square yalm: lies loose on the floor (112's beams: 39 to 46)
LINE_NEAR = 3 / 4         # map units (3 px of the 2048 map): a line this near an edge is drawn along it
BANK = 5.0                # map units (20 px): so far the bank of a river that ends runs along it
RIVER_END = 1.25          # map units (5 px): so near to the line between its banks' ends a river's water ends there too
RIVER_FADE = 2.5, 6.0     # times its width, and map units (24 px) at least: over that a river fades out at such an end
SHORE_NEAR = 2.0          # map units (8 px): water that ends this near a drawn line ends at that shore (238: 3 to 8 px)
SEA_RIM = 1.0             # map units (4 px): water that comes this near the square edge of the map is open sea
BANK_SIDE, BANK_PART = 16.0, 3.0         # map units: a coast is a man-made bank where a side this long meets one of at least BANK_PART
BANK_CORNER, BANK_LONE = 6.0, 50.0       # at a right angle, or over a cut corner this long; a side of BANK_LONE is one by itself
BANK_REST = 10.0                         # map units: what is shorter than this between banks, or at their end, belongs to them
SEA_GAP, SEA_PART = 8.0, 1024.0          # map units, and their square (a grid cell): so far a bridge parts the sea, and so large is what it parts
TREADS = 6.5, 16.0        # px of the 2048 map: two treads of a flight this far apart get a line between them; the guide says 4 to 6
WIDE_FLIGHT = 4           # treads: a flight of fewer that lie far apart is left as it was drawn
TREAD_TURN = 35.0         # degrees: how far neighbouring treads may be turned to one another
INDOORS = 0.75            # map units (3 px): a flight that comes out of its room no farther lies in it
UNDER = 6.0               # map units (24 px): how far a wall under a bridge is drawn on to where it goes on beyond
LAND_NEAR = 1.5           # map units (6 px): gaps in the outline of the land that count as shut
COAST_RIM = 4.0           # map units (16 px): water that comes this near the outer line of the grid has a coast, no bank
SEA_GRID = 1024           # px: the grid of the sea's fades, which are wide and soft
SEA_CELL = 8              # px of the 2048 map: the cells `sea_share` measures in
SEA_SOFT = 16             # px of the 2048 map: the distance from the coast is evened out over this, so that no ridge shows between two coasts
BAY_CELLS, BAY_RAYS, BAY_SPOTS = 128, 72, 600        # `enclosed`: the grid it looks about on, in how many directions, from how many places
NO_SHORE = {'rm-m-ripple', 'rm-m-trail', 'rm-m-highlight', 'rm-m-grid', 'rm-m-leader'}      # lines that bound nothing
WAY_SIDE = 'rm-m-trail'   # but among the drawing's walls it is the side of a covered way, a wall (style guide E-08)
COVERED_FROM = 'data-covered-from'          # on a covered way's floor: how far from the exit its roof begins, in map units
WAY_LEAST = 6.0           # map units: a shorter way past an exit has no room to fade out
ROOM_BARE = 0.05          # share of a room: with no more than this off the drawn floor it needs none of its own
PAIRED = 12               # free ends of a room's outline: with more, its doors are found nearest first
ROOM_DOOR = 1.0           # map units: a room's floor goes this far through its doors, to under the floor outside
ROOM_EDGE = 0.25          # map units: a lower room's wall this close to the edge of the upper one lies beside it, not under it
LABEL_GRID = 1024         # px: the picture of what lies under the labels
PAPER_NEAR = 3            # levels of luminance of 255: ground this little darker than the paper counts as paper
HALO_GRID = 2048          # px: the mask of the paper round the symbols
WAY_BEHIND = 2.0          # map units: floor beside a way behind a wall of its own is not where it starts, when that makes any part of it this much nearer
WAY_WALL = 0.625          # map units: about half a wall's line, which stands on the edge of that floor
WAY_ON = 8.0              # map units: a wall that goes on for longer than this past the end of a way is not only its side
PIT_END = 0.5             # share of the edge where a way has faded out: with so much of it at a pit it leads into that
WAY_RIM = 2.0             # map units: the fade of a way reaches this far past its sides, over the lines there
TONE_GRID = 1024         # px: the grid of the smooth tone in the open
TONE_EVEN = 2.0          # yalm: over this the heights of a town or dungeon are evened out before they are parted in steps
SOFT_STEPS = 10          # shapes: the light of the first step comes up in so many along a slope
TONE_SIMPLIFY = 0.5       # yalm: how far the edge of a tone may move to become a straight line
PREVIEW_PX = 4096         # px: a preview's picture, and the most its shading is worked out at (a large field's is 8192)
HIDDEN_OPACITY = '0.8'     # of the walls under a bridge
COVERED_OPACITY = '0.75'   # of the sides of a covered way past an exit, as the lower room's (style guide E-04, R-04)
WAY_SNAP = 2.5             # map units (10 px): the side of a way past an exit goes on from the end of a wall this near
WAY_BLEND = 6.0            # map units: over this length it moves over to where that wall ends
PAST_GRID = 0.5            # map units: a line that ends no farther than this outside the grid ends at its outer line
LIGHT_BORDER = 'rm-glow'   # the class of the group in a stencil that lightens what is under it, whatever its colour
BARE = 5.0                 # map units (20 px): so much of a coast along the floor may fade with the water at its end
CURVE = 24                 # pieces of a drawn curve, 4 times as many for a full circle: with 8 a round wall had corners
HAND_HEAD = 5.0            # map units: a hand-drawn arrowhead is no longer than this


def load_tokens(repo='.'):
    with open(os.path.join(repo, TOKENS), encoding='utf-8') as fh:
        return json.load(fh)


def layer_ids(repo='.'):
    return [(l['id'], l['owner']) for l in load_tokens(repo)['layers']]


def gen_ids(levels, repo='.'):
    """Every layer, `.gen`, `.art` and fixed group id of the contract for these levels."""
    out = []
    for lid, owner in layer_ids(repo):
        out += [lid, f'{lid}.gen'] + ([f'{lid}.art'] if owner == 'both' else [])
        for g in GEN_GROUPS[lid]:
            out += [f'{lid}.gen.{g.format(level=l)}' for l in levels] if '{level}' in g else [f'{lid}.gen.{g}']
    return out


def merge_patch(target, patch):
    """RFC 7386, as tools/ornaments/validate.py."""
    if not isinstance(patch, dict):
        return copy.deepcopy(patch)
    out = copy.deepcopy(target) if isinstance(target, dict) else {}
    for k, v in patch.items():
        if v is None:
            out.pop(k, None)
        else:
            out[k] = merge_patch(out.get(k), v)
    return out


# ---- labels ---------------------------------------------------------------------------------------------------------

LOCAL_KEYS = ('note', 'room', 'by_hand')     # labels.json keys for the checks (its source, the room it names) and the tools (SPEC 50), not the ornament's


def agent_ornament(lab):
    """An entry of labels.json as the ornament compose writes into `generated` (SPEC 9.2, 19): no `note`, `room` or
    `by_hand`, a generated source with the rule mapgen.agent."""
    o = {k: copy.deepcopy(v) for k, v in lab.items() if k not in (*LOCAL_KEYS, 'look')}
    if look := D.look_of(lab):
        o['look'] = look
    o['id'] = lab['id'] if ':' in lab['id'] else f'agent:{lab["id"]}'
    o['source'] = {'kind': 'generated', 'rule': 'mapgen.agent', 'key': lab['id'], 'confidence': 'medium'}
    return o


def zone_namer(repo='.'):
    from tools.gatherers.cli import zone_name
    cache = {}

    def name(z):
        if z is None:
            return ''
        if z not in cache:
            cache[z] = zone_name(repo, z)
        return cache[z]
    return name


def read_labels(path):
    """The labels of labels.json in map units, whichever space the file is in, without what an editor removed."""
    gone = removed_labels(path)
    return [lab for lab in LY.read_labels(path)[0] if lab.get('id') not in gone]


def kind_glows(path):
    """{kind: glow} that an editor set for all of a kind on the map, from labels.json (glow.py)."""
    if not os.path.exists(path):
        return {}
    with open(path, encoding='utf-8') as fh:
        return G.of_kinds(json.load(fh))


def removed_labels(path):
    """The ids of the labels that an editor removed, which labels.json keeps beside `labels` (SPEC 50)."""
    if not os.path.exists(path):
        return set()
    with open(path, encoding='utf-8') as fh:
        doc = json.load(fh)
    return {lab.get('id') for lab in doc.get('removed', [])} if isinstance(doc, dict) else set()


def look_problems(lab):
    """What compose does not take as it is written in the `look` of a label: it draws the nearest that is allowed."""
    look = lab.get('look')
    if look is None:
        return []
    if not isinstance(look, dict):
        return ['`look` is not an object']
    out = [f'`look.{k}` is unknown' for k in look if k not in (*D.LOOK, 'glow')] + (G.problems(look['glow'], 'look.glow') if 'glow' in look else [])
    for k, (least, most) in D.LOOK.items():
        if k in look and not D.is_number(look[k]):
            out.append(f'`look.{k}` is not a number')
        elif k in look and not least <= look[k] <= most:
            out.append(f'`look.{k}` is {look[k]:g}, not from {least:g} to {most:g}')
    return out


def label_problems(doc, bundle=None, repo='.', looks=True):
    """What keeps compose from reading a labels.json (parsed): [] when every label is an object with an id of its own,
    and (with `bundle`) compose can draw it: each is drawn here as compose does, so whatever key it needs is missed.
    With `looks` also what stops nothing: a `look` or a kind's `glow` that compose brings into range."""
    labels = doc.get('labels', []) if isinstance(doc, dict) else doc
    if not isinstance(labels, list):
        return ['labels is not a list']
    out, seen = [], set()
    if looks and isinstance(doc, dict) and isinstance(doc.get(G.KEY, {}), dict):
        out += [p for kind, glow in doc.get(G.KEY, {}).items() for p in G.problems(glow, f'{G.KEY}.{kind}', share=False)]
    for i, lab in enumerate(labels, 1):
        fid = lab.get('id') if isinstance(lab, dict) else None
        if not isinstance(fid, str) or not fid:
            out.append(f'label {i} has no id: {json.dumps(lab, ensure_ascii=False)[:80]}')
        elif fid in seen:
            out.append(f'label {i}: the id {fid} is there twice')
        elif _not_xml(lab):
            out.append(f'label {i} ({json.dumps(fid)}) has a control character, which no SVG can hold, in '
                       + ', '.join(_not_xml(lab)))
        elif bundle is not None:
            try:
                _draw_label(lab, isinstance(doc, dict) and doc.get('units') == 'px', bundle.frame(), repo)
            except KeyError as e:
                out.append(f'label {i} ({fid}) has no {e.args[0] if e.args else e}')
            except Exception as e:
                out.append(f'label {i} ({fid}) cannot be drawn: {type(e).__name__}: {e}')
        if looks and isinstance(lab, dict):
            out += [f'label {i} ({fid}): {p}' for p in look_problems(lab)]
        seen.add(fid)
    return out


def _draw_label(lab, px, frame, repo):
    """One label of labels.json as `build` draws it."""
    o = agent_ornament(LY.labels_scaled([lab], 1 / LY.PX)[0] if px else lab)
    for item in label_items({'generated': [o], 'manual': []}):
        fragment(D.label_svg(item, frame, load_tokens(repo), zone_namer(repo)))       # and it is XML


NOT_XML = re.compile('[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]')


def _not_xml(v, where=''):
    """['<key>: U+0001'] for each string in a label with a character no SVG can hold."""
    if isinstance(v, str):
        m = NOT_XML.search(v)
        return [f'{where}: U+{ord(m[0]):04X}'] if m else []
    items = v.items() if isinstance(v, dict) else enumerate(v) if isinstance(v, list) else ()
    return [x for k, w in items for x in _not_xml(w, f'{where}.{k}' if where else str(k))]


def unreadable(bundle, repo='.'):
    """After compose crashed: ['<file>: <what is wrong>'] for the first of its inputs that cannot be read on its own."""
    z = lambda n: os.path.join(bundle.zone, n)
    def labels():
        with open(z('labels.json'), encoding='utf-8') as fh:
            bad = label_problems(json.load(fh), bundle, repo, looks=False)
        if bad:
            raise ValueError('; '.join(bad))
        read_labels(z('labels.json'))
    for name, read in (('drawing.svg', lambda: Drawing(z('drawing.svg'), repo)),
                       ('decor.svg', lambda: read_decor(z('decor.svg'), repo, [])), ('labels.json', labels)):
        if os.path.exists(z(name)):
            try:
                read()
            except (Exception, SystemExit) as e:
                return [f'{name}: {type(e).__name__}: {e}']
    return []


def ornaments(bundle, labels, repo='.', write=False, removed=()):
    """The ornament document with the agent's labels in `generated` (replacing earlier mapgen.agent entries).
    An exit label of labels.json (the generated exit's id) replaces the generated one in the document returned, which
    is what is drawn; the passage stubs stay. An exit gets its second line here (mapnumbers.py), and no file keeps it. With `write`, saved as the features stage saves it (bundle copy, and the
    committed file for maps with one). The file keeps the generated exit and not the label that replaces it: exits.json
    and the seeding (`exit_labels`) read the exits from it, and its ids must be unique. An exit in `removed` (removed_labels) stands
    in the file and is not in the document returned."""
    from . import features
    committed = features.ornaments_path(bundle, repo)
    if os.path.exists(committed):
        with open(committed, encoding='utf-8') as fh:
            doc = json.load(fh)
    elif bundle.exists('ornaments.json'):
        doc = bundle.read_json('ornaments.json')
    else:
        from .signs import names
        doc = {'generator': {}, 'generated': [], 'manual': [], 'overrides': {}}
        if not labels and not names(bundle):
            return None
        write = False                    # no ornament file to keep them in: drawn only
    kept = [o for o in doc['generated'] if o.get('source', {}).get('rule') != 'mapgen.agent']
    agent = [agent_ornament(lab) for lab in labels]
    exits = {o['id'] for o in kept if o.get('type') == 'exit'}
    if write:
        stored = kept + [o for o in agent if o['id'] not in exits]
        doc = features.save_ornaments(bundle, bundle.frame(), stored, doc.get('generator', {}).get('client'), repo)
    placed = {o['id'] for o in agent} & exits
    from .signs import names
    agent += [agent_ornament(lab) for lab in LY.labels_scaled(names(bundle), 1 / LY.PX) if lab['id'] not in {o['id'] for o in agent} | set(removed)]
    drawn = [o for o in kept if o['id'] not in placed and o['id'] not in removed] + agent
    return {**doc, 'generated': MN.with_lines(bundle.map, drawn, repo, removed)}


EXIT_KEYS = ('id', 'type', 'anchor', 'label', 'link', 'arrow', 'style', 'comment')


def exit_labels(labels_doc, exits_doc):
    """labels.json (a dict, as read) with an entry for every exit label of exits.json (the sandbox's, sandbox.exits_doc)
    it does not hold yet and no editor removed, by id: `type: exit` with the exit's id, anchor, label, link, arrow and style, and a `note`
    naming its source. Both files in the same units (the sandbox's px). The decorator places them as it places any
    label; compose then draws its entry instead of the generated one. Returns (the document, the ids added)."""
    doc = copy.deepcopy(labels_doc) if isinstance(labels_doc, dict) else {'labels': list(labels_doc or [])}
    have = {lab.get('id') for lab in doc.setdefault('labels', []) + doc.get('removed', [])}
    added = []
    for o in exits_doc.get('exits', []):
        if o.get('type') != 'exit' or o['id'] in have:
            continue
        lab = {k: copy.deepcopy(o[k]) for k in EXIT_KEYS if k in o}
        if o['id'].startswith(MN.EXIT):
            lab.get('label', {}).pop('sub', None)            # compose works out the second line each time
        lab['note'] = f'exits.json: the exit label compose generates ({o.get("source", {}).get("key", o["id"])})'
        doc['labels'].append(lab)
        added.append(o['id'])
    for lab in exits_doc.get('names', []):                   # of the zones that vortices and Maws lead to (signs.py)
        if lab['id'] not in have:
            doc['labels'].append(copy.deepcopy(lab))
            added.append(lab['id'])
    return doc, added


def label_items(doc):
    merged = [merge_patch(o, doc.get('overrides', {}).get(o['id'], {})) for o in doc['generated']] + doc['manual']
    return [o for o in merged if not o.get('hidden') and o['type'] in D.TYPE_CLASS]


# ---- the drawing ----------------------------------------------------------------------------------------------------

class Drawing:
    """drawing.svg in map units (layout.read): the root, the floor per level and, per layer group, its child elements."""

    def __init__(self, path, repo='.'):
        d = SR.read_drawing(path, repo)
        errors = [x for x in d.errors if SR.STAIRS not in x[1]]      # stairs are skipped, as below
        if errors:
            raise SystemExit(f'{path}: not a valid drawing:\n  '
                             + '\n  '.join(m for _, m, _ in errors[:20]))
        self.dropped = _drop_not_drawn(d.root)
        self.floors = {k: shapely.make_valid(g) for k, g in d.floors.items()}
        self.levels = sorted(self.floors) or [0]
        self.rooms = shapely.make_valid(d.interiors)         # rooms and back passages: never shaded
        self.root, self.px = d.root, d.px
        self.tone = TN.given(d.root)                         # the tone points the agent set, what is wrong with them
        self.groups = {g.get('id'): [c for c in g if isinstance(c.tag, str)] for g in self.root
                       if isinstance(g.tag, str) and etree.QName(g).localname == 'g'}

    def lines(self, group):
        """(element, [LineString]) of a group's shapes."""
        out = []
        for el in self.groups.get(group, []):
            for sub in el.iter():
                if isinstance(sub.tag, str) and etree.QName(sub).localname in SR.SHAPES:
                    out.append((sub, SR.lines_of(SR.element_rings(sub, CURVE))))
        return out

    def stencils(self):
        names = set()
        for el in self.root.iter(f'{SVG}use'):
            href = el.get('href') or el.get('{%s}href' % NS['xlink']) or ''
            if href.startswith('#rm-'):
                names.add(href[4:])
        return names


def wall_level(lines, floors, Y=1.0, grown=None):
    """The level whose drawn floor the wall bounds: among the levels whose floor (grown by half a yalm) holds most of
    the wall, the one whose edge is nearest; the lowest level when none holds it. `grown`: the floors so grown, for many walls."""
    pts = [ln.interpolate(t, normalized=True) for ln in lines for t in (0.1, 0.3, 0.5, 0.7, 0.9)]
    if not pts or len(floors) < 2:
        return min(floors) if floors else 0
    grown = grown or {k: g.buffer(0.5 * Y) for k, g in floors.items()}
    holds = [k for k, g in grown.items() if np.mean([g.contains(p) for p in pts]) >= 0.6]
    if not holds:
        return min(floors)
    return min(holds, key=lambda k: (np.mean([floors[k].boundary.distance(p) for p in pts]), k))


def cls_of(el):
    return (el.get('class') or '').split()


# ---- rasters --------------------------------------------------------------------------------------------------------

WORKERS = min(4, os.cpu_count() or 1)       # threads for the parts of a large raster (scipy and shapely let go of the GIL)
BLOCK = 512                                 # px: the side of such a part


def each(fn, items):
    """[fn(item)], the slow ones side by side."""
    items = list(items)
    if len(items) < 2 or WORKERS < 2:
        return [fn(i) for i in items]
    with ThreadPoolExecutor(WORKERS) as pool:
        return list(pool.map(fn, items))


def geom_window(geom, size, pad=2):
    """The slices of a (size, size) raster round a geometry in map units, `pad` pixels wider."""
    k = size / 512.0
    x0, y0, x1, y1 = geom.bounds
    lo = lambda v: min(max(int(math.floor(v * k)) - pad, 0), size)
    hi = lambda v: min(max(int(math.ceil(v * k)) + pad, 0), size)
    return slice(lo(y0), hi(y1)), slice(lo(x0), hi(x1))


def poly_part(geom, size, win=None):
    """(window, mask): poly_mask inside a window only, by default the geometry's own."""
    if geom.is_empty:
        win = win or (slice(0, 0), slice(0, 0))
        return win, np.zeros([w.stop - w.start for w in win], bool)
    own = geom_window(geom, size)
    r0, c0, k = own[0].start, own[1].start, size / 512.0
    img = Image.new('1', (max(own[1].stop - c0, 1), max(own[0].stop - r0, 1)), 0)
    dr = ImageDraw.Draw(img)
    # the widest first: what stands in the hole of another would go with that hole
    for p in sorted(polygons(geom), key=lambda p: -p.envelope.area):
        dr.polygon([(x * k - c0, y * k - r0) for x, y in p.exterior.coords], fill=1)
        for r in p.interiors:
            dr.polygon([(x * k - c0, y * k - r0) for x, y in r.coords], fill=0)
    mask = np.array(img, bool)[:own[0].stop - r0, :own[1].stop - c0]
    if win is None:
        return own, mask
    out = np.zeros([w.stop - w.start for w in win], bool)
    r = slice(max(own[0].start, win[0].start), min(own[0].stop, win[0].stop))
    c = slice(max(own[1].start, win[1].start), min(own[1].stop, win[1].stop))
    if r.start < r.stop and c.start < c.stop:
        out[r.start - win[0].start:r.stop - win[0].start, c.start - win[1].start:c.stop - win[1].start] = \
            mask[r.start - r0:r.stop - r0, c.start - c0:c.stop - c0]
    return win, out


def poly_mask(geom, size):
    """Boolean (size, size) mask of a polygon geometry in map units."""
    return poly_part(geom, size, (slice(0, size), slice(0, size)))[1]


def line_mask(lines, size, width_px=1):
    k = size / 512.0
    img = Image.new('1', (size, size), 0)
    dr = ImageDraw.Draw(img)
    for ln in lines:
        dr.line([(x * k, y * k) for x, y in ln.coords], fill=1, width=width_px)
    return np.array(img, bool)


def mask_polygons(mask, size, at=(0, 0)):
    """The pixels of a mask as polygons in map units (row runs merged). `at`: the row and column its corner has in the
    (size, size) raster."""
    k = 512.0 / size
    rows, cols = np.nonzero(np.diff(np.pad(mask, ((0, 0), (1, 1))).astype(np.int8), axis=1))
    if not rows.size:
        return Polygon()
    r, a, b = rows[::2] + at[0], cols[::2] + at[1], cols[1::2] + at[1]      # each run's row, start and end
    return shapely.union_all(shapely.box(a * k, r * k, b * k, (r + 1) * k))


def png_uri(grey):
    """A PNG of 8-bit greys as a data URI."""
    buf = io.BytesIO()
    Image.fromarray(grey).save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def hex_rgb(c):
    c = c.lstrip('#')
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float)


def colour_of(tokens, value):
    """A palette name or a #rrggbb."""
    return tokens['palette'][value]['value'] if value in tokens['palette'] else value


# ---- tone by height (SPEC 10.1) -------------------------------------------------------------------------------------

UPPER_DH = 2.0          # yalm: a drawn floor's heights this near the floor round it are its own (Heights.under_upper)
UNREACHED_CORE = 3.0    # yalm: floor nobody reaches is a place, not a strip along a wall, where it is twice as wide as this
UNREACHED_PART = 2 / 3  # and it takes its own heights where they cover more than this part of that wide floor
UPPER_RING = 4.0        # yalm: how far round such a patch the floor of its tone region is read
OWN_HEIGHTS = 0.1       # a piece of drawn floor whose level has heights for less than this part of it has none of its own (Heights.joined)


class Heights:
    """The height raster per drawn level, its grid, the map's heights (`lo`, `hi`: the 5th to 95th percentile of all
    levels; `all`: the lowest and highest) and the tone scale, its three `points` (`set_main`; until it is called the
    main floor is the map's top). `most`: a larger raster is read at every second pixel, or fourth, down to this."""

    def __init__(self, folder, levels, bands, most=None):
        self.h, self.most, self.light = {}, most, None      # light: the smooth one of the open (`tone`), for vectors.py
        for k in levels:
            try:
                self.h[k] = self.read(folder, k)
            except FileNotFoundError:
                continue
        self.size = next(iter(self.h.values())).shape[0] if self.h else 512
        vals = np.concatenate([v[np.isfinite(v)] for v in self.h.values()]) if self.h else np.zeros(1)
        vals = vals if vals.size else np.zeros(1)
        self.lo, self.hi = (float(np.percentile(vals, 5)), float(np.percentile(vals, 95)))
        self.all = (float(vals.min()), float(vals.max()))
        self.bands = bands
        self.fit(self.hi)

    def read(self, folder, k):
        h = imgio.read_height(folder, f'heightmap.{k if isinstance(k, str) else f"L{k}"}')[0]
        while self.most and h.shape[0] > self.most and h.shape[0] % 2 == 0:
            h = h[::2, ::2]
        return h.copy() if h.base is not None else h

    def fit(self, median, **how):
        """The tone scale from a main floor's height and tone.fit's `points`, `min_range`, `min_side`."""
        self.median = median
        self.points, self.notes = TN.fit(self.lo, self.hi, median, **how)
        self.main = self.points['main']

    def under_upper(self, folder, drawing, regions, Y):
        """A drawn floor of level k over a data floor of a higher level that the drawing draws no floor of (Ru'Lude
        Gardens' plaza, drawn as one floor over the rooms and passages sunk under it, 2026-12-21): there the level-k
        raster holds the floor below. `regions`: {k: the tone regions of the drawn floor of level k} (tone_regions:
        split by the drawn walls). Each such patch whose own heights lie more than UPPER_DH from the median of its
        region's floor round it (UPPER_RING yalm wide) takes the heights of the data level whose median in it lies
        nearest that median, and within UPPER_DH of it: the plaza keeps
        the plaza's tone, and a street through a gate under a rampart nobody drew keeps the street's. In such a patch another
        level's heights stand in where the chosen one has none, or lies far from the floor round it, and they do not
        (253's ridge, which is on levels 1 and 2). A patch with neither heights of its own nor floor round it to go by has
        those of the lowest level over it (two of 130's islands, which the data has a storey up). Changes self.h;
        returns how many pixels took a higher level's heights."""
        data = dict(self.h)
        for p in glob.glob(os.path.join(glob.escape(folder), 'heightmap.L*.json')):
            m = re.fullmatch(r'heightmap\.L(\d+)\.json', os.path.basename(p))
            if m and int(m.group(1)) not in data:
                try:
                    data[int(m.group(1))] = self.read(folder, int(m.group(1)))
                except FileNotFoundError:
                    continue
        if not self.h or len(data) < 2:
            return 0
        drawn = {k: poly_mask(g, self.size) for k, g in drawing.floors.items() if not g.is_empty}
        ring_px = max(2, int(round(UPPER_RING * Y * self.size / 512)))
        changed = 0
        for k in sorted(self.h):
            upper = [j for j in sorted(data) if j > k and data[j].shape == self.h[k].shape]
            if k not in drawn or not upper:
                continue
            above = np.zeros(self.h[k].shape, bool)
            for j, m in drawn.items():
                if j > k:
                    above |= m
            some = np.zeros(self.h[k].shape, bool)
            for j in upper:
                some |= np.isfinite(data[j])
            under = drawn[k] & ~above & some
            if not under.any():
                continue
            raster = self.h[k].copy()
            for reg in regions.get(k, []):
                win, m = poly_part(reg, self.size)
                if not (m & under[win]).any():
                    continue
                rest = m & ~under[win] & np.isfinite(self.h[k][win])
                own, mine = self.h[k][win], raster[win]
                piece, count = pieces(own, rest, MIN_DROP)
                whole = (count[piece] >= MIN_PATCH * (Y * self.size / 512) ** 2) & ~above[win] & rest
                lab, n = ndimage.label(m & under[win], np.ones((3, 3), bool))
                for i, sl in enumerate(ndimage.find_objects(lab), 1):
                    sl = tuple(slice(max(s.start - ring_px, 0), s.stop + ring_px) for s in sl)
                    part = lab[sl] == i
                    ring = ndimage.binary_dilation(part, iterations=ring_px) & rest[sl]
                    if not ring.any():
                        over = next((data[j][win][sl][part] for j in upper if np.isfinite(data[j][win][sl][part]).any()), None)
                        if over is not None and not np.isfinite(data[k][win][sl][part]).any():
                            mine[sl][part] = over
                            changed += int(part.sum())
                        continue
                    large = ring & whole[sl]             # not the scraps of its own low storey beside it, nor what an upper floor hides (62/1)
                    round_it = own[sl][large if large.any() else ring]
                    ref = float(np.median(round_it))
                    middle = lambda ref: {j: float(np.median(v)) for j in [k] + upper if (v := (data[j][win][sl][part] - ref)[np.isfinite(data[j][win][sl][part])]).size}
                    meds = middle(ref)
                    if min(map(abs, meds.values()), default=0) > UPPER_DH and np.ptp(np.percentile(round_it, (10, 90))) > 4 * UPPER_DH:           # a long strip down a slope: by the floor beside each part of it (5/0)
                        ref = nearest(own[sl], large if large.any() else ring, part)[part]
                        meds = middle(ref)
                    if k in meds and abs(meds[k]) <= UPPER_DH:
                        continue                         # its own heights join its region: a ramp, a step
                    best = min(meds, key=lambda j: (abs(meds[j]), j != k), default=k)
                    if best != k and abs(meds[best]) <= UPPER_DH:
                        sub, take = mine[sl], data[best][win][sl][part]
                        for j in [k] + upper:
                            v = data[j][win][sl][part]
                            take = np.where(~(np.abs(take - ref) <= UPPER_DH) & (np.abs(v - ref) <= UPPER_DH), v, take)
                        sub[part] = take                 # no floor there of any such level: filled from beside
                        changed += int(part.sum())
            self.h[k] = raster
        for k in sorted(set(self.h) & set(drawn)):
            lower = [data[j] for j in sorted(data) if j < k and data[j].shape == self.h[k].shape]
            changed += self.from_lower(k, functools.reduce(lambda a, j: a & ~drawn[j], [j for j in drawn if j > k], drawn[k]), regions.get(k, []), lower, ring_px, Y * self.size / 512)
        return changed

    def from_lower(self, k, shows_, regions, lower, ring_px, yalm):
        """Drawn floor of level k that the data has on a lower level, a part of a court (190/1) or of a hall (178/15), has no height in level k's
        raster: it takes that of the lower level within UPPER_DH of the floor round it, where the middle of it lies within MIN_DROP: else
        it is another floor (122/0) or the way down from this one (143/2);
        not a strip along an edge or a patch under MIN_PATCH. Returns how many pixels."""
        changed = 0
        if lower:
            self.h[k] = self.h[k].copy()
        for reg in regions if lower else ():
            win, m = poly_part(reg, self.size)
            m = m & shows_[win]
            mine = self.h[k][win].copy()
            known = np.isfinite(mine)
            lab, _ = ndimage.label(m & ~known, np.ones((3, 3), bool))
            count = np.bincount(lab.ravel())
            for i, sl in enumerate(ndimage.find_objects(lab), 1):
                if count[i] < MIN_PATCH * yalm ** 2 or not ndimage.binary_erosion(np.pad(lab[sl] == i, 1), iterations=max(int(yalm), 1)).any():
                    continue
                sl = tuple(slice(max(s.start - ring_px, 0), s.stop + ring_px) for s in sl)
                part = lab[sl] == i
                ring = ndimage.binary_dilation(part, iterations=ring_px) & m[sl] & known[sl]
                if not ring.any() or not any(np.isfinite(low[win][sl][part]).any() for low in lower):
                    continue
                lo, hi = np.percentile(mine[sl][ring], (5, 95))
                for low in reversed(lower):
                    v = low[win][sl]
                    there = v[part & np.isfinite(v)]
                    if not there.size or not lo - MIN_DROP <= np.median(there) <= hi + MIN_DROP:
                        continue                         # another floor, or the way down from this one
                    take = part & ~np.isfinite(mine[sl]) & (v >= lo - UPPER_DH) & (v <= hi + UPPER_DH)
                    mine[sl][take] = v[take]
                    changed += int(take.sum())
            self.h[k][win] = np.where(m, mine, self.h[k][win])
        return changed

    def beyond(self, folder, drawing, Y):
        """Drawn floor that nobody reaches from the exits has no height in the level maps: it takes its own from heights.py's map of such
        floor, where a patch is large enough to be a place (UNREACHED_CORE) and that map knows most of it (UNREACHED_PART: heights for a
        piece of a street end in a wedge on it, 257/0). Else it would have the height of the nearest other floor: a plateau's in wedges
        (266/0), a canyon's the same as the ground above it (265/0). A drawn level that the data has none of, as nobody reaches any of it
        (the stands of 206/101), has those heights alone. Changes self.h; returns how many pixels."""
        try:
            own = self.read(folder, 'unreached')
        except FileNotFoundError:                 # none here, or a map whose setup is older
            return 0
        got, yalm = 0, Y * self.size / 512
        for k, floor in drawing.floors.items():
            if floor.is_empty or not self.h or own.shape != (self.size, self.size):
                continue
            win, inside = poly_part(floor, self.size)
            missing, known = inside & ~np.isfinite(self.h[k][win]) if k in self.h else inside, np.isfinite(own[win])
            part, n = ndimage.label(missing, np.ones((3, 3), bool))
            if not n:
                continue
            core = ndimage.distance_transform_edt(np.pad(missing, 1))[1:-1, 1:-1] > UNREACHED_CORE * yalm
            wide, has = (np.bincount(part[core & also], minlength=n + 1) for also in (True, known))
            need = missing & known & ((has > UNREACHED_PART * wide) & (wide > 0))[part]
            if need.any():
                self.h[k] = self.h[k].copy() if k in self.h else np.full_like(own, np.nan)
                self.h[k][win][need] = own[win][need]
                got += int(need.sum())
        return got

    def joined(self, drawing, Y):
        """A piece of drawn floor whose own level has no heights in the data (OWN_HEIGHTS), as the falls of 5/0 and 253/0, too steep to walk
        on, goes on at the height of the floor it joins with no wall between, where more than half of that has heights, near one another (UPPER_DH).
        Else it showed the heights of the level under it, or of the nearest floor on any side, parted along a hard edge. Not one that another
        level has heights for (the walkway of 242/104, in the data a level lower). Changes self.h; returns how many pixels."""
        from . import relief as RL
        share = lambda k, p: self.values(k, p).size / (p.area * (self.size / 512) ** 2)
        bare = [(k, p) for k, floor in drawing.floors.items() for p in polygons(floor) if p.area > MIN_PATCH * Y * Y
                and share(k, p) < OWN_HEIGHTS and all(share(j, p) < 0.5 for j in self.h)] if self.h and len(drawing.floors) > 1 else []
        if not bare:
            return 0
        high, got = RL.surface(drawing, self), 0                 # not of the covered ways, which run on under it
        walls = line_mask([ln for el, lns in drawing.lines('walls') if set(cls_of(el)) & set(RL.WALLS) for ln in lns], RL.GRID)
        free, _ = ndimage.label(poly_mask(shapely.union_all(list(drawing.floors.values())), RL.GRID) & ~walls)
        for _, p in bare:                                        # what one of them has is no height to go by for another
            win, m = poly_part(p, RL.GRID)
            high[win][m] = np.nan
        ring = max(2, int(round(UPPER_RING * Y * RL.GRID / 512)))
        for k, p in bare:
            win = geom_window(p, RL.GRID, ring)
            inside = poly_part(p, RL.GRID, win)[1]
            part, much = np.unique(free[win][inside], return_counts=True)
            on = part[(part > 0) & (much > 0.1 * inside.sum())]          # not the ground past a wall that its edge reaches over a little
            rim = grow(inside, ring) & ~inside & np.isin(free[win], on)
            beside = high[win][rim & np.isfinite(high[win])]         # a few px of a way under it are no floor to go by (28/2)
            if beside.size <= rim.sum() / 2 or (np.abs(beside - np.median(beside)) <= UPPER_DH).mean() <= 0.5:
                continue
            win, m = poly_part(p, self.size)
            self.h[k] = self.h[k].copy() if k in self.h else np.full((self.size, self.size), np.nan, np.float32)
            self.h[k][win][m] = np.median(beside)
            got += int(m.sum())
        return got

    def set_main(self, level, floor, **how):
        """The main floor: the area-weighted median height of the drawn floor of the lowest level (`level`), so the
        stretch of floor with the most area at one height (the streets) keeps the plain floor colour. `how`: as fit."""
        v = self.values(level, floor)
        self.fit(float(np.clip(np.median(v), self.lo, self.hi)) if v.size else self.median, **how)

    def bare(self, drawing, lines, climb, Y):
        """Take out of the heights what stands on the floor and is none: a roof that reaches past the outline of its
        room (239's manors, a pale halo in the tone) and small things that lie loose on it (112's beams, streaks in the
        tone). `lines`: every drawn wall. Returns how many pixels of each: they take the height of
        the floor beside them."""
        k_px = self.size / 512.0
        rooms = shapely.union_all([shapely.make_valid(Polygon(r)) for el in drawing.groups.get('interiors', [])
                                   if el.get('data-sub-area') for r, _ in SR.element_rings(el) if len(r) > 3])
        out = {'roof': 0, 'loose': 0}
        drawn = line_mask(lines, self.size)
        for k, floor in drawing.floors.items():
            if floor.is_empty or k not in self.h:
                continue
            win = geom_window(floor, self.size, int(math.ceil(2 * PROP_WIDE * Y * k_px)))
            h, walls = self.h[k][win].copy(), drawn[win]
            known, inside = np.isfinite(h), poly_part(floor, self.size, win)[1]
            if not rooms.is_empty:
                near = poly_part(rooms.buffer(ROOF_EDGE * Y), self.size, win)[1] & inside
                room = poly_part(rooms.buffer(-TONE_SIMPLIFY * Y), self.size, win)[1]      # to under its outline
                if (near & ~room).any():
                    beside = nearest_side(h, known & ~near, inside & ~room, walls)
                    roof = near & ~room & known & (h > beside + climb)
                    h[roof] = beside[roof]
                    out['roof'] += int(roof.sum())
            loose = loose_things(h, inside, walls, climb, Y * k_px)
            if loose.any():
                h = level_over(h, loose, Y * k_px)
                out['loose'] += int(loose.sum())
            if out['roof'] or out['loose']:
                raster = self.h[k].copy()
                raster[win] = h
                self.h[k] = raster
        return out

    def band(self, v):
        """The tone step: 0 on the main floor, bands-1 steps down to the lowest point and as many up to the highest,
        each side on its own scale; beyond an end, the end's step. A side with no height has no steps."""
        n = self.bands - 1
        d = np.asarray(v, float) - self.main
        down, up = (s if s >= 1e-3 else np.inf for s in self.sides())
        b = np.clip(np.trunc(d / np.where(d < 0, down, up) * n), -n, n).astype(int)
        return b if np.ndim(v) else int(b)

    def edges(self):
        """[(the height at which one tone step goes over to the next, the step under it, the step over it)]."""
        n = self.bands - 1
        down, up = self.sides()
        return [(self.main - down * i / n, -i, 1 - i) for i in range(1, n + 1) if down >= 1e-3] + \
               [(self.main + up * i / n, i - 1, i) for i in range(1, n + 1) if up >= 1e-3]

    def sides(self):
        """How far the lowest and the highest point lie from the main floor, in yalm."""
        return self.main - self.points['lowest'], self.points['highest'] - self.main

    def step(self):
        """The height of one tone step (Heights.band) on the steeper side, in yalm; 0 on a flat map."""
        return min([s for s in self.sides() if s >= 1e-3], default=0.0) / max(self.bands - 1, 1)

    def values(self, level, geom):
        h = self.h.get(level)
        if h is None or geom.is_empty:
            return np.zeros(0)
        win, m = poly_part(geom, self.size)
        return h[win][m & np.isfinite(h[win])]

    def samples(self, level, geom):
        """(heights, (n, 2) map-unit centres) of the finite pixels inside geom."""
        h = self.h.get(level)
        if h is None or geom.is_empty:
            return np.zeros(0), np.zeros((0, 2))
        m = poly_mask(geom, self.size) & np.isfinite(h)
        r, c = np.nonzero(m)
        k = 512.0 / self.size
        return h[r, c], np.stack([(c + 0.5) * k, (r + 0.5) * k], axis=1)

    def at(self, level, x, y):
        h = self.h.get(level)
        if h is None:
            return float('nan')
        k = self.size / 512.0
        c, r = int(x * k), int(y * k)
        return float(h[r, c]) if 0 <= r < self.size and 0 <= c < self.size else float('nan')


def heights_of(bundle, drawing, walls, frame, tokens, most=None):
    """(the Heights compose tones `drawing` by, the pixels under_upper changed), on the scale of the drawing's own tone
    points and the tokens' minimum. `walls`: walls_index; `most`: as for Heights."""
    town = frame['params']['theme_kind'] in ('town', 'dungeon')
    sh, levels = tokens['shading']['height'], drawing.levels
    h = Heights(bundle.zone, levels, sh['bands_town'] if town else sh['bands_field'], most)
    upper_px = h.under_upper(bundle.zone, drawing, {
        k: (tone_regions(g, walls.get(k, []), frame['s']) if town else polygons(g))
        for k, g in drawing.floors.items() if not g.is_empty}, frame['s'])
    h.beyond(bundle.zone, drawing, frame['s'])
    points, bad = drawing.tone
    h.set_main(levels[0], drawing.floors.get(levels[0], Polygon()), points=points,
               min_range=sh.get('min_range', 0), min_side=sh.get('min_side', 0))
    h.joined(drawing, frame['s'])
    h.notes = bad + h.notes
    h.bared = h.bare(drawing, [ln for k in levels for ln in walls.get(k, [])], MIN_DROP, frame['s'])
    return h, upper_px


def luminance(rgb):
    return float(np.dot(rgb, (0.2126, 0.7152, 0.0722)))


def tone_reach(tokens, fills=FILLS[True]):
    """How far toward `low` the deepest step goes (0 to 1): as far as keeps every floor fill, toned, `over_water`
    luminance levels lighter than the lightest water wash over the paper (Bastok Markets' road below the main floor
    came out darker than its river, 2026-12-20). The tone is multiplied at its opacity, so the toned floor's
    luminance falls in a straight line from the fill's own toward the fill times `low`."""
    sh, pal = tokens['shading']['height'], tokens['palette']
    lo, hi = hex_rgb(colour_of(tokens, sh['low'])), hex_rgb(colour_of(tokens, sh['high']))
    op, paper = float(sh['opacity']), hex_rgb(pal['paper']['value'])
    water = max(luminance(paper * (1 - w.get('opacity', 1)) + hex_rgb(w['value']) * w.get('opacity', 1))
                for k, w in pal.items() if k.startswith('water') and k != 'water_line')
    reach = 1.0
    for k in fills:
        f = hex_rgb(pal[k]['value'])
        top = luminance(f * (1 - op + op * hi / 255))
        deep = luminance(f * (1 - op + op * lo / 255))
        if top - deep > 1e-6:
            reach = min(reach, (top - water - sh.get('over_water', 0)) / (top - deep))
    return float(np.clip(reach, 0.0, 1.0))


def tone_colour(tokens, band, bands, fills=FILLS[True], darker=1.0):
    """The multiplied tone of a step (Heights.band): white on the main floor and above, down toward `low` at
    -(bands-1), but no further than tone_reach on these floor fills: the steps up to half of it are as they were, the
    deeper ones spread evenly from there to it, so each stays darker than the one above. `darker`: the share of that
    the look of the map lets it go (shading.height.darker), 0 for none."""
    sh = tokens['shading']['height']
    lo, hi = hex_rgb(colour_of(tokens, sh['low'])), hex_rgb(colour_of(tokens, sh['high']))
    t = max(-band, 0) / (bands - 1) if bands > 1 else 0.0
    reach = tone_reach(tokens, fills)
    knee = reach / 2
    if t > knee:
        t = knee + (t - knee) * (reach - knee) / (1 - knee) if knee < 1 else t
    r, g, b = np.rint(hi + (lo - hi) * t * darker).astype(int)
    return f'#{r:02x}{g:02x}{b:02x}'


def light_grey(band, bands, first):
    """The light mask's grey for a step: black on the main floor and below, white at bands-1. The step above the main floor
    has the share `first` of that (`light_first` in the tokens), and the others lie evenly between."""
    v = int(round(255 * (first + (1 - first) * (band - 1) / (bands - 2) if bands > 2 else 1))) if band > 0 else 0
    return f'#{v:02x}{v:02x}{v:02x}'


def bridges(lines, edge, gap):
    """Short segments joining each wall end to the nearest other wall or the floor edge within `gap`."""
    out, every = [], np.array([*lines, edge], dtype=object)
    tree = shapely.STRtree(every)
    for i, ln in enumerate(lines):
        for end in (Point(ln.coords[0]), Point(ln.coords[-1])):
            others = shapely.union_all(every[[j for j in np.sort(tree.query(end, 'dwithin', gap)) if j != i]])
            if others.is_empty:
                continue
            near = nearest_points(end, others)[1]
            if 1e-6 < end.distance(near) < gap:
                out.append(LineString([end, near]))
    return out


def tone_regions(floor, walls, Y):
    """SPEC 10.1, towns: the drawn floor less the walls (gaps under CLOSE_GAP closed, buffered by WALL_STRIP); its
    connected parts."""
    edge = floor.boundary
    joins = bridges(walls, edge, CLOSE_GAP * Y) if walls else []
    barrier = shapely.union_all(walls + joins).buffer(WALL_STRIP * Y) if walls else Polygon()
    cut = floor.difference(barrier)
    return [p for p in polygons(cut) if p.area > 0.05 * Y * Y]


def level_low_raises(bands, h, mask, small=0, apart=None, low_raise=None):
    """The band raster with low raises and dips taken out. A patch (touching pixels of one band) gets the band of a
    larger patch it touches whose height (median) is within `low_raise` yalm of its own (MIN_DROP when not given), the
    smallest patches first. With such neighbours both above and below, it is part of a climb and stays, and what has
    joined a patch must be within as much of the next one too, so slopes keep their bands. Pixels of `mask` with no
    height count with their nearest neighbour, so walls do not part patches. A patch of fewer than `small` pixels, with all that joined it, joins the
    larger one nearest in height whatever the difference: the steps of a slope add up until they are large enough.
    Patches do not touch across `apart`, the pixels of drawn walls; those pixels take the band of the nearest patch."""
    least = low_raise or MIN_DROP
    solid = mask & np.isfinite(h)
    if apart is not None and (solid & ~apart).any():
        solid &= ~apart
    if not solid.any():
        return bands
    lab, n = np.zeros(h.shape, np.int64), 0
    for b in np.unique(bands[solid]):
        part, k = ndimage.label(solid & (bands == b))
        lab[part > 0] = part[part > 0] + n
        n += k
    med = np.concatenate([[0.0], ndimage.median(h[solid], lab[solid], np.arange(1, n + 1))])   # not the rest's 0s too
    area = np.bincount(lab.ravel(), minlength=n + 1)
    seen = mask if apart is None else mask & ~apart
    near = np.where(seen, nearest(lab, solid, seen), 0)
    pairs = [np.stack([a.ravel(), b.ravel()]) for a, b in ((near[:, 1:], near[:, :-1]), (near[1:], near[:-1]))]
    pairs = np.concatenate([p[:, (p[0] != p[1]) & (p > 0).all(axis=0)] for p in pairs], axis=1)
    touch = {i: set() for i in range(1, n + 1)}
    for i, j in np.unique(pairs, axis=1).T.tolist():
        touch[i].add(j)
        touch[j].add(i)
    total = area.copy()
    into, low, high = np.arange(n + 1), med.copy(), med.copy()           # low, high: of all that joined a patch
    for i in sorted(touch, key=lambda i: (area[i], i)):
        diff = {j: med[j] - med[i] for j in touch[i] if abs(med[j] - med[i]) < least}
        larger = [j for j in diff if (area[j], j) > (area[i], i)
                  and max(high[i] - med[j], med[j] - low[i]) < least]
        climb = diff and min(diff.values()) < 0 < max(diff.values())
        if not larger and total[i] < small:
            diff = {j: med[j] - med[i] for j in touch[i]}
            larger, climb = [j for j in diff if (area[j], j) > (area[i], i)], False
        if larger and not climb:
            j = min(larger, key=lambda j: (abs(diff[j]), j))
            into[i], low[j], high[j] = j, min(low[j], low[i]), max(high[j], high[i])
            total[j] += total[i]
            for o in touch[i]:                   # its neighbours now touch the patch it joined
                touch[o].discard(i)
                if o != j:
                    touch[o].add(j)
                    touch[j].add(o)
            touch[i] = set()
    for i in sorted(range(1, n + 1), key=lambda i: (-area[i], -i)):      # the last joined first: chains end at a root
        into[i] = into[into[i]]
    band_of = np.zeros(n + 1, int)
    band_of[lab[solid]] = bands[solid]
    out = bands.copy()
    out[solid] = band_of[into[lab[solid]]]
    if apart is not None:
        rest = mask & ~solid
        out[rest] = nearest(out, solid, rest)[rest]
    return out


def loose_things(h, inside, walls, climb, yalm):
    """The pixels of `inside` where something small stands more than `climb` over the floor round it: narrower than
    PROP_WIDE, up to PROP_AREA in size, and with no drawn line (`walls`) within 1.5 yalm of it, which would say that the
    height is meant. `yalm`: its pixels."""
    known = np.isfinite(h)
    if not (known & inside).any():
        return np.zeros(h.shape, bool)
    n = int(round(PROP_WIDE * yalm)) | 1
    solid = np.where(known, h, np.float32(1e6))                    # no floor there: not a dip
    up = known & inside & (solid - ndimage.grey_opening(solid, size=(n, n)) > climb)
    part, count = ndimage.label(up, np.ones((3, 3), bool))
    if not count:
        return up
    keep = np.bincount(part.ravel(), minlength=count + 1) <= PROP_AREA * yalm ** 2
    keep[np.unique(part[grow(walls, 1.5 * yalm)])] = False
    keep[0] = False
    return keep[part]


def level_over(h, gone, yalm):
    """The heights with the pixels of `gone`, and the one beside each, filled in evenly from the floor round them."""
    out, spread = h.copy(), max(yalm, 1.0)
    gone = ndimage.binary_dilation(gone, np.ones((3, 3), bool)) & np.isfinite(h)
    part, _ = ndimage.label(gone, np.ones((3, 3), bool))
    pad = int(math.ceil(PROP_WIDE * yalm))
    for i, sl in enumerate(ndimage.find_objects(part), 1):
        sl = tuple(slice(max(s.start - pad, 0), s.stop + pad) for s in sl)
        mine, floor = part[sl] == i, np.isfinite(h[sl]) & ~gone[sl]
        if not floor.any():
            continue
        blur = lambda a: ndimage.gaussian_filter(a.astype(float), spread, truncate=2 * PROP_WIDE)
        weight = blur(floor)
        at = mine & (weight > 1e-12)
        out[sl][at] = (blur(np.where(floor, h[sl], 0)) / np.maximum(weight, 1e-300))[at]
    return out


def cliffs(h, inside, climb):
    """The pixels of `inside` on the high side of a drop of more than `climb` to a neighbour also inside (4-connected):
    the edges of decks and terraces that no wall needs to follow (SPEC 10.1)."""
    out = np.zeros(h.shape, bool)
    for lo, hi in (((slice(None, -1), slice(None)), (slice(1, None), slice(None))),
                   ((slice(None), slice(None, -1)), (slice(None), slice(1, None)))):
        both = inside[lo] & inside[hi]
        d = h[hi] - h[lo]
        out[hi] |= both & (d > climb)
        out[lo] |= both & (d < -climb)
    return out


def sure_cliffs(h, inside, sure, climb, least):
    """`cliffs` of `h`, in which the nearest height stands where one is missing: out there, off `sure`, a jump smaller than
    `least` is no drop but where two filled parts of a slope meet (205/16, 205/17)."""
    return cliffs(h, inside, max(climb, least)) | cliffs(h, inside & sure, climb)


def pieces(h, known, jump):
    """(a number for each pixel of `known`, 0 elsewhere; how many pixels each number has, that of 0 aside): the parts of a floor in which
    no step from one pixel to the next is higher than `jump`."""
    out, n, near = np.zeros(h.shape, int), np.cumsum(known.ravel()).reshape(h.shape) - 1, []
    if not known.any():
        return out, np.zeros(1, int)
    for a, b in ((np.s_[1:], np.s_[:-1]), (np.s_[:, 1:], np.s_[:, :-1])):
        same = known[a] & known[b] & (np.abs(np.where(known[a], h[a], 0) - np.where(known[b], h[b], 0)) <= jump)
        near.append(np.stack([n[a][same], n[b][same]]))
    pairs = np.concatenate(near, axis=1)
    _, part = connected_components(coo_matrix((np.ones(pairs.shape[1], bool), pairs), (known.sum(),) * 2), directed=False)
    out[known] = part + 1
    count = np.bincount(out[known])
    return out, count


def strays(h, known, apart, small, yalm):
    """The pixels of `known` that are not the floor's: pieces of fewer than `small` pixels, or thinner than PROP_WIDE with no drawn line (`apart`)
    toward the floor, that lie over or under the nearest larger piece by more than MIN_DROP and a slope up to there. Pieces end at gaps and where it
    is steeper than people walk. A storey below seen through a shaft (158/1's lift), a root or a rock where the floor has no height (68/3,
    99/5), the foot of a rock along a wall (140/1). Such a piece stood for the floor round it."""
    none, by = np.zeros(h.shape, bool), max(int(round(yalm / 2)), 1)
    steep = np.zeros(h.shape, bool)
    for axis in (0, 1):                                  # over about a yalm
        n = np.arange(h.shape[axis])
        up = np.abs(h.take(n - by, axis, mode='clip') - h.take(n + by, axis, mode='clip'))
        steep |= np.isfinite(up) & (up > STEEP * 2 * by / yalm)
    part, count = pieces(h, known & ~steep, MIN_DROP)
    if len(count) < 2:
        return none
    deep = ndimage.distance_transform_edt(np.pad(part > 0, 1))[1:-1, 1:-1]
    wide = np.zeros(len(count))
    np.maximum.at(wide, part.ravel(), 2 * deep.ravel())
    large = (count >= small) & (wide > PROP_WIDE * yalm)
    large[0] = False
    floor = large[part]
    if not floor.any() or (floor == (part > 0)).all():
        return none
    r, c = np.nonzero((part > 0) & ~floor)
    far, at = ndimage.distance_transform_edt(~floor, return_indices=True)
    far, to, own = far[r, c], at[:, r, c], part[r, c]
    first = np.lexsort((far, own))                       # of each piece the pixel nearest to the floor
    first = first[np.r_[True, np.diff(own[first]) > 0]]
    own, far, to, r, c = own[first], far[first], to[:, first], r[first], c[first]
    off = np.abs(ndimage.median(h, part, own) - h[to[0], to[1]]) > MIN_DROP + STRAY_SLOPE * far / yalm
    thin = (count[own] < small) & (wide[own] <= SCRAP * yalm)
    for i in np.flatnonzero(off & (count[own] >= small) | ~off & thin):
        n = int(far[i]) * 2 + 2                          # a long one behind a line is a walk, a scrap there is the floor of the other side (275/2)
        behind = apart[np.linspace(r[i], to[0, i], n).round().astype(int), np.linspace(c[i], to[1, i], n).round().astype(int)].any()
        off[i] = behind if thin[i] else not behind
    gone = np.zeros(len(count), bool)
    gone[own[off]] = True
    steep = known & (part == 0)
    out = gone[nearest(part, part > 0, steep)] & known
    return out | steep & ndimage.binary_dilation(out, np.ones((3, 3), bool), iterations=2 * by)       # its corners too: one pixel left stood for it all


def long_ones(mask, least):
    """The connected parts of a mask that reach over at least `least` pixels."""
    part, n = ndimage.label(mask, np.ones((3, 3), bool))
    keep = np.zeros(n + 1, bool)
    for i, (r, c) in enumerate(ndimage.find_objects(part), 1):
        keep[i] = math.hypot(r.stop - r.start, c.stop - c.start) >= least
    return keep[part]


def straightened(bands, inside, apart, yalm):
    """The steps with their edges drawn straight over TONE_STRAIGHT: a pixel takes the step that has the most of the floor round it, on its own side of
    `apart`, the drawn walls and the cliffs. So an edge runs across a way from wall to wall, whatever rises along its sides (62/1, 205/17)."""
    steps = np.unique(bands[inside])
    if len(steps) < 2:
        return bands
    k = max(int(round(yalm)), 1)                         # about a yalm for each square of a coarser grid
    rows, cols = (-n % k for n in bands.shape)
    coarse = lambda m: np.pad(m, ((0, rows), (0, cols))).reshape((bands.shape[0] + rows) // k, k, -1, k).sum((1, 3))
    free = inside & ~apart
    n = coarse(free)
    shut = (coarse(apart & inside) > 0) | (n == 0)
    if shut.all():
        return bands
    at = [np.clip((np.arange(m) + 0.5) / k - 0.5, 0, None) for m in bands.shape]
    sure = free & ~np.kron(shut, np.ones((k, k), bool))[:bands.shape[0], :bands.shape[1]]
    out = np.full(bands.shape, steps[0])
    for step in steps[1:]:
        share = evened(coarse(free & (bands >= step)) / np.maximum(n, 1), shut, TONE_STRAIGHT * yalm / k)
        out[ndimage.map_coordinates(share, np.meshgrid(*at, indexing='ij'), order=1, mode='nearest') >= 0.5] = step
    return np.where(inside, nearest_side(out, sure, inside, apart), bands)


def whole_levels(bands, h, inside, edges, apart):
    """The steps with each level that lies just at the height of one of the `edges` between two of them in one step, that of most of it and of
    the floor it goes on as, up to three times as far from the edge (195/16: a hall 1 yalm under the edge keeps the way that leads into it): a
    landing 0.1 yalm under an edge had a ragged nose of the darker tone (274/1). A slope that passes an edge stays as it is. A smaller piece of floor beside the
    level, over or under the edge by no more than that, goes with it (274/2)."""
    out = bands
    for e, under, over in edges:
        free = inside & ~apart
        part, n = ndimage.label(free & (np.abs(h - e) < NEAR_EDGE))
        if not n:
            continue
        round_, k = ndimage.label(free & (np.abs(h - e) < 3 * NEAR_EDGE))
        around = ndimage.find_objects(round_)
        share = np.bincount(round_[bands >= over], minlength=k + 1) / np.maximum(np.bincount(round_.ravel(), minlength=k + 1), 1)
        for i, sl in enumerate(ndimage.find_objects(part), 1):
            mine = part[sl] == i
            v = h[sl][mine]
            lo, hi = np.percentile(v, (25, 75))
            if hi - lo < NEAR_EDGE / 2:              # a slope has them evenly spread, half as far apart as it goes here
                out = out.copy() if out is bands else out
                on = round_[sl][mine][0]
                take, other = (over, under) if share[on] >= .5 else (under, over)
                out[sl][mine & (np.abs(h[sl] - np.median(v)) <= NEAR_EDGE / 2)] = take      # not the foot of a ramp beside it (231/0)
                rest, _ = ndimage.label(free & (out >= over if other == over else out <= under))
                for j in np.setdiff1d(rest[around[on - 1]][round_[around[on - 1]] == on], [0]):          # its highest or lowest part, not a floor or a way of its own (274/2)
                    whole = rest == j
                    if whole.sum() < mine.sum() and (round_[whole] == on).mean() > .9:
                        out[whole] = take
    return out


def level_bands(bands, h, inside, cliff, small, flat):
    """The steps of the levels in a region: its connected parts of one step that cross no cliff, have at least `small`
    pixels and whose heights lie within `flat` (10th to 90th percentile). A slope's steps are not flat; a deck, a
    terrace or a sunken yard is."""
    out = set()
    for b in np.unique(bands[inside]):
        part, n = ndimage.label(inside & (bands == b) & ~cliff)
        if not n:
            continue
        area = np.bincount(part.ravel(), minlength=n + 1)
        for i in np.flatnonzero(area >= small):
            if i == 0:
                continue
            lo, hi = np.percentile(h[part == i], (10, 90))
            if hi - lo <= flat:
                out.add(int(b))
                break
    return out


def nearest(a, known, need=None):
    """The array with the pixels outside `known` taking the value of the nearest one inside it. With `need`, only its
    pixels do and the rest stay as they are."""
    if need is None:
        return a[tuple(ndimage.distance_transform_edt(~known, return_distances=False, return_indices=True))]
    out = a.copy()
    r, c, r1, c1 = nearest_at(known, need & ~known)
    out[r, c] = a[r1, c1]
    return out


def blocks(mask):
    """The slices of the BLOCK-sized parts of a raster that hold a pixel of `mask`."""
    rows, cols = mask.shape
    return [b for b in ((slice(r, min(r + BLOCK, rows)), slice(c, min(c + BLOCK, cols)))
                        for r in range(0, rows, BLOCK) for c in range(0, cols, BLOCK)) if mask[b].any()]


def nearest_at(known, need):
    """(rows, columns, rows, columns): the pixels of `need` and, for each, the nearest one of `known`. A part of the
    raster at a time, each with as much round it as its farthest pixel looks."""
    if not known.any() or not need.any():
        return (np.zeros(0, int),) * 4

    def part(b):
        pad = 16
        while True:
            win = tuple(slice(max(s.start - pad, 0), min(s.stop + pad, n)) for s, n in zip(b, known.shape))
            whole = all(s.start == 0 and s.stop == n for s, n in zip(win, known.shape))
            if whole or known[win].any():
                r, c = np.nonzero(need[b])
                r, c = r + b[0].start - win[0].start, c + b[1].start - win[1].start
                at = ndimage.distance_transform_edt(~known[win], return_distances=False, return_indices=True)[:, r, c]
                if whole or ((at[0] - r) ** 2 + (at[1] - c) ** 2).max() < pad * pad:
                    return (r + win[0].start, c + win[1].start, at[0] + win[0].start, at[1] + win[1].start)
            pad *= 4
    return tuple(np.concatenate(x) for x in zip(*each(part, blocks(need))))


def grow(mask, r):
    """The mask and every pixel within `r` pixels of it. By distance, a part of the raster at a time: a dilation by a
    disc costs its whole area at every pixel, 40 s for 111's shores."""
    out, pad = np.zeros(mask.shape, bool), int(r) + 1

    def part(b):
        win = tuple(slice(max(s.start - pad, 0), min(s.stop + pad, n)) for s, n in zip(b, mask.shape))
        if mask[win].any():
            d = ndimage.distance_transform_edt(~mask[win])
            out[b] = d[tuple(slice(s.start - w.start, s.stop - w.start) for s, w in zip(b, win))] <= r
    each(part, blocks(np.ones(mask.shape, bool)))
    return out


RIM = 8                                      # px an image reaches past what shows of it, so no edge of it shows
SIDE_PX = 2                                  # px from its middle to its edge: a side of a wall, not a sliver beside it
SIDE_DISC = np.hypot(*np.mgrid[1 - SIDE_PX:SIDE_PX, 1 - SIDE_PX:SIDE_PX]) < SIDE_PX   # the pixels nearer than that


def nearest_side(a, known, within, apart):
    """As `nearest`, for the pixels of `within`, but each takes the value of the nearest known one it reaches without
    crossing `apart`, the pixels of drawn walls. A side with no known pixel starts from its own finite values in `a`
    when it is more than a sliver (SIDE_PX across): a sliver between a region's edge and a wall line holds the heights
    of the wall's other side. Anything left is `nearest` again."""
    have = known & ~apart
    if not have.any():
        return nearest(a, known)
    shape = tuple(n + 2 for n in have.shape)                      # a rim of pixels nothing grows into
    rim = lambda m: np.pad(m, 1).ravel()
    have, todo, tried = rim(have), rim(within & ~apart & ~have), np.zeros(shape, bool).ravel()
    own = np.pad(a, 1).ravel()
    out = np.where(have, own, 0)
    steps = (shape[1], -shape[1], 1, -1)
    from_ = np.flatnonzero(have)
    while True:
        while from_.size:                                         # the pixels that got a value last, one pixel on
            new = []
            for d in steps:
                to = from_ + d
                ok = todo[to]
                to = to[ok]
                out[to] = out[from_[ok]]
                todo[to] = False
                new.append(to)
            from_ = np.concatenate(new)
            have[from_] = True
        if not todo.any():
            break
        left = todo.reshape(shape)
        pocket = ndimage.label(left)[0]
        wide = np.unique(pocket[ndimage.binary_erosion(left, SIDE_DISC)])      # a pixel SIDE_PX from its edge
        from_ = np.flatnonzero(np.isin(pocket, wide).ravel() & np.isfinite(own) & ~tried)
        if not from_.size:
            break
        tried[from_] = True
        out[from_] = own[from_]
        have[from_], todo[from_] = True, False
    inner = lambda m: m.reshape(shape)[1:-1, 1:-1]
    return nearest(inner(out), inner(have), within)


def window(mask, pad):
    """The slices of the mask's bounding box grown by `pad` pixels."""
    r, c = np.flatnonzero(mask.any(axis=1)), np.flatnonzero(mask.any(axis=0))
    return slice(max(r[0] - pad, 0), r[-1] + 1 + pad), slice(max(c[0] - pad, 0), c[-1] + 1 + pad)


class Tracer:
    """Traces the part of `region` where a raster is true as a polygon with straight edges: the raster is run on past
    the region's edge before it is simplified, so there it ends on the edge itself. `mask`: the region's pixels, in a
    raster whose corner lies at row and column `at` of the (size, size) one. One tracer serves every step of a region."""

    def __init__(self, mask, region, Y, size, at=(0, 0)):
        pad = int(math.ceil(2 * Y * size / 512))
        self.win = window(mask, pad)
        self.at = tuple(o + w.start for o, w in zip(at, self.win))
        self.region, self.Y, self.size, self.mask = region, Y, size, mask[self.win]
        self.beyond = nearest_at(self.mask, ndimage.binary_dilation(self.mask, iterations=pad) & ~self.mask)

    def trace(self, patch):
        out = patch[self.win] & self.mask
        r, c, r1, c1 = self.beyond
        out[r, c] = out[r1, c1]
        g = mask_polygons(out, self.size, self.at).simplify(TONE_SIMPLIFY * self.Y)
        return shapely.union_all([p for p in polygons(shapely.make_valid(g).intersection(self.region))
                                  if p.area > self.Y * self.Y])


def evened(a, apart, soft):
    """`a`, blurred by `soft` px, but nothing gets across `apart`, the pixels of drawn walls, which take the value
    beside them."""
    a = np.where(apart, 0, a).astype(np.float32)
    free = ~apart
    down, right = free[1:] & free[:-1], free[:, 1:] & free[:, :-1]
    for _ in range(int(math.ceil(soft ** 2 / 0.4))):          # each round spreads by the root of 0.4 px
        v, h = np.where(down, a[1:] - a[:-1], 0) * 0.2, np.where(right, a[:, 1:] - a[:, :-1], 0) * 0.2
        a[:-1] += v
        a[1:] -= v
        a[:, :-1] += h
        a[:, 1:] -= h
    return nearest(a, free) if free.any() else a


def soft_edge(dark, region, bars, soft):
    """[(share of the first step's light, shape)] across the edge between `dark`, the part of a region on or under the main
    floor, and its lighter rest, each to be drawn over the one before: the light comes up evenly over `soft` map units.
    None where the edge runs along `bars`, the drawn walls and the cliffs no wall follows: there it stays clear."""
    if dark.geom_type == 'GeometryCollection':           # it has no boundary; mostly it is empty (245)
        dark = shapely.union_all(polygons(dark))
    if dark.is_empty:
        return []
    free = region.difference(bars)
    edge = dark.boundary.intersection(region.buffer(-0.1)).difference(bars.buffer(0.5))
    edge = shapely.union_all([ln for ln in getattr(edge, 'geoms', [edge]) if ln.geom_type == 'LineString' and ln.length > 0.5])
    if edge.is_empty:
        return []
    out = []
    for side, area in ((1, free.difference(dark)), (-1, free.intersection(dark))):
        for i in range(SOFT_STEPS // 2):                 # from far to near
            far = 1 - 2 * i / SOFT_STEPS
            near = edge.buffer(far * soft / 2).intersection(area)
            near = [p for p in polygons(near) if p.dwithin(edge, 0.1)]      # not what lies behind a wall
            if near:
                out.append((0.5 + side * (far / 2 - 0.5 / SOFT_STEPS), shapely.union_all(near)))
    return out


def tone(drawing, walls_by_level, heights, frame, tokens):
    """SPEC 10.1, 23: (paths, light, info). `paths` darken floor under the main floor (multiplied), `light` is
    the mask that lightens floor over it (grey per step, the same shapes, and `soft_edge` where a slope passes the first). One path per level and step: the lighter
    steps first, each darker one on top of them, and level by level so an upper floor's tone covers the floor under
    it. In the open `light` is one picture with no steps (`lighten`)."""
    Y = frame['s']
    town = frame['params']['theme_kind'] in ('town', 'dungeon')
    bands, size, first = heights.bands, heights.size, tokens['shading']['height']['light_first']
    level_flat = min(LEVEL_FLAT, heights.step() / 3)
    every = [ln for k in drawing.levels for ln in walls_by_level.get(k, [])]      # a ledge may be filed one floor up
    darker = tokens['shading']['height'].get('darker', {}).get(frame['params']['theme_kind'], 1.0)
    soft = tokens['shading']['height']['first_soft_px'] / tokens['units']['px_per_map_unit']
    drawn = shapely.union_all(every).buffer(0.5) if every else Polygon()
    paths, light, info = [], [], {'regions': 0, 'isoband_regions': 0, 'level_regions': 0}
    smooth = None if town else np.full((TONE_GRID, TONE_GRID), np.nan, np.float32)      # in the open: the light, 0 to 1
    for k in drawing.levels:
        floor, raster = drawing.floors.get(k), heights.h.get(k)
        if floor is None or floor.is_empty or raster is None:
            continue
        walls = walls_by_level.get(k, [])
        frm = geom_window(floor, size, int(math.ceil(2 * Y * size / 512)) + 2)       # all the work is in and round the floor
        at, raster = (frm[0].start, frm[1].start), raster[frm]
        known = np.isfinite(raster)
        lines = line_mask(every, size)[frm]
        clear = known                            # heights on and beside a wall are noise: the tone changes on its line
        if lines.any():
            clear = known & ~grow(lines, WALL_CLEAR * Y * size / 512)
        regions, h, hidden = [], np.full(raster.shape, np.nan), np.zeros(raster.shape, bool)
        for j, upper in drawing.floors.items():
            if j > k and town and not upper.is_empty:
                hidden |= poly_part(upper, size, frm)[1]
        raw, mask = np.zeros(raster.shape, int), np.zeros(raster.shape, bool)
        for reg in tone_regions(floor, walls, Y) if town else [floor]:
            v = heights.values(k, reg)
            if not v.size:
                v = heights.values(k, reg.buffer(Y))
            if not v.size:
                continue
            grown = reg.buffer(WALL_STRIP * Y + 0.01).intersection(floor)
            m = poly_part(grown, size, frm)[1]
            win = window(m, 0)
            inside = m[win]
            seen = inside & ~hidden[win]         # floor that an upper one hides lends its height to none that shows (9/2)
            use = next((u for u in (clear[win] & seen, known[win] & seen, clear[win] & inside, known[win] & inside) if u.any()), None)
            apart = lines[win]                   # a tone ends at a drawn wall, also where its region goes on past the end
            if town and use is not None:
                use = use & ~strays(raster[win], use & ~apart, apart, MIN_PATCH * (Y * size / 512) ** 2, Y * size / 512)
            filled = np.full(inside.shape, np.median(v)) if use is None else nearest_side(raster[win], use, inside, apart)
            b = heights.band(float(np.median(v)))
            some = min(int(MIN_PATCH * (Y * size / 512) ** 2), v.size // 100)      # a climb may be a small part of all the floor that hangs together
            lowest, highest = [heights.band(float(t)) for t in np.partition(v, (some, v.size - 1 - some))[[some, v.size - 1 - some]]]
            split = not town or lowest != highest
            h[win][inside] = filled[inside]      # holes and the pixels beside walls: the nearest height in the region
            raw[win][inside] = b
            levels = False
            cliff = None
            if town:
                cliff = sure_cliffs(filled, inside, known[win] | grow(apart, 3 * Y * size / 512), MIN_DROP, heights.step() / 3)
                cliff = long_ones(cliff, CLIFF_LONG * Y * size / 512) | cliffs(filled, inside, heights.step())
            if split or (town and cliff.any()):
                small = MIN_PATCH * (Y * size / 512) ** 2
                if town:                         # else a step's edge follows every bump, and the rise along the walls
                    even = evened(np.nan_to_num(filled), apart | cliff | ~inside, TONE_EVEN * Y * size / 512)
                    filled = np.where(inside, even, filled)
                low = max(heights.step() / 3, MIN_DROP) if town else MIN_DROP    # a mound much lower than a step has none
                steps = heights.band(filled)
                if town:
                    steps = whole_levels(steps, filled, inside, heights.edges(), apart | cliff)
                    steps = straightened(steps, inside, apart | cliff, Y * size / 512)
                steps = level_low_raises(steps, filled, inside, small, apart, low)
                # levels joined by a stair or a ramp with no wall between (and decks over a street, parted from it by
                # a cliff no wall follows) keep their own tone: the region is shaded step by step, as in fields
                levels = town and len(level_bands(steps, filled, inside, cliff, small, level_flat)) > 1
                if split or levels:
                    raw[win][inside] = steps[inside]
            mask |= m
            regions.append((grown, m, b, split or levels, levels, (win, cliff)))
        raw = level_low_raises(raw, h, mask)
        if not town:
            lighten(smooth, heights, floor.difference(drawing.rooms) if k == drawing.levels[0] else floor, h, raw, at, every, tokens['shading']['height']['soft_px'])
        flat, shapes, slopes = [], {}, []
        for grown, m, b, split, levels, (win, cliff) in regions:
            steps = np.unique(raw[m])
            if split:
                b = int(steps.max())             # the whole region in its lightest step, the darker ones on top
                info['isoband_regions'] += 1
                info['level_regions'] += levels
                below = [int(b2) for b2 in steps[steps < b]]
                if below:
                    tracer = Tracer(m, grown, Y, size, at)
                    for b2, g in zip(below, each(lambda b2: tracer.trace(raw <= b2), below)):
                        shapes.setdefault(b2, []).append(g)
                        if town and b > 0 and b2 == max((s for s in below if s <= 0), default=None):       # from no light to some
                            steep = mask_polygons(cliff, size, (at[0] + win[0].start, at[1] + win[1].start)).buffer(0.5) if cliff.any() else Polygon()
                            slopes += soft_edge(g, grown, drawn.union(steep), soft)
            else:
                b = int(np.median(raw[m]))
            shapes.setdefault(b, []).append(grown)
            flat.append((b, grown))
        info['regions'] += len(flat)
        natural = floor_of(drawing, k, 'rm-f-floor_field')
        for b in sorted(shapes, reverse=True):
            g = shapely.union_all(shapes[b])
            if k == drawing.levels[0]:           # a room under an upper floor: the tone there is the upper floor's
                g = g.difference(drawing.rooms)
            if not g.is_empty:
                d = D.poly_d(g)
                part = b < 0 and darker and not natural.is_empty and g.intersection(natural)    # it may go less far there
                if part and part.area > Y * Y:
                    part = shapely.union_all(polygons(part))
                    laid = shapely.union_all(polygons(g.difference(natural)))
                    kinds = [('', laid, False), ('.natural', part, True)]
                else:
                    kinds = [('', g, False)]
                for end, shape, wild in kinds:
                    if not shape.is_empty:
                        fill = tone_colour(tokens, b, bands, FILLS[wild], darker)
                        paths.append(f'<path id="tone.L{k}.b{b}{end}" fill="{fill}" d="{D.poly_d(shape)}"/>')
                light.append(f'<path fill="{light_grey(b, bands, first)}" d="{d}"/>')
        for share, g in slopes:
            g = g.difference(drawing.rooms) if k == drawing.levels[0] else g
            if not g.is_empty:
                light.append(f'<path fill="{light_grey(1, bands, first * share)}" d="{D.poly_d(g)}"/>')
    info['shapes'] = len(paths)
    if not town and np.nanmax(np.where(np.isfinite(smooth), smooth, 0)) > 0:
        on = np.isfinite(smooth)
        win = window(on, 4)
        share = nearest(smooth[win], on[win])
        heights.light = V.Shade(share.astype(np.float32), TONE_GRID, win)
        light = [light_picture(heights.light)]
    return paths, light, info


def light_picture(light):
    """The light of the open (a V.Shade) as the picture in its mask."""
    return f'<image {image_at(light.window, light.size)} href="{png_uri(dithered(light.share, 8))}"/>'


def lighten(smooth, heights, floor, h, bands, at, walls, soft):
    """Writes the light of one level's floor in the open into `smooth`: how far it lies between the main floor and the
    highest point, with no steps; a low raise keeps to the step of the ground round it (`bands`, of the heights `h`,
    whose corner is `at`)."""
    n = heights.bands - 1
    up = heights.sides()[1]
    if up < 1e-3:
        x = np.zeros_like(h)
    else:
        x = np.clip(np.clip((h - heights.main) / up * n, np.maximum(bands, 0), np.minimum(np.maximum(bands + 1, 0), n)), 0, n) / n
    size, g = heights.size, TONE_GRID
    win = geom_window(floor, g, 4)
    rows, cols = (((np.arange(w.start, w.stop) + 0.5) * size / g).astype(int) - a for w, a in zip(win, at))
    ok = lambda i, m: np.clip(i, 0, m - 1)
    part = x[np.ix_(ok(rows, x.shape[0]), ok(cols, x.shape[1]))]
    known = np.isfinite(part)
    if not known.any():
        return
    part = evened(nearest(part, known), line_mask(walls, g)[win], soft * g / 2048)
    on = poly_part(floor, g, win)[1]
    smooth[win] = np.where(on, part, smooth[win])


def floor_of(drawing, k, cls):
    """The floor of level k drawn in the class `cls`."""
    els = [e for el in drawing.groups.get(f'floor-L{k}', []) for e in el.iter()
           if isinstance(e.tag, str) and etree.QName(e).localname in SR.SHAPES and cls in cls_of(e)]
    return shapely.make_valid(shapely.union_all([SR.area_of([r for r in SR.element_rings(e) if r[1]]) for e in els]))


def shows(drawing, cls):
    """The floor of the class `cls` that shows from above: less what floor of another class covers, on its own level (a
    later piece lies on an earlier one) or a higher one."""
    out = Polygon()
    for k in sorted(drawing.levels):
        for el in drawing.groups.get(f'floor-L{k}', []):
            for e in el.iter():
                if isinstance(e.tag, str) and etree.QName(e).localname in SR.SHAPES:
                    area = shapely.make_valid(SR.area_of([r for r in SR.element_rings(e) if r[1]]))
                    out = out.union(area) if cls in cls_of(e) else out.difference(area)
    return shapely.union_all(polygons(out))


def covered_ways(drawing):
    """The covered ways through rock that show from above: floor of the class rm-f-paper, less the floor of the levels over it.
    It is floor like any other but has the land's colour, so no shading lies on it."""
    return shows(drawing, 'rm-f-paper')


def image_at(win, size):
    """The x, y, width and height, in map units, of an image that fills a window of a (size, size) raster."""
    k = 512.0 / size
    (y0, y1), (x0, x1) = ((w.start * k, w.stop * k) for w in win)
    return f'x="{x0:.10g}" y="{y0:.10g}" width="{x1 - x0:.10g}" height="{y1 - y0:.10g}" preserveAspectRatio="none"'


# ---- the document ---------------------------------------------------------------------------------------------------

def skeleton(meta, levels, css, defs, repo):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           f'<svg xmlns="{NS["svg"]}" xmlns:inkscape="{NS["inkscape"]}" xmlns:sodipodi="{NS["sodipodi"]}" '
           f'xmlns:xlink="{NS["xlink"]}" xmlns:rm="{NS["rm"]}" width="2048" height="2048" viewBox="0 0 512 512">',
           '<metadata><rm:mapgen ' + ' '.join(f'{k}={quoteattr(str(v))}' for k, v in meta.items()) + '/></metadata>',
           f'<defs><style id="rm-tokens">{escape(css)}</style>{defs}</defs>']
    for lid, owner in layer_ids(repo):
        out.append(f'<g id="{lid}" inkscape:groupmode="layer" inkscape:label="{lid}"><g id="{lid}.gen">')
        for g in GEN_GROUPS[lid]:
            for name in ([g.format(level=l) for l in levels] if '{level}' in g else [g]):
                out.append(f'<g id="{lid}.gen.{name}"/>')
        out.append('</g>')
        if owner == 'both':
            out.append(f'<g id="{lid}.art" inkscape:groupmode="layer" inkscape:label="{lid}.art"/>')
        out.append('</g>')
    out.append('</svg>')
    return '\n'.join(out) + '\n'


def fragment(text):
    """Elements of an SVG fragment string."""
    root = etree.fromstring(f'<g xmlns="{NS["svg"]}" xmlns:xlink="{NS["xlink"]}" xmlns:rm="{NS["rm"]}">{text}</g>',
                            etree.XMLParser(huge_tree=True))
    return list(root)


def by_id(root, i):
    return next((el for el in root.iter() if isinstance(el.tag, str) and el.get('id') == i), None)


def is_layer(el):
    return el.tag == f'{SVG}g' and el.get(INK + 'groupmode') == 'layer'


def carry_over(new_root, old_root, known):
    """SPEC v1 9.4: copy `.art` subtrees, unknown top-level layers (at their old position), non-rm defs and the
    sodipodi:namedview from the previous SVG. Returns what was copied."""
    copied = {'art': [], 'layers': [], 'defs': [], 'namedview': False}
    new_layers = {el.get('id'): el for el in new_root if is_layer(el)}
    prev_known = None
    for el in old_root:
        if not is_layer(el):
            continue
        lid = el.get('id')
        if lid in known:
            prev_known = lid
            art = el.find(f'svg:g[@id="{lid}.art"]', NS)
            mine = new_layers.get(lid)
            if art is None or mine is None:
                continue
            slot = mine.find(f'svg:g[@id="{lid}.art"]', NS)
            twin = copy.deepcopy(art)
            if slot is not None:
                mine.replace(slot, twin)
            else:
                mine.append(twin)
            copied['art'].append(lid)
        else:
            twin = copy.deepcopy(el)
            if prev_known is not None and prev_known in new_layers:
                new_layers[prev_known].addnext(twin)
            else:
                first = next((c for c in new_root if is_layer(c)), None)
                if first is not None:
                    first.addprevious(twin)
                else:
                    new_root.append(twin)
            new_layers[lid] = twin
            prev_known = lid
            copied['layers'].append(lid)
    old_defs, new_defs = old_root.find('svg:defs', NS), new_root.find('svg:defs', NS)
    if old_defs is not None and new_defs is not None:
        for d in old_defs:
            did = d.get('id') if isinstance(d.tag, str) else None
            if did and not did.startswith('rm-'):
                new_defs.append(copy.deepcopy(d))
                copied['defs'].append(did)
    nv = old_root.find('sodipodi:namedview', NS)
    if nv is not None:
        new_root.insert(1, copy.deepcopy(nv))
        copied['namedview'] = True
    return copied


def hand_work(path, repo='.'):
    """The ids of what the editors drew in a composed map (what `carry_over` would save): filled `.art` groups, layers and
    defs of their own."""
    from . import edge
    root = edge.off(etree.parse(path, etree.XMLParser(huge_tree=True)).getroot())
    known, out = {lid for lid, _ in layer_ids(repo)}, []
    for el in root:
        if is_layer(el) and el.get('id') not in known:
            out.append(el.get('id') or 'a layer with no id')
        elif is_layer(el):
            art = el.find(f'svg:g[@id="{el.get("id")}.art"]', NS)
            out += [art.get('id')] if art is not None and len(art) else []
    defs = root.find('svg:defs', NS)
    return out + [d.get('id') for d in (defs if defs is not None else ()) if isinstance(d.tag, str) and d.get('id')
                  and not d.get('id').startswith('rm-')]


def apply_hidden(root, hidden):
    """The hide hook: generated elements (inside a `.gen` group) whose id is listed get display="none" and
    rm:hidden="1". Returns the listed ids that point at nothing generated."""
    found = set()
    for el in root.iter():
        eid = el.get('id') if isinstance(el.tag, str) else None
        if eid in hidden and any(a.get('id', '').endswith('.gen') for a in el.iterancestors()):
            el.set('display', 'none')
            el.set('{%s}hidden' % NS['rm'], '1')
            found.add(eid)
    return sorted(hidden - found)


def hidden_ids(map_key, repo='.'):
    """The hide hook's ids: `hidden: []` in zones/<zone>/<id>/settings.json."""
    return set(load_settings(map_key, repo).get('hidden', []))


def place_drawing(root, drawing, tokens, walls_by_level, lines):
    """Copy the drawing's groups into their map.svg groups, the walls as `lines` (`drawn_lines`) has them."""
    for k in drawing.levels:
        dest = by_id(root, f'terrain.gen.walkable-L{k}')
        for el in drawing.groups.get(f'floor-L{k}', []):
            dest.append(copy.deepcopy(el))
    for gid, target in GROUP_MAP.items():
        for el in drawing.groups.get(gid, []):
            by_id(root, target).append(copy.deepcopy(el))
    place_slopes(by_id(root, 'steps.gen.slopes'), tokens)
    place_rooms_below(by_id(root, 'walls.gen.interiors'), drawing.floors)
    for k in drawing.levels:
        for el, lns in walls_by_level.get(('all', k), []):
            if el.getparent() is not None and any(a.get('id') == 'walls-hidden' for a in el.iterancestors()):
                continue
            place_wall(root, el, k, [ln for key, ln in lines.items() if key[0] == id(el)], tokens)
    hidden = by_id(root, 'walls.gen.hidden')
    ink = shapely.union_all([ln for _, lns in drawing.lines('walls') for ln in lns]).buffer(0.3) if len(hidden) else Polygon()       # to just inside their strokes
    for el in list(hidden):
        el.set('stroke-opacity', HIDDEN_OPACITY)
        laid = SR.lines_of(SR.element_rings(el, 24))
        if any(ln.is_closed for ln in laid):
            continue
        parts = [p for ln in laid for p in between(ln, ink, tokens['dashes']['solid_px'] / tokens['units']['px_per_map_unit'])]
        if parts:
            redraw(el, D.lines_d(parts), el.get('class'))
        else:
            hidden.remove(el)
    for el in drawing.groups.get('walls-covered', []):       # the line of a natural wall, its middle, can be dashed; its outline cannot
        mine = [ln for key, ln in lines.items() if key[0] == id(el)]
        d = ' '.join('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in (ln.pts if ln.middle is None else ln.middle)) for ln in mine)
        mark = ' data-unreached="1"' if el.get('data-unreached') is not None else ''          # fade_unreached halves it once more
        hidden.append(fragment(f'<path id={quoteattr(el.get("id"))} class={quoteattr(el.get("class"))}{mark} stroke-opacity="{COVERED_OPACITY}" d="{d}"/>')[0])
    ctx = by_id(root, 'terrain.gen.context')
    if len(ctx):                               # the way on past the exits, faint (fills.context); its sides are not
        fills = etree.Element(f'{SVG}g', id='context.fills', opacity=str(tokens['fills'].get('context', {}).get('opacity', 1)))
        fills.extend(list(ctx))
        ctx.append(fills)


def read_decor(path, repo='.', skipped=None):
    """decor.svg's groups as {group: [elements]}, {} when there is none. The groups compose does not draw (`doors`, any
    other) are left out and, given a list, named in `skipped`; so are door symbols, and treads placed in another group
    than `stairs`, each named `<group>: <id>`. A tread in `stairs` is drawn as one, thin and faint (rm-m-stair), also
    where an older decor has it as a step."""
    if not os.path.exists(path):
        return {}
    root = LY.read(path, 'decor').root
    groups = [g for g in root if isinstance(g.tag, str) and etree.QName(g).localname == 'g']
    if skipped is None:
        skipped = []
    skipped += [g.get('id') or 'a group with no id' for g in groups if g.get('id') not in DECOR_MAP
                and any(isinstance(c.tag, str) for c in g)]
    out = {}
    for g in groups:
        if g.get('id') not in DECOR_MAP:
            continue
        keep = []
        for c in (c for c in g if isinstance(c.tag, str)):
            for el in [x for x in c.iter() if isinstance(x.tag, str)]:
                if g.get('id') == 'stairs' and 'rm-m-step' in cls_of(el):
                    el.set('class', ' '.join('rm-m-stair' if x == 'rm-m-step' else x for x in cls_of(el)))
                if _not_drawn(el):
                    skipped.append(f'{g.get("id")}: {el.get("id") or etree.QName(el).localname}')
                    if el is not c:
                        el.getparent().remove(el)
            if not _not_drawn(c):
                keep.append(c)
        out[g.get('id')] = keep
    return out


def _drop_not_drawn(root):
    """Take out of drawing.svg's root what is not the cartographer's or the map does not draw, and name each: a
    `stairs` group (the decorator draws stairs), a stair tread, a door symbol or the stairs stencil. agent-out takes such a drawing and reports them (2026-12-20)."""
    out = []
    for g in [g for g in root if isinstance(g.tag, str) and etree.QName(g).localname == 'g']:
        if g.get('id') == 'stairs':
            if any(isinstance(c.tag, str) for c in g):
                out.append('drawing.svg stairs')
            root.remove(g)
            continue
        if g.get('id') in DRAWING_DROPPED:        # skipped whole, and named so
            continue
        for el in [x for x in g.iter() if isinstance(x.tag, str) and x is not g]:
            href = el.get('href') or el.get('{%s}href' % NS['xlink']) or ''
            if (_not_drawn(el) or href == '#rm-stairs') and el.getparent() is not None:
                out.append(f'drawing.svg {g.get("id")}: {el.get("id") or etree.QName(el).localname}')
                el.getparent().remove(el)
    return out


def _not_drawn(el):
    """A door symbol, or a tread outside the decor's `stairs` (2026-12-19)."""
    if etree.QName(el).localname == 'use' and (el.get('href') or el.get('{%s}href' % NS['xlink'])) == '#rm-door':
        return True
    tread = {'rm-m-step', 'rm-s-step', 'rm-m-stair', 'rm-s-stair'} & set(cls_of(el))
    return bool(tread) and not any(a.get('id') == 'stairs' for a in el.iterancestors())


def stencils_of(decor):
    names = set()
    for els in decor.values():
        for el in els:
            for u in el.iter(f'{SVG}use'):
                href = u.get('href') or u.get('{%s}href' % NS['xlink']) or ''
                if href.startswith('#rm-'):
                    names.add(href[4:])
    return names


def take_live(decor):
    """The decor's things that the addon shows live (`data-live`, style guide L-10), such as a ship at its dock, taken out of `decor`: the
    rest of the map is made as if they were not there, since the addon's map leaves them out. Those with no id get live.<n>."""
    return take_out(decor, lambda e: e.get(LIVE), 'live')


def take_banner(decor):
    """The nation's banner (style guide N-16), taken out in the same way: it is an ornament, as the title is, and the addon draws none."""
    return take_out(decor, is_banner, 'banner')


def is_banner(el):
    return etree.QName(el).localname == 'use' and (el.get('href') or el.get(SR.XLINK) or '').startswith(BANNER)


def take_out(decor, wanted, name):
    """What is `wanted` of the decor, taken out of it. One in a group that was moved stays where it shows. Those with no id get <name>.<n>."""
    out = []
    for els in decor.values():
        for top in list(els):
            for el in [e for e in top.iter(f'{SVG}*') if wanted(e)]:
                if el is top:
                    els.remove(el)
                else:
                    ways = [g.get('transform') for g in (el, *el.iterancestors())][:[el, *el.iterancestors()].index(top) + 1]
                    if any(ways[1:]):
                        el.set('transform', ' '.join(w for w in reversed(ways) if w))
                    el.getparent().remove(el)
                if not el.get('id'):
                    el.set('id', f'{name}.{len(out)}')
                out.append(el)
    return out


def place_live(root, live):
    """Over all that the decorator drew and under the names, in a group of their own."""
    if live:
        etree.SubElement(by_id(root, 'decorations.gen'), f'{SVG}g', id=LIVE_GROUP).extend(live)


def place_banner(root, banner, tokens, dark=()):
    """The banners, each over the glow of a label on plain paper (style guide N-09, N-16), but where the ground is `dark` (`banner_ground`),
    since `halo` lets the paper show there. The glow of a worn one is that of its whole shape, seen through its own mask."""
    if not banner:
        return
    group, t = etree.SubElement(by_id(root, 'ornaments.gen'), f'{SVG}g', id=BANNER_GROUP), tokens['shading']['label_glow']
    glows = banner if t['opacity'] and t['spread_px'] + t['blur_px'] else []
    defs = root.find('svg:defs', NS)
    if glows:
        defs.extend(fragment(label_filter('rm-banner-glow', tokens)))
    for n, u in enumerate(glows):
        whole, wear = whole_banner(root, u)
        whole.set('id', f'glow.{u.get("id")}')
        whole.set('filter', 'url(#rm-banner-glow)')
        light = etree.SubElement(group, f'{SVG}g', opacity=f'{t["opacity"]:g}', style='mix-blend-mode:screen')
        light.append(whole)
        if n < len(dark) and dark[n].any():
            name = f'rm-light.{u.get("id")}'
            defs.extend(fragment(f'<mask id="{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512"><image x="0" y="0" width="512" height="512" '
                                 f'preserveAspectRatio="none" href="{png_uri(np.rint(255 * (1 - dark[n])).astype(np.uint8))}"/></mask>'))
            light[:] = [etree.Element(f'{SVG}g', mask=f'url(#{name})')]
            light[0].append(whole)
        if wear is not None:
            mask = etree.SubElement(defs, f'{SVG}mask', id=f'rm-wear.{u.get("id")}', maskUnits='userSpaceOnUse', x='0', y='0', width='512', height='512')
            mask.append(wear)
            light.set('mask', f'url(#{mask.get("id")})')
    group.extend(banner)


def whole_banner(root, use):
    """(a copy of the <use> of a banner as if it were not worn, one of the mask that wears it or None). The mask of a worn stencil is in
    its symbol, round words and crest alike; each half gets a symbol of its own here."""
    href = (use.get('href') or use.get(SR.XLINK))[1:]
    symbol = by_id(root, href)
    masks = [] if symbol is None else [m for m in symbol.iter(f'{SVG}mask')]

    def copy_of(part, change):
        name = f'{href}.{part}'
        if by_id(root, name) is None:
            other = copy.deepcopy(symbol)
            other.set('id', name)
            change(other)
            symbol.addnext(other)
        out = copy.deepcopy(use)
        for k in ('id', 'data-area'):
            out.attrib.pop(k, None)
        for k in ('href', SR.XLINK):
            if out.get(k):
                out.set(k, f'#{name}')
        return out

    def unworn(s):
        for m in list(s.iter(f'{SVG}mask')):
            m.getparent().remove(m)
        for e in s.iter():
            e.attrib.pop('mask', None)

    def wear(s):
        s[:] = [copy.deepcopy(e) for m in s.iter(f'{SVG}mask') for e in m]
    if not masks:
        out = copy.deepcopy(use)
        out.attrib.pop('id', None)
        return out, None
    return copy_of('whole', unworn), copy_of('wear', wear)


def banner_ground(root, banner, tokens):
    """[how dark the ground is round each banner, 0 on plain paper or lighter to 1, soft in between; 0 away from it], LABEL_GRID px wide.
    A label is on the one or the other (`tinted_labels`); a banner is so large that the sea may end under it."""
    if not banner:
        return []
    k, style = LABEL_GRID / 2048, [copy.deepcopy(e) for e in styles_of(root)]
    tint = ndimage.gaussian_filter(dark_ground(root, tokens).astype(np.float32), BANNER_SOFT * k)
    tint = np.where(tint < 0.02, 0, np.where(tint > 0.98, 1, tint))
    ink = [picture(root, [*style, whole_banner(root, u)[0]], LABEL_GRID)[..., 3] > 127 for u in banner]
    return [np.where(ndimage.distance_transform_edt(~i) <= BANNER_NEAR * k, tint, 0) if i.any() else np.zeros_like(tint) for i in ink]

def place_jumps(root, bundle, tokens, repo):
    """The lines, sacks and keys of the jumps (jumps.py, style guide E-13, E-14), over the decorations and under the names. (How many jumps the
    map shows, what of the file is not drawn.)"""
    jumps, bad = JP.read(os.path.dirname(bundle.zone))        # zones/<zone>/, and the map's own folder in it
    n, text = JP.drawn(jumps, int(os.path.basename(bundle.zone)), tokens)
    if n:
        by_id(root, 'decorations.gen').extend(fragment(text))
        for name in JP.NEEDS.values():
            if f'href="#rm-{name}"' in text and by_id(root, f'rm-{name}') is None:
                root.find('svg:defs', NS).extend(fragment(D.symbol(name, repo)))
    return n, bad


def place_decor(root, decor):
    """The decorator's groups into their map.svg groups (DECOR_MAP). Elements with no id get decor.<group>.<n>."""
    for gid, els in decor.items():
        for n, el in enumerate(els):
            if etree.QName(el).localname in ('desc', 'title'):
                continue
            twin = copy.deepcopy(el)
            if not twin.get('id'):
                twin.set('id', f'decor.{gid}.{n}')
            edge = gid == 'water' and cls_of(el) and all(c.startswith('rm-m-') for c in cls_of(el))
            by_id(root, 'water.gen.edge' if edge else DECOR_MAP[gid]).append(twin)


def fade_tints(decorations, ways):
    """The water the decorator laid on the floor as a tint, among the decorations, fades out with the `ways` past the exits it lies
    on (33/0): the mask of the ways on each such shape."""
    for el in decorations.iter():
        if isinstance(el.tag, str) and etree.QName(el).localname in SR.SHAPES and any(c.startswith('rm-f-water') for c in cls_of(el)) and not el.get('mask'):
            if SR.area_of([r for r in SR.element_rings(el) if r[1]], True).intersection(ways).area > 0:
                el.set('mask', 'url(#rm-way-fade)')


def fade_treads(stairs, ways, floor, near):
    """The treads that lie on the `ways` past the exits fade out with them (245): the mask of the ways on each such shape. Not those
    of a stairwell, a way with the floor along all of its outline (223/0, down through the deck): it leads nowhere past the floor,
    and the mask, which leaves the floor's rim as it is, would take the middle out of each tread."""
    ground = floor.buffer(near)
    out = shapely.union_all([w for w in ways if w.boundary.difference(ground).length > 2 * near]).difference(floor)
    for el, ln in tread_lines({'stairs': list(stairs)}):
        if ln.intersection(out).length > ln.length / 2:
            el.set('mask', 'url(#rm-way-fade)')


def picture(root, parts, size):
    """The elements `parts` of the map `root` alone, drawn `size` px wide, as RGBA."""
    alone = etree.Element(f'{SVG}svg', viewBox='0 0 512 512', nsmap=root.nsmap)
    alone.extend(parts)
    png = subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size)], input=etree.tostring(alone), stdout=subprocess.PIPE, check=True)
    return np.asarray(Image.open(io.BytesIO(png.stdout)).convert('RGBA')).astype(int)


def styles_of(root):
    """The defs and styles of the map `root`, for a picture of a part of it."""
    style = [*root.iterfind('svg:defs', NS), *root.iter(f'{SVG}style')]
    return [e for e in style if not any(a in style for a in e.iterancestors())]


def label_ink(root, texts, size):
    """The pixels the letters of the label `texts` cover on a picture `size` px wide: their rows, columns and the number of the text,
    from 1. Seen with each in a colour of its own."""
    each_one = []
    for n, e in enumerate(texts, 1):
        e = copy.deepcopy(e)
        e.set('style', f'{e.get("style", "")};fill:#{n:06x};fill-opacity:1'.lstrip(';'))
        each_one.append(e)
    names = picture(root, [*map(copy.deepcopy, styles_of(root)), *each_one], size)
    r, c = np.nonzero(names[..., 3] == 255)
    return r, c, names[r, c, 0] * 65536 + names[r, c, 1] * 256 + names[r, c, 2]


def label_shapes(root):
    """The outline round the letters of each label on the map, in map units."""
    texts = [e for e in by_id(root, 'labels.gen').iter(f'{SVG}text')]
    if not texts:
        return []
    r, c, whose = label_ink(root, texts, LABEL_GRID)
    k = 512 / LABEL_GRID
    return [shapely.MultiPoint(np.stack([c[m] + 0.5, r[m] + 0.5], 1) * k).convex_hull.buffer(k) for n in range(1, len(texts) + 1) if (m := whose == n).any()]


def dark_ground(root, tokens):
    """Where the map is darker than the plain paper: water, natural ground, low floor, shadows; not on gold. LABEL_GRID px wide, seen
    in a small picture of what is under the labels, without lines and symbols."""
    style = styles_of(root)
    fills = {f'rm-f-{n}' for n in tokens['halo']['fills']}
    under = [e for e in root.iter(f'{SVG}g') if e.get('id') in ('water.gen', 'terrain.gen', 'shading.gen')]       # in their order
    under += [e for e in by_id(root, 'decorations.gen').iter() if isinstance(e.tag, str)
              and etree.QName(e).localname in SR.SHAPES and fills & set(cls_of(e))]
    ground = picture(root, [copy.deepcopy(e) for e in (*style, by_id(root, 'paper.gen'), *under)], LABEL_GRID)[..., :3]
    paper = np.array([int(colour_of(tokens, 'paper')[k:k + 2], 16) for k in (1, 3, 5)])
    tint = ground @ (0.2126, 0.7152, 0.0722) < luminance(paper) - PAPER_NEAR
    gold = shapely.union_all([SR.area_of([(r, True) for r, _ in SR.element_rings(e)]) for e in by_id(root, 'buildings.gen').iter()
                              if isinstance(e.tag, str) and etree.QName(e).localname in SR.SHAPES and 'rm-f-building' in cls_of(e)])
    return tint & ~poly_mask(gold, LABEL_GRID)


def tinted_labels(root, texts, tokens):
    """Those of the label `texts` that lie mostly on what is darker than the plain paper (`dark_ground`, style guide N-09). Not those
    mostly on paper, on what is lighter (laid floor, roads, high ground) or on gold. The labels are seen in a second small picture,
    each in a colour of its own."""
    tint = dark_ground(root, tokens)
    r, c, whose = label_ink(root, texts, LABEL_GRID * 2)
    size = len(texts) + 1
    ok = whose < size
    on = np.bincount(whose[ok], tint[r[ok] // 2, c[ok] // 2], size) / np.maximum(np.bincount(whose[ok], minlength=size), 1)
    return [e for n, e in enumerate(texts, 1) if on[n] > 0.5]


def label_filter(name, tokens):
    """The filter of the usual glow of labels, in map units."""
    t = tokens['shading']['label_glow']
    return glow_filter(name, t['spread_px'], t['blur_px'], colour_of(tokens, t['colour']), tokens)


def glow_filter(name, spread, blur, colour, tokens):
    """What it is put on, `spread` px wider, blurred by `blur` px and in one colour."""
    k = tokens['units']['px_per_map_unit']
    return (f'<filter id="{name}" filterUnits="userSpaceOnUse" x="0" y="0" width="512" height="512" color-interpolation-filters="sRGB">'
            + (f'<feMorphology in="SourceAlpha" operator="dilate" radius="{spread / k:g}"/>' if spread else '<feOffset in="SourceAlpha"/>')
            + '<feComponentTransfer><feFuncA type="linear" slope="3"/></feComponentTransfer>'       # a faint label glows as well
            + (f'<feGaussianBlur stdDeviation="{blur / 2 / k:g}" result="b"/>' if blur else '<feOffset result="b"/>')
            + f'<feFlood flood-color="{colour}"/><feComposite in2="b" operator="in"/></filter>')


def glow_labels(root, tokens, tinted=(), glows={}):
    """The soft glow round every label but the `tinted` ones, on darker ground, round which paper shows instead (style guide N-09, `halo`):
    the texts go into `labels.text`, the tinted ones into `labels.on-tint`, over the leaders, and a copy of the first,
    spread, blurred and in the paper's colour, lightens what lies under them. `glows` ({id: glow}, glow.py): each other glow has a group
    and a filter of its own. One of its own colour covers what is under it, on darker ground too, under `labels.on-tint.<n>`."""
    t, k, gen, base = tokens['shading']['label_glow'], tokens['units']['px_per_map_unit'], by_id(root, 'labels.gen'), G.usual(tokens)
    texts = [e for e in gen if isinstance(e.tag, str) and etree.QName(e).localname == 'text' and e not in tinted]
    of = lambda e: G.text(got) if 'share' not in (got := glows.get(e.get('id'), {})) else f'share:{got["share"]:g};{G.text(got)}'
    groups, look = {('text', ''): []}, {}
    for where, some in (('on-tint', tinted), ('text', texts)):
        for e in some:
            glow = glows.get(e.get('id'), {})
            key = where, of(e) if where == 'text' or 'colour' in glow else ''        # without a colour `halo` has seen to it
            groups.setdefault(key, []).append(e)
            look[key] = glow
    names = {key: f'labels.{{}}.{n}' if key[1] else 'labels.{}' for n, key in enumerate(key for key in groups if key != ('on-tint', '')) if groups[key]}

    def glow_of(key, name):
        """The filter and the <use> of a group, for the definitions and the layer."""
        if key[1]:
            full = G.full(base['paper' if key[0] == 'on-tint' else 'label'], look[key])
            spread, blur = G.spread_blur(full)
            opacity, own = full['strength'], look[key].get('colour')
        else:
            spread, blur, opacity, own = t['spread_px'], t['blur_px'], t['opacity'], None
        if not opacity or not spread + blur:
            return
        filt = 'rm-label-' + name.format('glow').partition('.')[2] + (G.OWN if own else '')
        root.find('svg:defs', NS).extend(fragment(glow_filter(filt, 0 if key[1] else spread, blur, own or colour_of(tokens, t['colour']), tokens)))
        texts = name.format(key[0])
        # one of its own may be wide and hard: a line round the letters is round at the corners, feMorphology is not
        grown = f'stroke="#000" stroke-width="{2 * spread / k:g}" stroke-linejoin="round" ' if spread and key[1] else ''
        gen.extend(fragment(f'<use id="{name.format("glow")}" xlink:href="#{texts}" href="#{texts}" {grown}filter="url(#{filt})" '
                            f'opacity="{opacity:g}"' + ('' if own else ' style="mix-blend-mode:screen"') + '/>'))

    for where in ('on-tint', 'text'):             # every glow is under every text of its ground
        here = [key for key in groups if key[0] == where and groups[key]]
        for key in here:
            if key in names:
                glow_of(key, names[key])
        for key in here:
            etree.SubElement(gen, f'{SVG}g', id=names.get(key, 'labels.{}').format(where)).extend(groups[key])


def symbols_with(root, stencils):
    """The <use>s of these stencils on the map."""
    names = {f'#rm-{n}' for n in stencils}
    return [u for gid in ('decorations.gen', 'buildings.gen') for u in by_id(root, gid).iter(f'{SVG}use')
            if (u.get('href') or u.get(SR.XLINK)) in names]


def settle_glows(root, tokens, kinds):
    """Every symbol whose glow is not the usual one gets all of it in `data-glow`: its own values over those of its kind (glow.py), so
    that the map alone says how each is drawn."""
    for u in symbols_with(root, (*tokens['halo']['stencils'], *G.ARROWS)):
        glow = G.merged(kinds.get(G.kind_of_stencil((u.get('href') or u.get(SR.XLINK))[4:])), G.parse(u.get(G.ATTR)))
        if glow:
            u.set(G.ATTR, G.text(glow))
        else:
            u.attrib.pop(G.ATTR, None)


def halo(root, tokens, labels=(), hidden=(), addon=True, glows={}, banners=(), dark=()):
    """The paper round the symbols (style guide L-06) and round `labels`, those on a tint (N-09): a mask, soft at its edge,
    that takes half of the floor, the water, the tones and shadows on them and the decorator's fills round every symbol
    in `halo.stencils`, and no line. Round what is `hidden` there is none. A symbol with a `data-glow` (settle_glows) and a label in
    `glows` ({id: glow}, glow.py) have a width, softness and strength of their own; one with a colour of its own has that round it
    instead (`coloured`). Round the nation's `banners` it is as round such a label where the ground is `dark`, and as worn as they are. (How many symbols; with `addon` {mask: vectors.Shade} of the paper round them alone, `rm-halo`, and of
    each colour.)"""
    t, base = tokens['halo'], G.usual(tokens)['paper']
    uses = [u for u in symbols_with(root, t['stencils']) if u.get('id') not in hidden]
    usual, around, own = (t['spread_px'], t['blur_px'], t['strength']), {}, {}

    def ways(glow):
        full = G.full(base, glow)
        return (*G.spread_blur(full), full['strength']) if glow else usual
    for u in uses:
        glow = G.parse(u.get(G.ATTR))
        (own.setdefault((ways(glow), glow['colour'], _home(u)[0]), []) if 'colour' in glow else around.setdefault(ways(glow), ([], []))[0]).append(u)
    for e in labels:
        glow = glows.get(e.get('id'), {})
        if e.get('id') in hidden or 'colour' in glow:
            continue
        e = copy.deepcopy(e)
        e.set('style', f'{e.get("style", "")};fill-opacity:1'.lstrip(';'))             # a faint label as well
        around.setdefault(ways(glow), ([], []))[1].append(e)
    around = {k: v for k, v in around.items() if k[2] and k[0] + k[1]}
    own = {k: v for k, v in own.items() if k[0][2] and k[0][0] + k[0][1]}

    def paper(shapes, spread=None, blur=0, strength=1):
        """How much of what lies under the paper round `shapes` it takes, 0 to 1."""
        alone = etree.Element(f'{SVG}svg', viewBox='0 0 512 512', nsmap=root.nsmap)
        for e in (*root.iter(f'{SVG}style'), *root.iter(f'{SVG}symbol'), *shapes):
            alone.append(copy.deepcopy(e))
        png = subprocess.run(['rsvg-convert', '-w', str(HALO_GRID), '-h', str(HALO_GRID)], input=etree.tostring(alone), stdout=subprocess.PIPE, check=True)
        seen = np.asarray(Image.open(io.BytesIO(png.stdout)).convert('RGBA'))
        if spread is None:                        # of a mask: how much it leaves
            return seen[..., 0] / 255 * (seen[..., 3] / 255)
        ink = seen[..., 3] > 100
        px = HALO_GRID / 2048
        wide = ndimage.distance_transform_edt(~ink) <= spread * px
        return strength * ndimage.gaussian_filter(wide.astype(np.float32), blur / 2 * px)

    shades = coloured(root, {k: paper(some, *k[0]) for k, some in own.items()}, own) if own else {}
    if not around and not banners:
        return len(uses), shades if addon else {}
    most = lambda shares: functools.reduce(np.maximum, shares)
    pairs = [(*whole_banner(root, u), d) for u, d in zip(banners, dark)]
    taken = most([*(paper([*some, *names], *way) for way, (some, names) in around.items()),
                  *(paper([whole], *usual) * (1 if wear is None else paper([wear])) * ndimage.zoom(d, HALO_GRID / LABEL_GRID, order=1, grid_mode=True, mode='nearest')
                    for whole, wear, d in pairs)])
    if addon and any(some for some, _ in around.values()):
        alone = most([paper(some, *way) for way, (some, _) in around.items() if some]) if pairs or any(names for _, names in around.values()) else taken
        shades['rm-halo'] = V.Shade(1 - alone, HALO_GRID)
    grey = np.rint(255 * (1 - taken)).astype(np.uint8)
    # a picture, as the other masks: an SVG filter would run again for every group the mask lies on
    root.find('svg:defs', NS).extend(fragment('<mask id="rm-halo" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
                                              f'<image x="0" y="0" width="512" height="512" preserveAspectRatio="none" href="{png_uri(grey)}"/></mask>'))
    groups = [g for gid in ('terrain.gen', 'shading.gen') for g in by_id(root, gid) if g.get('id') != 'terrain.gen.context']
    groups += [by_id(root, 'water.gen.fill'), *root.iterfind('.//svg:g[@id="context.fills"]', NS)]
    for g in groups:
        if len(g) and g.get('mask'):              # it fades already: the two masks one inside the other
            inner = etree.Element(f'{SVG}g', id='halo.' + g.get('id').partition('.')[0])
            inner.extend(list(g))
            g.append(inner)
            g = inner
        if len(g):
            g.set('mask', 'url(#rm-halo)')
    fills = {f'rm-f-{n}' for n in t['fills']}
    for e in [e for e in by_id(root, 'decorations.gen.decor').iter() if isinstance(e.tag, str)
              and etree.QName(e).localname in SR.SHAPES and fills & set(cls_of(e))]:
        lines = [c for c in cls_of(e) if c not in fills]
        if any(c.startswith('rm-m-') for c in lines):            # its line stays whole: a shape of its own
            line = copy.deepcopy(e)
            line.set('class', ' '.join(lines))
            line.attrib.pop('fill', None)
            if e.get('id'):
                e.set('id', e.get('id') + '.fill')
            e.set('class', ' '.join(c for c in cls_of(e) if c in fills))
            e.addnext(line)
        e.set('mask', 'url(#rm-halo)')
    return len(uses), shades if addon else {}


def _home(u):
    """The group of the layer that a symbol is in, and the piece of that group: itself, or what it is part of."""
    piece = u
    while '.gen' not in (piece.getparent().get('id') or ''):
        piece = piece.getparent()
    return piece.getparent(), piece


def coloured(root, shares, symbols):
    """A glow of its own colour round symbols, over all that lies under them, lines too: a sheet of the colour in the group that they are
    in, with the glow as its mask. All sheets of a group are under the first symbol of it that has one, so none lies over another of these.
    `shares` {(way, colour, group): how strong it is, 0 to 1}, `symbols` {the same: [<use>]}. {the mask's id: vectors.Shade}."""
    out, pieces = {}, {}
    for (_, _, group), some in symbols.items():
        pieces.setdefault(group, set()).update(_home(u)[1] for u in some)
    first = {group: next(e for e in group if e in some) for group, some in pieces.items()}
    for n, (key, share) in enumerate(shares.items(), 1):
        mask, (_, colour, group) = f'rm-glow.{n}', key
        root.find('svg:defs', NS).extend(fragment(f'<mask id="{mask}" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
                                                  f'<image x="0" y="0" width="512" height="512" preserveAspectRatio="none" href="{png_uri(np.rint(255 * share).astype(np.uint8))}"/></mask>'))
        out[mask] = V.Shade(share, HALO_GRID)
        first[group].addprevious(fragment(f'<rect id="glow.{n}{G.OWN}" x="0" y="0" width="512" height="512" fill="{colour}" mask="url(#{mask})"/>')[0])
    return out


def own_rings(g, glow, colour):
    """The strokes of the glow round a red arrow anew, for a full `glow`. In a `colour` of its own it covers what is under it, where the
    usual one only lightens."""
    d = g[0].get('d')
    g[:] = fragment(''.join(f'<path stroke-width="{w:.4g}" stroke-opacity="{o:.3g}" d="{d}"/>' for w, o in red_arrows.rings({**glow, 'softness': min(glow['softness'], 1)})))
    if colour:
        g.set('class', LIGHT_BORDER)
        g.set('stroke', colour)
        g.attrib.pop('style', None)


def light_under(root, tokens, hidden=()):
    """The light border of the red arrows lightens the ground and no line (style guide L-06, E-09): it leaves their
    symbols and goes into `steps.gen.light`, over floor, water and shades and under every line; the red stays where it
    is. What is `hidden` has none. How many."""
    defs, uses = root.find('svg:defs', NS), []

    def name_of(use, light, own):
        """The symbol of the glow round one arrow: `light`, or one of its own for a `data-glow` (settle_glows)."""
        glow = G.parse(use.get(G.ATTR))
        if glow and G.text(glow) not in own:
            other = copy.deepcopy(light)
            other.set('id', f'{light.get("id")}.{len(own) + 1}{G.OWN if "colour" in glow else ""}')
            for g in other:
                own_rings(g, G.full(G.usual(tokens)['arrow'], glow), glow.get('colour'))
            light.addnext(other)
            own[G.text(glow)] = other.get('id')
        return own[G.text(glow)] if glow else light.get('id')
    for symbol in defs.findall('svg:symbol', NS):
        if not any(LIGHT_BORDER in cls_of(g) for g in symbol):
            continue
        light = copy.deepcopy(symbol)
        light.set('id', symbol.get('id') + '.light')
        for own, out in ((symbol, True), (light, False)):
            for g in [g for g in own if (LIGHT_BORDER in cls_of(g)) == out]:
                own.remove(g)
        symbol.addnext(light)
        own = {}
        uses += [(u, name_of(u, light, own)) for u in symbols_with(root, [symbol.get('id')[3:]])
                 if not any(a.get('id') in hidden for a in (u, *u.iterancestors()))]
    if not uses:
        return 0
    group = etree.Element(f'{SVG}g', id='steps.gen.light')
    steps = by_id(root, 'steps.gen')
    steps.insert(int(len(steps) > 0 and steps[0].get('id') == 'steps.gen.ways'), group)
    for use, name in uses:
        own = {k: v for k, v in use.attrib.items() if k in ('x', 'y', 'width', 'height', 'transform', 'opacity')}
        new = etree.Element(use.tag, own, href=f'#{name}')
        for a in use.iterancestors():             # the groups round it, as far as they change its place or strength
            if marks := {k: v for k, v in a.attrib.items() if k in ('transform', 'opacity')}:
                around = etree.Element(a.tag, marks)
                around.append(new)
                new = around
        group.append(new)
    return len(uses)


def fade_unreached(root, tokens):
    """The lines round what nobody can reach (`data-unreached` on a piece or a shape), at `unreached.opacity` of their
    own (style guide F-03, S-02). The floor inside keeps its colour. How many."""
    share, n = tokens['unreached']['opacity'], 0
    for el in [e for e in root.iter() if isinstance(e.tag, str) and e.get('data-unreached') is not None]:
        if any(a.get('data-unreached') is not None for a in el.iterancestors()):
            continue
        n += 1
        for sub in [e for e in el.iter() if isinstance(e.tag, str) and etree.QName(e).localname in (*SR.SHAPES, 'use')]:
            fills = {c for c in cls_of(sub) if c.startswith('rm-f-')} - {'rm-f-ink', 'rm-f-ink_deco'}
            lines = any(c.startswith('rm-m-') for c in cls_of(sub))
            if not fills:
                sub.set('opacity', f'{share:g}')
            elif lines:                               # a fill with an outline: only the outline steps back
                own = next((tokens['strokes'][c[5:]].get('opacity', 1) for c in cls_of(sub) if c[5:] in tokens['strokes']), 1)
                sub.set('style', f'stroke-opacity:{own * share:g}')
    return n


def fade_landings(root, tokens):
    """The shore where people walk into the water, `data-landing` on its line, at `landing.opacity` of a wall's ink (style
    guide S-04), so that the crossing does not look shut. What nobody can reach stays as `fade_unreached` left it. How many."""
    lines = [e for e in root.iter() if isinstance(e.tag, str) and e.get('data-landing') is not None and e.get('data-unreached') is None]
    for el in lines:
        el.set('opacity', f"{tokens['landing']['opacity']:g}")
    return len(lines)


def roads_of(elements, field):
    """The roads among the decorator's decorations: every rm-f-road shape, in the open an rm-f-floor_built one too."""
    return [e for top in elements for e in top.iter() if isinstance(e.tag, str)
            and etree.QName(e).localname in SR.SHAPES and {'rm-f-road', 'rm-f-floor_built' if field else ''} & set(cls_of(e))]


def place_roads(root, tokens, field):
    """Roads (style guide L-05): every rm-f-road shape among the decorator's decorations, in the open an rm-f-floor_built
    one too (their class until 2026-12-23), moved under the height tone, so that it gets lighter with the ground, and
    with a soft edge. Each gets a filter of its own, as large as the shape and its blur, in the defs."""
    blur = tokens['road']['edge_blur_px'] / 2 / tokens['units']['px_per_map_unit']
    defs = root.find('svg:defs', NS)
    roads = roads_of([by_id(root, 'decorations.gen.decor')], field)
    for e in roads:
        e.set('class', 'rm-f-road')
        by_id(root, 'terrain.gen.roads').append(e)
    for n, e in enumerate(roads if blur else ()):
        pts = np.concatenate([np.asarray(r, float) for r, _ in SR.element_rings(e)] or [np.zeros((1, 2))])
        (x0, y0), (x1, y1), pad = pts.min(axis=0), pts.max(axis=0), 3 * blur
        defs.extend(fragment(f'<filter id="rm-road-{n}" filterUnits="userSpaceOnUse" x="{x0 - pad:.2f}" y="{y0 - pad:.2f}" '
                             f'width="{x1 - x0 + 2 * pad:.2f}" height="{y1 - y0 + 2 * pad:.2f}">'
                             f'<feGaussianBlur stdDeviation="{blur:.4g}"/></filter>'))
        e.set('filter', f'url(#rm-road-{n})')
    return len(roads)


def strokes_of(elements, no_shore=NO_SHORE):
    """The lines a list of elements draws that may bound something: its shapes of a stroke class (rm-m-...)."""
    return [ln for el in elements for sub in el.iter() if isinstance(sub.tag, str)
            and etree.QName(sub).localname in SR.SHAPES and any(c.startswith('rm-m-') and c not in no_shore for c in cls_of(sub))
            for ln in SR.lines_of(SR.element_rings(sub))]


def water_of(decor):
    """All the decorator's water as one shape."""
    shapes = [SR.area_of([r for r in SR.element_rings(sub) if r[1]], True) for el in decor.get('water', [])
              for sub in el.iter() if isinstance(sub.tag, str) and etree.QName(sub).localname in SR.SHAPES]
    return shapely.union_all(shapes) if shapes else Polygon()


def seas(water):
    """The pieces of water that reach the square edge of the map: open sea."""
    return [p for p in polygons(water) if min(p.bounds[0], p.bounds[1], 512 - p.bounds[2], 512 - p.bounds[3]) <= SEA_RIM]


def open_sea(water):
    """The pieces of water that reach the outer line of the grid: open sea, whose shore is a coast (style guide S-04);
    with them the large ones that only a bridge parts from it."""
    lo, hi = 16 + COAST_RIM, 496 - COAST_RIM
    reaches = lambda p: min(p.bounds[:2]) <= lo or max(p.bounds[2:]) >= hi
    sea = [p for p in polygons(water) if reaches(p)]
    rest = [p for p in polygons(water) if not reaches(p) and p.area >= SEA_PART]
    while sea and (more := [p for p in rest if any(p.distance(s) <= 2 * SEA_GAP for s in sea)]):
        sea += more
        rest = [p for p in rest if not any(p is m for m in more)]
    return sea


def put_after(tops, el, new):
    """`new` right after `el`, which is one of the elements `tops` of a group or inside one."""
    at = next((i for i, top in enumerate(tops) if top is el), None)
    if at is None:
        el.addnext(new)
    else:
        tops.insert(at + 1, new)


def draw_coast(drawing, decor):
    """The coast, every line between land and sea, also where nobody can walk, is a natural wall (its `banks` a built one), whoever drew it
    and as what (style guide S-04): a line of water's edge or decoration that runs mostly along water that reaches the outer
    line of the grid becomes one, in `drawing` and `decor` themselves; round an islet with a fill, a line of its own over
    it. No coast: where that water is cut off at the grid's outer line, the edges of ponds and rivers inside the map,
    landmarks and stencils. [(element, its lines)] of those the decorator drew."""
    lo, hi = 16 + COAST_RIM, 496 - COAST_RIM
    wide = open_sea(water_of(decor))
    near = shapely.union_all([p.boundary for p in wide]).intersection(box(lo, lo, hi, hi)).buffer(SHORE_NEAR) if wide else Polygon()
    if near.is_empty:
        return []
    along = lambda lns: sum(ln.intersection(near).length for ln in lns) > 0.5 * sum(ln.length for ln in lns)
    for el, lns in drawing.lines('walls'):
        if 'rm-m-water_edge' in cls_of(el) and along(lns):
            el.set('class', 'rm-m-wall')
    out = []
    for gid in ('water', 'decorations'):
        tops = decor.get(gid, [])
        for el in [sub for top in tops for sub in top.iter()]:
            if not isinstance(el.tag, str) or etree.QName(el).localname not in SR.SHAPES:
                continue
            fills = [c for c in cls_of(el) if c.startswith('rm-f-')]
            if {c for c in cls_of(el) if c not in fills} not in ({'rm-m-water_edge'}, {'rm-m-decoration'}) or any('water' in c for c in fills):
                continue
            lns = SR.lines_of(SR.element_rings(el))
            if not along(lns):
                continue
            if fills:
                line = copy.deepcopy(el)
                line.tail = None
                line.set('id', f'{el.get("id") or "islet"}.coast')
                el.set('class', ' '.join(fills))
                put_after(tops, el, line)
                el = line
            el.set('class', 'rm-m-wall')
            out.append((el, lns))
    return out


def land_edges(decor, floor, drawing, coast):
    """The outline of the land where no water lies at it, a cliff say, that the decorator drew as `decoration` lines (236):
    a natural wall like the coast (style guide S-04). A line is one when the open outside lies along most of it on one
    side, land shut in by it, the floor, the water and the other lines on its other side, and it is no closed shape.
    So a line that parts two pieces of land is none, nor is one that stands alone. [(element, its lines)]."""
    lines = []
    for top in decor.get('decorations', []):
        for el in top.iter():
            if isinstance(el.tag, str) and etree.QName(el).localname in SR.SHAPES and cls_of(el) == ['rm-m-decoration'] \
                    and not any(a.get('transform') for a in (el, *el.iterancestors())):
                lns = SR.lines_of(SR.element_rings(el))
                if lns and not any(ln.is_closed for ln in lns):
                    lines.append((el, lns))
    if not lines:
        return []
    ink = [ln for _, lns in lines + coast + drawing.lines('walls') for ln in lns]
    solid = shapely.union_all([floor, water_of(decor), *(ln.buffer(LAND_NEAR / 2) for ln in ink)])
    outside = shapely.union_all([p for p in polygons(box(-64, -64, 576, 576).difference(solid)) if p.bounds[0] <= -64])
    inside = shapely.union_all([Polygon(r) for p in polygons(solid) for r in p.interiors])
    out = []
    for el, lns in lines:
        long = sum(ln.length for ln in lns)
        by = [sum(ln.intersection(g.buffer(LAND_NEAR)).length for ln in lns) / long for g in (outside, inside)]
        if min(by) > 0.6:
            el.set('class', 'rm-m-wall')
            out.append((el, lns))
    return out


def tread_lines(decor):
    """[(element, LineString)] of the decor's stairs, one for each tread."""
    return [(el, ln) for top in decor.get('stairs', []) for el in top.iter() if isinstance(el.tag, str)
            and etree.QName(el).localname in SR.SHAPES for ln in SR.lines_of(SR.element_rings(el))
            if not ln.is_closed and not any(a.get('transform') for a in (el, *el.iterancestors()))]


def neighbours(a, b):
    """(how far two treads lie apart, the second one turned to run like the first) when they can be neighbours in a flight,
    else None. Bent ones count by what lies between them along their length, not by their ends."""
    even = lambda ln: np.array([ln.interpolate(i / 8, normalized=True).coords[0] for i in range(9)])
    p, q = even(a), even(b)
    if (q[-1] - q[0]) @ (p[-1] - p[0]) < 0:
        b, q = b.reverse(), q[::-1]
    u, v = J._unit(p[-1] - p[0]), J._unit(q[-1] - q[0])
    off = float(np.median(np.r_[shapely.distance(shapely.points(p), b), shapely.distance(shapely.points(q), a)]))
    if off > TREADS[1] / 4 or u @ v < math.cos(math.radians(TREAD_TURN)) \
            or abs((q - p).mean(0) @ u) >= min(a.length, b.length) / 2:
        return None
    return off, b


def bends(line):
    """Where a line bends: [(point, turn in degrees, share of the way along it)]."""
    p = np.array(line.simplify(0.02).coords)
    d = np.diff(p, axis=0)
    a = np.degrees(np.arctan2(d[:, 1], d[:, 0]))
    at = np.r_[0, np.cumsum(np.hypot(*d.T))]
    return [(p[i], (a[i] - a[i - 1] + 180) % 360 - 180, at[i] / at[-1]) for i in range(1, len(p) - 1)]


def halfway(a, b):
    """The line in the middle between two treads that run the same way, bend for bend: a bend of one goes with the bend of
    the other that turns alike and lies near, and the new line bends halfway between the two, so it is as far from both
    along its whole length, at the corners too. A bend with no such partner goes with the nearest point of the other."""
    one, two = bends(a), bends(b)
    far = 3 * max(np.median([b.distance(Point(p)) for p, _, _ in one] or [0]), np.median([a.distance(Point(p)) for p, _, _ in two] or [0]), 0.5)
    pairs, last = [], 0
    for p, turn, m in one:
        near = [(math.dist(p, q), n) for n, (q, t, _) in enumerate(two[last:], last) if abs(t - turn) < 30 and math.dist(p, q) <= far]
        if near:
            _, n = min(near)
            pairs.append((m, two[n][2], p, two[n][0]))
            last = n + 1
    met = [(x, y) for x, y, _, _ in pairs]
    for mine, other, flip in ((one, b, False), (two, a, True)):
        for p, _, m in mine:
            if all(abs(m - pair[flip]) > 1e-9 for pair in met):
                share = other.project(Point(p), normalized=True)
                q = np.array(other.interpolate(share, normalized=True).coords[0])
                pairs.append((share, m, q, p) if flip else (m, share, p, q))
    pairs.sort(key=lambda r: r[0] + r[1])
    kept = []                                     # both go forward: what would step back is left out
    for r in pairs:
        if not kept or r[0] >= kept[-1][0] and r[1] >= kept[-1][1]:
            kept.append(r)
    ends = [[np.array(ln.coords[i]) for ln in (a, b)] for i in (0, -1)]
    pts = [(p + q) / 2 for p, q in [ends[0], *((p, q) for _, _, p, q in kept), ends[1]]]
    return LineString(pts).simplify(0.02)


def close_treads(decor):
    """Draws a line halfway between neighbouring treads of a flight that are farther apart than the style guide says
    (F-08; `TREADS`), as in decor from before 2026-12-23. Only in a flight that is drawn so all along: a wide gap beside
    a narrow one is a landing, and one alone is a step of the rock. How many."""
    treads, pairs, close = tread_lines(decor), {}, set()
    for i, (_, a) in enumerate(treads):
        for j in range(i + 1, len(treads)):
            if a.distance(treads[j][1]) <= TREADS[1] / 4:
                got = neighbours(a, treads[j][1])
                if got and got[0] >= TREADS[0] / 4:
                    pairs[i, j] = halfway(a, got[1])
                elif got:
                    close |= {i, j}
    flight = list(range(len(treads)))             # of each tread, the lowest number of those joined by wide gaps
    for i, j in pairs:
        lo, hi = sorted((flight[i], flight[j]))
        flight = [lo if f == hi else f for f in flight]
    wide = {f for f in set(flight) if flight.count(f) >= WIDE_FLIGHT} - {flight[i] for i in close}
    pairs = {(i, j): line for (i, j), line in pairs.items() if flight[i] in wide}
    n = 0
    for (i, j), line in pairs.items():
        if any(ln.distance(line.interpolate(0.5, normalized=True)) < TREADS[0] / 8 for _, ln in treads):
            continue                              # another tread lies between the two
        el = treads[i][0]
        new = etree.Element(f'{SVG}path', id=f'{el.get("id") or "tread"}.half{n}', d=D.lines_d([line]))
        new.set('class', 'rm-m-stair')
        put_after(decor['stairs'], el, new)
        n += 1
    return n


def ways_to_maps(drawing, zone_lines, near):
    """The ways past the passages to the zone's other maps: the `context` shapes with no zone line on them."""
    areas = [SR.area_of([r for r in SR.element_rings(el) if r[1]], True) for top in drawing.groups.get('context', [])
             for el in top.iter() if isinstance(el.tag, str) and etree.QName(el).localname in SR.SHAPES]
    return [a for a in areas if a.area and not any(a.distance(z) <= near for z in zone_lines)]


def indoor_stairs(drawing, decor, onward=()):
    """Takes out the flights that lie wholly in one room or building (style guide F-08): one that leads in or out stays,
    and so does one beside a way of `onward`, to another map of the zone, and one between two drawn levels, as the way up
    into the chamber of 242/104. How many treads."""
    shapes = lambda els: [sub for el in els for sub in el.iter() if isinstance(sub.tag, str) and etree.QName(sub).localname in SR.SHAPES]
    homes = [room_area(el) for el in shapes(drawing.groups.get('interiors', []))]
    homes += [SR.area_of([r for r in SR.element_rings(el) if r[1]], True)
              for el in shapes(drawing.groups.get('buildings', [])) + [e for e in shapes(decor.get('landmarks', [])) if 'rm-f-building' in cls_of(e)]]
    homes = [h.buffer(INDOORS) for h in homes if h.area]
    treads = tread_lines(decor)
    if not homes or not treads:
        return 0
    flight = list(range(len(treads)))             # of each tread, the lowest number of its flight
    for i, (_, a) in enumerate(treads):
        for j in range(i):
            if flight[i] != flight[j] and a.distance(treads[j][1]) <= TREADS[1] / 4 and neighbours(a, treads[j][1]):
                lo, hi = sorted((flight[i], flight[j]))
                flight = [lo if f == hi else f for f in flight]
    gone = set()
    for f in set(flight):
        mine = [n for n, g in enumerate(flight) if g == f]
        whole = shapely.union_all([treads[n][1] for n in mine])
        if any(h.covers(whole) for h in homes) and not any(whole.distance(w) <= TREADS[1] / 4 for w in onward) \
                and sum(whole.distance(g) <= TREADS[1] / 4 for g in drawing.floors.values()) < 2:
            gone |= set(mine)
    for el in {id(el): el for n, (el, _) in enumerate(treads) if n in gone}.values():
        left = [ln for n, (e, ln) in enumerate(treads) if e is el and n not in gone]
        if left:
            redraw(el, D.lines_d(left), el.get('class'))
        else:
            drop(decor['stairs'], el)
    return len(gone)


def drop(tops, el):
    """Takes out `el`, which is one of the elements `tops` of a group or inside one."""
    if any(top is el for top in tops):
        tops[:] = [top for top in tops if top is not el]
    elif el.getparent() is not None:
        el.getparent().remove(el)


def hand_arrows(decor):
    """Gives an arrow the decorator drew by hand, for a second exit of one label say, the head of every exit's arrow (style
    guide E-05): a small filled triangle in the labels' ink at the end of a leader. How many."""
    items = [el for top in decor.get('decorations', []) for el in top.iter() if isinstance(el.tag, str)
             and etree.QName(el).localname in SR.SHAPES and not any(a.get('transform') for a in (el, *el.iterancestors()))]
    shafts = [(el, ln) for el in items if 'rm-m-leader' in cls_of(el) for ln in SR.lines_of(SR.element_rings(el))[:1] if not ln.is_closed]
    n = 0
    for el in items:
        rings = SR.element_rings(el)
        pts = np.array(rings[0][0]) if len(rings) == 1 and rings[0][1] and cls_of(el) == ['rm-f-label'] else np.zeros((0, 2))
        pts = pts[:-1] if len(pts) > 1 and (pts[0] == pts[-1]).all() else pts
        if len(pts) not in (3, 4) or max(np.ptp(pts, axis=0)) > HAND_HEAD:
            continue
        near = [(ln.distance(Polygon(pts)), side, shaft, ln) for shaft, ln in shafts for side in (0, 1)
                if Point(ln.coords[-side]).distance(Polygon(pts)) < 0.5]
        if not near:
            continue
        _, side, shaft, ln = min(near, key=lambda r: r[0])
        line = np.array(ln.coords)[::-1] if not side else np.array(ln.coords)          # toward the head
        u = J._unit(line[-1] - line[-2])
        tip = pts[np.argmax((pts - line[-1]) @ u)]
        if D.past_grid(*tip, *u):                 # it ends where it reaches the outer line of the grid
            lo, hi = D.GRID
            inside = [p for p in shapely.get_parts(LineString([*line, tip]).intersection(box(lo, lo, hi, hi))) if p.length and p.distance(Point(line[0])) < 1e-6]
            if inside:
                ln = inside[0]
                line = np.array(ln.coords)
                u, tip = J._unit(line[-1] - line[-2]), line[-1]
        long = ln.length + math.dist(tip, line[-1])
        head, at = D.arrow_head(*tip, *u, D.head_scale(long))
        while len(line) > 2 and (line[-2] - at) @ u > 0:
            line = line[:-1]
        redraw(el, head, 'rm-f-label')
        redraw(shaft, D.lines_d([LineString([*line[:-1], at])]), shaft.get('class'))
        n += 1
    return n


def end_at_grid(root, tokens):
    """Ends the lines of the drawing, the decor and the leaders at the outer line of the grid: outside it stand the ruler and the letters
    (SPEC 44). By a clip, so that masks and widths stay as they are, and the addon, whose grid has no such edge, takes it off again
    (addon.whole_lines). Fills go on, and so does what an editor drew by hand; arrows were shortened (draw.past_grid). How many."""
    from . import passage as PA
    lo, hi = D.GRID
    defs, out = root.find('svg:defs', NS), []

    def walk(g):
        for e in g:
            if not isinstance(e.tag, str) or e.get('display') == 'none' or e.get('transform') or (e.get('id') or '').endswith('.arrow'):
                continue
            walk(e)
            cls = cls_of(e)
            if etree.QName(e).localname in SR.SHAPES and any(c.startswith('rm-m-') or c in PA.INKS for c in cls) \
                    and all(c in PA.INKS for c in cls if c.startswith('rm-f-')) \
                    and any(max(lo - x, lo - y, x - hi, y - hi) > PAST_GRID for pts, _ in SR.element_rings(e) for x, y in pts):
                out.append(e)
    for lid in (la['id'] for la in tokens['layers']):
        if lid not in ('paper', 'ornaments', 'grid') and (gen := by_id(root, f'{lid}.gen')) is not None:
            walk(gen)
    if out:
        half = tokens['strokes']['grid']['width_px'] / 2 / tokens['units']['px_per_map_unit']      # of that line: up to its far side
        a, b = lo - half, hi + half
        defs.append(etree.fromstring(f'<clipPath xmlns="{NS["svg"]}" id="{V.GRID_CLIP}"><path d="M{a:g},{a:g}H{b:g}V{b:g}H{a:g}Z"/></clipPath>'))
    for e in out:
        if e.get('clip-path'):                    # its own (passage.thin_under): a group round it, as librsvg 2.58 and 2.62 ignore the clip of a clip
            g = etree.Element(f'{SVG}g')
            g.tail, e.tail = e.tail, None
            e.getparent().replace(e, g)
            g.append(e)
            e = g
        e.set('clip-path', f'url(#{V.GRID_CLIP})')
    return len(out)


def coast_ends(walls, tapers, decor, floor, fade, size):
    """The ids of the lines that end in the open at the shore of the open sea: they fade there with it. Not one that would
    pale for more than BARE along the floor, which stays as it is (54/10). `fade`: the water's, (window, grey) on `size` px."""
    sea = open_sea(water_of(decor))
    if not sea:
        return []
    shore = shapely.union_all([p.boundary for p in sea])
    full = np.full((size, size), 255, np.uint8)
    full[fade[0]] = fade[1]

    def bare(ln):
        pts = shapely.line_interpolate_point(ln, np.arange(0, ln.length, 0.5))
        c, r = np.clip((shapely.get_coordinates(pts) * size / 512).astype(int), 0, size - 1).T
        return ((full[r, c] < 0.7 * 255) & (shapely.distance(floor, pts) < 1)).sum() * 0.5 > BARE
    return sorted({el.get('id') for el, lns in walls for i, ln in enumerate(lns) if el.get('id') and not bare(ln)
                   for side, free in enumerate(tapers.get((id(el), i), ())) if free
                   and Point(ln.coords[-side]).distance(shore) <= SHORE_NEAR and ln.intersection(shore.buffer(SHORE_NEAR)).length > ln.length / 2})


def sea_share(sea, far):
    """How much of each cell of SEA_CELL px is open sea and no river, 0 to 1, for the water `sea` that reaches the outer line of the grid.
    Open sea lies in a circle of `far` px in radius with no land in it, and goes on over the grid's outer line; so a lake that only a
    river joins to that line is none. From there its share falls to 0 over `far` px of water, up a river or a narrow bay. A
    piece without such a circle at the square edge of the map that is wider than deep is the end of a sea as well (103)."""
    n, pad = 2048 // SEA_CELL, far // SEA_CELL + 2
    lo, hi = (int(round(v * n / 512)) for v in (16 + COAST_RIM, 496 - COAST_RIM))
    wet = poly_mask(sea.buffer(SEA_GAP).buffer(-SEA_GAP), n)          # whole under a bridge
    wide = np.pad(wet[lo:hi, lo:hi], pad + lo, mode='edge')          # what crosses the line goes on past it as wide as it is there
    middle = ndimage.distance_transform_edt(wide) * SEA_CELL >= far
    whole = wide & (ndimage.distance_transform_edt(~middle) * SEA_CELL <= far) if middle.any() else middle
    names, _ = ndimage.label(whole, np.ones((3, 3)))
    past = np.ones_like(whole)
    past[pad + lo:-pad - lo, pad + lo:-pad - lo] = False
    part = np.isin(names, np.setdiff1d(names[past], [0]))[pad:pad + n, pad:pad + n] & wet
    for p in seas(sea):
        m = poly_mask(p, n)
        if (part & m).any():
            continue
        for side in (m, m[::-1], m.T, m.T[::-1]):                     # rows from the edge inward
            if side[0].any() and np.flatnonzero(side.any(1))[-1] < np.count_nonzero(side[0]):
                part |= m
    share, steps = part.astype(float), far // SEA_CELL
    for i in range(1, steps):                                        # along the water, not across land
        grown = ndimage.binary_dilation(part, ndimage.generate_binary_structure(2, 1 + i % 2), mask=wet) | part
        share[grown & ~part] = 1 - i / steps
        part = grown
    if not wet.any():
        return share
    nearest = ndimage.distance_transform_edt(~wet, return_distances=False, return_indices=True)
    return share[tuple(nearest)]                                     # on land that of the water beside it, for cells across a shore


def enclosed(sea, gap):
    """The parts of the water `sea` inside the grid that lie in a bay with coast nearly all round (240), as a mask of BAY_CELLS cells, None
    without any. From at least half of its water the land goes round so far that nowhere more than `gap` degrees on end look out over
    the grid's outer line. Piers and islets count as land."""
    n = BAY_CELLS
    lo, hi = (int(round(v * n / 512)) for v in (16 + COAST_RIM, 496 - COAST_RIM))
    wet = poly_mask(sea.buffer(SEA_GAP).buffer(-SEA_GAP), n)
    inside = np.zeros_like(wet)
    inside[lo:hi, lo:hi] = wet[lo:hi, lo:hi]
    names, count = ndimage.label(inside)
    turn = np.arange(BAY_RAYS) * 2 * np.pi / BAY_RAYS
    out = np.zeros_like(wet)
    for i in range(1, count + 1):
        ys, xs = np.nonzero(names == i)
        if len(ys) * (512 / n) ** 2 < SEA_PART:
            continue
        spots = np.unique(np.linspace(0, len(ys) - 1, BAY_SPOTS).astype(int))
        ys, xs = ys[spots, None], xs[spots, None]
        land, on = np.zeros((len(spots), BAY_RAYS), bool), np.ones((len(spots), BAY_RAYS), bool)
        for far in range(1, int(1.5 * n)):
            y, x = np.rint(ys + far * np.sin(turn)).astype(int), np.rint(xs + far * np.cos(turn)).astype(int)
            on &= (y >= lo) & (y < hi) & (x >= lo) & (x < hi)
            if not on.any():
                break
            met = on & ~wet[y.clip(0, n - 1), x.clip(0, n - 1)]
            land |= met
            on &= ~met
        run, widest = np.zeros(len(spots), int), np.zeros(len(spots), int)
        for k in range(2 * BAY_RAYS):                            # twice round, for the run that goes on past the first ray
            run = np.where(land[:, k % BAY_RAYS], 0, run + 1)
            widest = np.maximum(widest, run)
        if np.mean(widest * 360 / BAY_RAYS <= gap) >= 0.5:
            out |= names == i
    if not out.any():
        return None
    nearest = ndimage.distance_transform_edt(~inside, return_distances=False, return_indices=True)          # past the grid as beside it
    return out[tuple(nearest)]


def uneven_field(seed, wave, n=SEA_GRID):
    """Smooth noise over the whole map, about -1 to 1, on a grid of `n` px: patches some `wave` px of the 2048 map wide."""
    cells = int(2048 / wave) + 4
    small = np.random.default_rng(zlib.crc32(str(seed).encode())).uniform(-1, 1, (cells, cells))
    at = (np.arange(n) + 0.5) / n * 2048 / wave + 1
    return np.clip(ndimage.map_coordinates(small, np.meshgrid(at, at, indexing='ij'), order=3) * 1.3, -1, 1)


def sea_seed(map_key, repo='.'):
    """What `uneven_field` of the map's open sea is seeded with: its own key, or the one that `sea_as` in its settings.json names, for
    maps whose sea is to look the same, as 44/1 and 44/2 as 4/2."""
    return load_settings(map_key, repo).get('sea_as', map_key)


def name_reach(name, shore):
    """The water a name on the sea lies in: round its letters and on to the nearest point of the coast `shore`, narrower there."""
    if shore.is_empty:
        return name
    to = nearest_points(name, shore)[1]
    x0, y0, x1, y1 = name.bounds
    return name.union(to.buffer(max(x1 - x0, y1 - y0) / 4)).convex_hull


def sea_fade(decor, floor, tokens, lines=(), names=(), seed=''):
    """The grey picture of the whole map that fades the open sea (style guide S-05) and its shares, None without any: full at the
    coast, which is the floor and every drawn line of `lines` inside the grid, and round the `names` (`label_shapes`) that stand on
    the sea, gone about `far_px` out from them, and softly towards the square edge of the map. How far out differs from place to place
    (`uneven`, `wave_px`), and the farther out, the less it follows the coast (`round_px`). A bay with coast nearly all round
    (`enclosed`) is full, but at the edge of the map. Other water keeps its strength, rivers too (`sea_share`). The numbers are
    `fills.water.sea`, px of the 2048 px map."""
    water = water_of(decor)
    out = seas(water)
    sea = shapely.union_all([*out, *open_sea(water)])
    if sea.is_empty:
        return None
    t, k = tokens['fills']['water']['sea'], SEA_GRID / 2048
    share = sea_share(sea, t['open_px'])
    if not share.any():
        return None
    smooth = lambda a: a * a * (3 - 2 * a)
    lo, hi = 16 + COAST_RIM, 496 - COAST_RIM                  # past it a line only ends the picture (draw_coast)
    near = sea.buffer(SHORE_NEAR)
    drawn = [p for ln in lines if ln.intersects(near) for p in shapely.get_parts(ln.intersection(box(lo, lo, hi, hi))) if p.length]
    land = poly_mask(floor, SEA_GRID) | (line_mask(drawn, SEA_GRID) if drawn else False)
    names = [g for g in names if g.intersection(sea).area > g.area / 2]
    grey = np.ones((SEA_GRID, SEA_GRID))
    if land.any() or names:
        ragged = 1 + t['uneven'] * uneven_field(seed, t['wave_px'])

        def wash(mask, full, gone):
            """1 up to `full` px from the mask, 0 from about `gone` px on."""
            away = ndimage.distance_transform_edt(~mask) / k
            close, wide = (ndimage.gaussian_filter(away, v * k) for v in (SEA_SOFT, t['round_px']))
            far = smooth(np.clip(away / gone, 0, 1))
            away = close * (1 - far) + wide * far
            return 1 - smooth(np.clip((away - full) * ragged / (gone - full), 0, 1))
        paper = 1 - wash(land, t['near_px'], t['far_px']) if land.any() else grey
        if names:                                 # one shape with the coast's: where both are weak, together they are stronger
            shore = shapely.union_all([*drawn, *(p.boundary for p in polygons(floor))])
            paper = paper * (1 - wash(poly_mask(shapely.union_all([name_reach(g, shore) for g in names]), SEA_GRID), t['name_px'], t['name_far_px']))
        grey = 1 - paper
    bay = enclosed(sea, t['bay_gap_deg'])
    if bay is not None:
        full = ndimage.gaussian_filter(np.kron(bay, np.ones((SEA_GRID // BAY_CELLS,) * 2)), SEA_SOFT * k)
        grey = np.maximum(grey, full)
    if out:
        side = np.minimum(np.arange(SEA_GRID), np.arange(SEA_GRID)[::-1]) + 0.5
        rim = smooth(np.clip(np.minimum.outer(side, side) / (t['rim_px'] * k), 0, 1))
        grey = np.where(poly_mask(shapely.union_all(out).buffer(1), SEA_GRID), grey * rim, grey)
    share = ndimage.zoom(share, SEA_GRID * SEA_CELL // 2048, order=1, grid_mode=True, mode='nearest')
    grey = 1 - (1 - grey) * share
    inland = water.difference(sea.buffer(0.01))
    if not inland.is_empty:
        grey[grow(poly_mask(inland, SEA_GRID), 2)] = 1
    grey = np.where(poly_mask(water.buffer(1), SEA_GRID), grey, 0)
    return dithered(grey), grey


BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])


def dithered(grey, span=16):
    """The shares `grey` as 8-bit greys, with a fine even grain of `span` levels where they are neither 0 nor 1. Through
    half-strong water so many levels of a mask make one of the map: without the grain a long fade shows rings."""
    n = grey.shape[0] // 4 + 1, grey.shape[1] // 4 + 1
    grain = (np.tile(BAYER, n)[:grey.shape[0], :grey.shape[1]] / 15 - 0.5) * span
    return np.rint(np.clip(grey * 255 + np.where((grey > 0) & (grey < 1), grain, 0), 0, 255)).astype(np.uint8)


def open_side(w, part, soft):
    """How much of the surroundings, blurred by `soft` px, lies outside the water `w` and nearer to `part` of its edge
    than to the rest; reckoned on a grid as coarse as the blur allows."""
    step = max(int(soft / 8), 1)
    small = [np.pad(m, [(0, -n % step) for n in m.shape]) for m in (w & ~ndimage.binary_erosion(w), part, w)]
    small = [m.reshape(m.shape[0] // step, step, -1, step).mean((1, 3)) for m in small]
    at = ndimage.distance_transform_edt(small[0] == 0, return_distances=False, return_indices=True)
    out = ndimage.gaussian_filter(((small[1] > 0)[tuple(at)] * (1 - small[2])).astype(np.float32), soft / step, mode='nearest')
    for axis, n in enumerate(w.shape):            # stretched back, linear between the middles of its pixels
        x = np.clip((np.arange(n, dtype=np.float32) + 0.5) / step - 0.5, 0, out.shape[axis] - 1)
        i = np.minimum(x.astype(int), max(out.shape[axis] - 2, 0))
        f = (x - i).reshape((-1, 1) if axis == 0 else (1, -1))
        out = out.take(i, axis) * (1 - f) + out.take(np.minimum(i + 1, out.shape[axis] - 1), axis) * f
    return out


def river_ends(water, lines, floor):
    """The lines across the ends of narrow rivers, from the end of one bank to that of the other: both have run along the water for BANK, it
    stops where they do, and past that nothing is drawn (S-05). All of such an end counted as the shore of its banks (43/1, 140/1, 291/1)."""
    rim, tree, ends = water.boundary, shapely.STRtree(lines), []
    for n, ln in enumerate(lines):
        if ln.length < BANK or ln.is_closed:
            continue
        for tail in (substring(ln, 0, BANK), substring(ln, ln.length, ln.length - BANK)):
            p = Point(tail.coords[0])
            if tail.intersection(rim.buffer(RIVER_END)).length > 0.8 * BANK and not any(j != n for j in tree.query(p, 'dwithin', LINE_NEAR)):
                ends.append((n, p, np.subtract(tail.coords[0], tail.coords[-1]) / BANK))
    out = []
    for (n, p, u), (m, q, v) in itertools.combinations(ends, 2):
        if n == m or not LINE_NEAR < p.distance(q) <= 4 * SHORE_NEAR or u @ v < 0.5:
            continue
        across, (dx, dy) = LineString([p, q]), (u + v) / 2
        past = Polygon([(x + d * dx, y + d * dy) for d, ps in ((RIVER_END, (p, q)), (BANK, (q, p))) for x, y in [ps[0].coords[0], ps[1].coords[0]]])
        if rim.intersection(across.buffer(RIVER_END)).length >= 0.6 * across.length and past.is_valid and past.disjoint(floor) \
                and past.intersection(water).area < 0.1 * past.area and not len(tree.query(past, 'intersects')):
            out.append(across)
    return out


def water_fade(decor, floor, frame, tokens, size, lines=()):
    """SPEC 23: (window, greys, their shares), the mask that fades the decorator's water out from its open edges (those not against
    the drawn floor, nor along one of the drawn `lines`: a shore somebody drew is no open water, but the end of a river between two banks is) over
    `fills.water.fade_px` (px of the 2048 map), the open sea from a long one over `fills.water.sea.end_px`, so that sea
    and coast run out together; white outside the window; None when no edge is open. A narrow river's end fades over RIVER_FADE: over all of
    `fade_px` its banks ran on for 25 px with nothing between them, and 143/2's stream, between two floors, looked dry."""
    water = water_of(decor)
    if water.is_empty:
        return None
    near = max(int(round(frame['s'] * size / 512)), 1)              # a yalm in pixels
    fade = tokens['fills']['water']['fade_px'] * size / 2048
    end = tokens['fills']['water']['sea']['end_px'] * size / 2048
    win = geom_window(water, size, int(math.ceil(max(fade, 2 * end))) + near + RIM)
    w = poly_part(water, size, win)[1]
    dry, ends = ndimage.binary_dilation(poly_part(floor, size, win)[1], iterations=near), []
    if lines:
        shore = grow(line_mask(lines, size)[win], max(near, SHORE_NEAR * size / 512))
        ends = river_ends(water, lines, floor)
        if ends:
            shore &= ~poly_part(shapely.union_all([ln.buffer(RIVER_END) for ln in ends]), size, win)[1]
        dry |= shore
    edge = w & ~ndimage.binary_erosion(w) & ~dry
    if seas(water):                               # it goes on past the map's edge: sea_fade is for that
        rim = int(math.ceil(SEA_RIM * size / 512)) + 1
        inner = np.zeros((size, size), bool)
        inner[rim:-rim, rim:-rim] = True
        edge &= inner[win]
    if not edge.any():
        return None
    far, past = np.zeros_like(edge), np.zeros_like(edge)
    sea = open_sea(water)
    if sea:                                       # a short gap in its shore stays a short fade
        names, n = ndimage.label(edge & ndimage.binary_dilation(poly_part(shapely.union_all(sea), size, win)[1]), np.ones((3, 3)))
        inside = np.zeros((size, size), bool)     # past the outer line of the grid, where its shore stops, only softened
        lo, hi = (int(round(v * size / 512)) for v in (16 + COAST_RIM, 496 - COAST_RIM))
        inside[lo:hi, lo:hi] = True
        count = lambda m: np.bincount(names[m], minlength=n + 1)
        within, beyond = count(inside[win]), count(~inside[win])
        long = (within + beyond > 2 * end) | (beyond > 0) & (within > end / 8)       # one that runs off the grid is no gap
        far = np.r_[False, long[1:]][names]
        past = edge & ~far & ~inside[win]
    open_, k = edge & ~far & ~past, size / 512
    across = [open_ & poly_part(ln.buffer(RIVER_END + 1 / k), size, win)[1] for ln in ends]
    rest = open_ & ~functools.reduce(np.logical_or, across, np.zeros_like(open_))
    grey = distance_to(rest, fade)
    rivers = []
    for ln in ends:                               # a short river, or a pool with such an end, keeps half of its water (93/11)
        own = min(polygons(water), key=ln.distance)
        rivers.append((own.hausdorff_distance(ln.centroid) * k, poly_part(own, size, win)[1]))
        if rivers[-1][0] < 2 * fade:
            grey = np.where(rivers[-1][1], distance_to(rest & rivers[-1][1], rivers[-1][0] / 2), grey)
    for ln, at, (long, _) in zip(ends, across, rivers):       # beside the water too: banks that end with it fade by this mask (coast_ends)
        grey = np.minimum(grey, distance_to(at, min(fade, long / 2, max(RIVER_FADE[0] * ln.length, RIVER_FADE[1]) * k)))
    if not (far | past).any():
        return win, np.rint(grey * 255).astype(np.uint8), grey
    # the open side, everything outside the water that is nearer to the sea's open edge than to a shore, blurred: at the
    # end of a coast it covers a quarter of the surroundings, along the open edge half, so the strength grows from
    # nothing at the coast's end evenly along the coast and into the sea, without a pale bow round that end
    for part, soft in ((far, end / 2), (past, end / 12)):
        if part.any():
            out = open_side(w, part, soft)
            a = np.clip((1 - out / 0.25) / 0.95, 0, 1)
            grey = np.minimum(grey, a * a * (3 - 2 * a))
    return win, dithered(grey), grey


WAY_GRID = 2048              # px: the grid the ways past the exits are measured on, whatever the height maps' is


def ways(drawing, floor, walls, frame, tokens):
    """The ways past the exits (the `context` shapes that go on from the floor): ([(polygon, its elements)], their sides as
    [(line from the exit outward, number of its way)], where no wall is drawn along them, [(window, greys)] of the masks
    that fade each out at its far end). The far end is the farthest from the floor along the way, so it may bend; the
    fade takes the last `fills.context.fade_px` px of the 2048 map, or half of a shorter way, and nothing before the last
    place where a drawn wall turns away from the way: up to there it is a bridge or a gate, its walls those of the map."""
    near, k = way_near(frame), WAY_GRID / 512
    drawn = shapely.union_all(walls).buffer(near) if walls else Polygon()
    ground, found, sides, fades = floor.buffer(near), [], [], []
    shapes = [(sub, SR.area_of([r for r in SR.element_rings(sub) if r[1]], True)) for el in drawing.groups.get('context', [])
              for sub in el.iter() if isinstance(sub.tag, str) and etree.QName(sub).localname in SR.SHAPES]
    for way in polygons(shapely.union_all([g for _, g in shapes])) if shapes else ():
        if way.disjoint(ground) or way.difference(ground).area < near * WAY_LEAST:
            continue
        win = geom_window(way, WAY_GRID, int(WAY_RIM * WAY_GRID / 512) + 1)
        inside, at = poly_part(way, WAY_GRID, win)[1], poly_part(ground, WAY_GRID, win)[1]
        far = way_lengths(inside, at)
        if far is None:
            continue
        length = far[np.isfinite(far)].max()
        mouth = way.boundary.intersection(ground).difference(drawn)
        if not mouth.is_empty:                    # not from a ledge that runs along the way behind a wall
            seam = at & poly_part(mouth.buffer(1.5 * near), WAY_GRID, win)[1]
            # the floor behind the wall, and the wall, stay as they are
            wall = lambda: poly_part(floor.union(shapely.union_all(walls).intersection(floor.buffer(LINE_NEAR / 2))).buffer(WAY_WALL), WAY_GRID, win)[1]
            open_ = way_lengths(inside, seam)
            if open_ is not None and open_[np.isfinite(open_)].max() - length > WAY_BEHIND * k:
                far, length = open_, open_[np.isfinite(open_)].max()
                at = seam | wall()                                                 # else the way shows unfaded beside its walls (242/0)
            elif walls:                           # nor for a part of it, where the whole is no longer for that
                beside = floor.intersection(way.buffer(2 * near)).difference(shapely.union_all(walls).buffer(0.05))
                seam = at & poly_part(shapely.union_all([p.buffer(near) for p in polygons(beside) if p.distance(mouth) < near / 2]), WAY_GRID, win)[1]
                open_ = way_lengths(inside, seam)
                if open_ is not None and np.isfinite(open_[inside]).all() and (open_[inside] - far[inside]).max() > WAY_BEHIND * k:
                    far, length = open_, open_[inside].max()
                    at = seam | wall()
        if length < WAY_LEAST * WAY_GRID / 512:
            continue
        across = min(way.area / max(way.length / 2, 1e-6) * WAY_GRID / 512, length / 2)     # about its width
        shut = dead_ends(way, far, [ln for ln in walls if not ln.is_closed and ln.distance(way) < near], near, win, across)
        if shut.any():                            # the fade is that of the ends that lead on
            length = far[inside & ~shut & np.isfinite(far)].max(initial=0)
        end = length - across / 2                                  # the end lies askew: all of it is faded out
        over = min(tokens['fills']['context'].get('fade_px', 64) * WAY_GRID / 2048, end / 2)
        ok = np.isfinite(far)
        away = nearest(np.where(ok, far, 0), ok, ndimage.distance_transform_edt(~ok) <= WAY_RIM * WAY_GRID / 512)
        left = max((d for d in turns_away(way, walls, ground, near, away, win) if d <= length - WAY_LEAST * k), default=0)
        if left > end - over:
            end = length - min(across, (length - left) / 2) / 2
            over = min(tokens['fills']['context'].get('fade_px', 64) * WAY_GRID / 2048, end - left)
        grey = np.where(ok & ~shut, np.clip((end - np.where(ok, far, 0)) / max(over, 1e-6), 0, 1), 1)
        rim = ndimage.distance_transform_edt(~ok) <= WAY_RIM * WAY_GRID / 512
        grey = nearest(grey, ok, rim & ~at)                        # on the lines beside it, not on the floor's
        grey[at] = 1
        for ln in walls_past(way, walls, away, win, end):          # a wall of the map that goes on: no side of the way alone
            grey[poly_part(ln.buffer(0.4), WAY_GRID, win)[1]] = 1           # its ink, no floor beside it
        fades.append((win, np.rint(grey * 255).astype(np.uint8)))
        line = way.boundary.difference(ground).difference(drawn)
        line = shapely.line_merge(line) if line.geom_type == 'MultiLineString' else line
        for ln in getattr(line, 'geoms', [line]):
            if ln.geom_type == 'LineString' and ln.length:     # none where drawn walls run along all of it
                sides += [(part, len(found)) for part in outward(ln, away, win, end, nearest(shut, ok), walls) if part.length > 2 * near]
        found.append((way, [el for el, g in shapes if g.intersects(way)]))
    return found, sides, fades


def dead_ends(way, far, walls, near, win, across):
    """The pixels of a way in the arms that a drawn wall closes, from where they leave the rest of it; all of it where no end leads on
    (193/14). `far`: how far each pixel lies from the exit (way_lengths), `across`: the way's width, in pixels. An open end may
    have walls up to its corners (closed_end). `walls` are without closed lines, the edges of a pit or a pillar beside the way (26/2)."""
    out = np.zeros(far.shape, bool)
    if not walls:
        return out
    line, ok, step = way.exterior, np.isfinite(far), WAY_GRID // 512
    p = shapely.get_coordinates(shapely.line_interpolate_point(line, np.arange(0, line.length, 0.25)))
    drawn = shapely.union_all(walls)
    _, (r, c) = ndimage.distance_transform_edt(~ok, return_indices=True)         # the pixel of the way at each point of its outline
    y, x = (np.clip((p[:, a] * WAY_GRID / 512).astype(int) - win[b].start, 0, far.shape[b] - 1) for a, b in ((1, 0), (0, 1)))
    at = r[y, x], c[y, x]
    ends = []                                     # [(a pixel of it, whether it is closed)], the farthest first
    for d in np.arange(far[ok].max() - across, 0, -step):
        parts, n = ndimage.label(ok & (far > d), np.ones((3, 3)))
        for i, box_ in enumerate(ndimage.find_objects(parts), 1):
            part = parts[box_] == i
            here = [shut for (a, b), shut in ends if parts[a, b] == i]
            if not here:
                top = np.where(part, far[box_], 0)
                if top.max() - d < across - 1e-6:            # a corner, or not yet the whole end
                    continue
                here = [closed_end(way, p, (parts[at] == i) & (far[at] > top.max() - across / 2), drawn, near, across * 512 / WAY_GRID)]
                a, b = np.unravel_index(top.argmax(), top.shape)
                ends.append(((a + box_[0].start, b + box_[1].start), here[0]))
            if all(here):
                out[box_] |= part
    return ok if ends and all(shut for _, shut in ends) else out


def closed_end(way, outline, on, walls, near, across):
    """Whether the `walls` run across an end of a way: where its middle line, and one on each side of that, meet its outline.
    `outline`: points along the way's outline, `on`: which of them are the end's, `across`: the way's width. The lines go out square
    from the one between the end's two sides."""
    if on.all() or not on.any():
        return False
    first = int(np.flatnonzero(~on)[0])           # the outline goes round
    on, outline = np.roll(on, -first), np.roll(outline, -first, axis=0)
    runs = sorted((run[-1] - run[0], run[0], run[-1]) for o, g in itertools.groupby(range(len(on)), key=lambda i: on[i]) if o for run in [list(g)])
    if len(runs) > 1 and runs[-2][0] > runs[-1][0] / 4:            # both sides of a way that comes back to the floor: no end (125)
        return False
    _, a, b = runs[-1]
    p, q, tip = outline[a], outline[b], outline[(a + b) // 2]
    wide, mid = math.dist(p, q), (p + q) / 2
    if wide < across / 2:                         # a point, where the way is cut askew beside a wall (42/2)
        return False
    out = np.array([q[1] - p[1], p[0] - q[0]]) / wide
    far = out * math.copysign(4 * (b - a + 1), out @ (tip - mid))
    for start in (p + (q - p) * t for t in (0.25, 0.5, 0.75)):
        met = LineString([start, start + far]).intersection(way.exterior)
        if met.is_empty or walls.distance(nearest_points(Point(start), met)[1]) >= min(near, wide / 4):
            return False
    return True


def way_near(frame):
    return max(0.5 * frame['s'], LINE_NEAR)


def walls_past(way, walls, away, win, end):
    """The drawn walls beside a way that run on for more than WAY_ON past the place `end` where it has faded out (`away`, see
    outward): the wall of a hall that the way leads into, say (9/14)."""
    rim, out = way.buffer(WAY_RIM), []
    for ln in walls:
        on = ln.difference(rim) if ln.intersects(rim) else None
        for part in getattr(on, 'geoms', [on]) if on is not None and not on.is_empty else ():
            for x, y in (part.coords[0], part.coords[-1]) if part.length > WAY_ON else ():
                r, c = int(y * WAY_GRID / 512) - win[0].start, int(x * WAY_GRID / 512) - win[1].start
                if Point(x, y).distance(rim) < 0.1 and 0 <= r < away.shape[0] and 0 <= c < away.shape[1] and away[r, c] >= end:
                    out.append(ln)
    return out


def turns_away(way, walls, ground, near, away, win):
    """How far along a way (`away`, see outward) each drawn wall beside it leaves it, a river's bank or a town's wall
    say; not those at the exit itself."""
    rim, out = way.buffer(near).boundary, []
    for ln in walls:
        for p in shapely.get_parts(ln.intersection(rim)) if ln.intersects(rim) else ():
            if p.geom_type == 'Point' and p.distance(ground) > near:
                r, c = int(p.y * WAY_GRID / 512) - win[0].start, int(p.x * WAY_GRID / 512) - win[1].start
                if 0 <= r < away.shape[0] and 0 <= c < away.shape[1]:
                    out.append(float(away[r, c]))
    return out


def outward(line, away, win, end, shut, walls):
    """The parts of a way's outline that show, each from the exit outward: not the far edge, which is faded out. `away`:
    how far the pixels of the window `win` lie from the exit; from `end` on nothing shows, but in an arm that is closed (`shut`,
    dead_ends), where they go on to the wall that closes it."""
    n = max(int(line.length * 4), 2)
    m = np.linspace(0, line.length, n + 1)
    p = shapely.get_coordinates(line.interpolate(m)) * WAY_GRID / 512
    at = np.clip(p[:, 1].astype(int) - win[0].start, 0, away.shape[0] - 1), np.clip(p[:, 0].astype(int) - win[1].start, 0, away.shape[1] - 1)
    far, closed, out = away[at], shut[at], []
    for shows_, run in itertools.groupby(range(n + 1), key=lambda i: closed[i] or far[i] < end):
        run = list(run)
        if shows_ and len(run) > 1:
            part = substring(line, m[run[0]], m[run[-1]])
            part, last = (part, run[-1]) if far[run[0]] <= far[run[-1]] else (part.reverse(), run[0])
            if closed[last]:
                to = min((nearest_points(ln, Point(part.coords[-1]))[0] for ln in walls), key=Point(part.coords[-1]).distance)
                if 0 < to.distance(Point(part.coords[-1])) <= 2 * LINE_NEAR:
                    part = LineString([*part.coords, to.coords[0]])
            out.append(part)
    return out


def covered_exits(bundle, found, drawing, frame, previous=None, water=None):
    """Whether each way past an exit runs underground, under an overhang or through a building (style guide E-04):
    `data-covered` ("yes" or "no") on its floor where the cartographer put it, a covered way (E-08) by its class, else what
    the models say (`overhead.py`; in a cave that is no, but at a gate), else what the map had before. A bridge, a way that lies mostly on the drawn `water`, is
    open: the models would take its own deck for a roof. The answer goes on the floor, for the next compose; so does where the
    roof begins when that is not at the exit (COVERED_FROM). For each way None when it is open, else that distance."""
    from . import overhead as OV
    given = [next((el.get('data-covered') for el in els if el.get('data-covered') in ('yes', 'no')), None) for _, els in found]
    given = [g or ('no' if water is not None and way.intersection(water).area > way.area / 2 else None) for g, (way, _) in zip(given, found)]
    todo = [i for i, (_, els) in enumerate(found) if given[i] is None and not any('rm-f-paper' in cls_of(el) for el in els)]
    ground = shapely.union_all(list(drawing.floors.values())).buffer(way_near(frame)) if drawing.floors else Polygon()
    share = dict(zip(todo, OV.shares(bundle, [(found[i][0], ground) for i in todo], drawing.floors, way_near(frame), frame['params']['theme_kind'] == 'dungeon')))
    doors = OV.doors(bundle) if any(s and s[2:] for s in share.values()) else Polygon()
    had = {}
    if any(v is None for v in share.values()) and previous is not None and os.path.exists(previous):
        had = {el.get('id'): float(el.get(COVERED_FROM) or 0) for el in etree.parse(previous, etree.XMLParser(huge_tree=True)).getroot().iter()
               if isinstance(el.tag, str) and el.get('data-covered') == 'yes'}
    out = []
    for i, (_, els) in enumerate(found):
        if given[i] is None and i in share:
            if share[i] is not None:
                cave = any(s > OV.SHARE for s in share[i][2:]) and not found[i][0].distance(doors) <= OV.GATE      # NaN without any door
                from_ = share[i][1] if share[i][0] > OV.SHARE and not cave else None
            else:
                from_ = max((had[el.get('id')] for el in els if el.get('id') in had), default=None)
        else:
            from_ = 0.0 if given[i] == 'yes' else None
        out.append(from_)
        for el in els if i in share else ():
            el.set('data-covered', 'no' if from_ is None else 'yes')
            if from_:
                el.set(COVERED_FROM, f'{from_:g}')
    return out


def under_roof(line, ground, from_):
    """[(part, whether it is covered)] of a way's side, from the exit outward: covered from the first place that lies `from_` or
    more from the `ground`, all of it for 0, none for None."""
    if not from_:
        return [(line, from_ is not None)]
    at = np.arange(0, line.length, 0.25)
    far = np.flatnonzero(shapely.distance(shapely.line_interpolate_point(line, at), ground) >= from_)
    if not len(far) or not at[far[0]]:
        return [(line, bool(len(far)))]
    return [(substring(line, 0, at[far[0]]), False), (substring(line, at[far[0]], line.length), True)]


def way_walls(drawing, found, sides, covered, frame, field):
    """Makes the sides of the ways past the exits the walls going on (style guide E-04), in the drawing itself: a side
    goes on from the end of the wall beside it, as one line with it, so there is no step. A bridge in
    the open is built, whatever the walls. On a covered way (`covered`: from how far on, covered_exits) the sides, and
    the walls already drawn along them, go into the group `walls-covered`, to be dashed; before that they stay solid. What nobody can reach (`data-unreached`
    on the way's floor, or on the wall a side goes on from) keeps that mark, for `fade_unreached`. Returns the new elements of `walls`."""
    near, floor = way_near(frame), shapely.union_all(list(drawing.floors.values())) if drawing.floors else Polygon()
    ground, lines, changed = floor.buffer(near), [], set()       # lines: [element or None, points, class, whether covered, closed, unreached, [(way, its side that this line goes on as)]]
    kinds = ('rm-m-wall', 'rm-m-wall_built', 'rm-m-trail')
    unreached = lambda el: any(e.get('data-unreached') is not None for e in (el, *el.iterancestors()))
    for el, lns in drawing.lines('walls'):
        kind = next((c for c in cls_of(el) if c in kinds), None)
        lines += [[el, [p[:2] for p in ln.coords], kind, False, ln.is_closed, unreached(el), []] for ln in lns]
    for (way, _), from_ in zip(found, covered):
        if from_ is None:
            continue
        zone = way.buffer(near).difference(ground.buffer(from_) if from_ else ground)
        for row in list(lines):
            if row[2] not in kinds[:2] or row[3] or not (g := LineString(row[1])).intersects(zone):
                continue
            along = [p for p in shapely.get_parts(shapely.line_merge(g.intersection(zone))) if p.geom_type == 'LineString' and p.length > max(4 * near, 3)]
            if along:
                rest = g.difference(shapely.union_all(along).buffer(1e-6))
                lines += [[None, list(p.coords), row[2], True, False, row[5], []] for p in along]
                lines += [[row[0], list(p.coords), row[2], False, False, row[5], []] for p in shapely.get_parts(shapely.line_merge(rest)) if p.length > 0.05]
                lines = [r for r in lines if r is not row]
                changed.add(row[0])
    begun = collections.defaultdict(list)          # {way: where its sides begin}
    for line, n, under in [(part, n, under) for ln, n in sides for part, under in under_roof(ln, ground, covered[n])]:
        paper = any('rm-f-paper' in cls_of(el) for el in found[n][1])
        want, start = kinds if paper or under else kinds[:2], np.array(line.coords[0])
        bridge = field and any('rm-f-floor_built' in cls_of(el) for el in found[n][1])
        across = lambda r: [g.distance(Point(start)) for way, g in r[6] if way == n]      # to the other side of a narrow way (104)
        on = lambda r: nearest_points(LineString(r[1]), Point(start))[0].coords[0]
        gone = lambda to: not paper and math.dist(to, start) > PAST_GRID / 4 and any(math.dist(to, p) <= PAST_GRID / 4 for p in begun[n])      # the other side began there
        other = lambda r: not paper and (any(PAST_GRID / 4 < d <= LineString(r[1]).distance(Point(start)) + 1e-6 for d in across(r)) or gone(on(r)))       # a covered way's trails lie close, in any order (61)
        near_ends = [(math.dist(r[1][-e], start), i, e) for i, r in enumerate(lines) if r[2] in want and not r[4] and not other(r) for e in (0, 1) if not gone(r[1][-e])]
        far, i, e = min(near_ends, default=(9e9, None, None))
        if far > WAY_SNAP:
            beside = [(LineString(r[1]).distance(Point(start)), i) for i, r in enumerate(lines) if r[2] in want and not other(r)]
            far, i = min(beside, default=(9e9, None))
            e = None
        kind = kinds[1] if bridge else lines[i][2] if i is not None and far <= 4 * WAY_SNAP else kinds[2] if paper else \
            kinds[0] if field or any('rm-f-floor_field' in cls_of(el) for el in found[n][1]) else kinds[1]
        pts = np.array([p[:2] for p in line.coords])
        if far <= WAY_SNAP:                       # to the end of the wall, or onto its side
            to = np.array(lines[i][1][-e] if e is not None else nearest_points(LineString(lines[i][1]), Point(start))[0].coords[0])
            pts = lean(line, to)
        else:
            pts = np.array(run_on(line, near).coords)
        pts = [tuple(p) for p in pts]
        begun[n].append(pts[0])
        if far <= WAY_SNAP:
            pale = lines[i][5]
        else:                                     # nobody reaches the side across a narrow way: nor this one
            pale = min(((LineString(r[1]).distance(Point(start)), r[5]) for r in lines if r[2] in want), default=(9e9, False))
            pale = pale[0] <= WAY_SNAP and pale[1]
        shut = pale or any(unreached(el) for el in found[n][1])
        if e is not None and far <= WAY_SNAP and lines[i][2] == kind and (kind == kinds[2] or lines[i][3] == under) and (lines[i][5] or not shut):
            row = lines[i]
            row[1] = row[1] + pts[1:] if e else pts[:0:-1] + row[1]
            row[6].append((n, LineString(pts)))
            changed.add(row[0])
        else:
            lines.append([None, pts, kind, under, False, shut, [(n, LineString(pts))]])
    new, dashed = [], drawing.groups.setdefault('walls-covered', [])
    d = lambda pts, closed: 'M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in (pts[:-1] if closed else pts)) + (' Z' if closed else '')
    for el in changed - {None}:
        mine = [r for r in lines if r[0] is el]
        if mine:
            redraw(el, ' '.join(d(r[1], r[4]) for r in mine), el.get('class'))
        else:
            drop(drawing.groups['walls'], el)
    for r in lines:
        if r[0] is None:
            to = dashed if r[3] and r[2] != kinds[2] else new
            el = etree.Element(f'{SVG}path', id=f'context.{"side" if to is new else "covered"}.{len(to)}', d=d(r[1], False))
            el.set('class', r[2])
            if r[5]:
                el.set('data-unreached', '1')
            to.append(el)
    drawing.groups.setdefault('walls', []).extend(new)
    return new


def lean(line, to):
    """The points of a line that starts at `to`: over WAY_BLEND, at most half of it, it moves over from there."""
    by, reach = np.array(to) - line.coords[0], min(WAY_BLEND, line.length / 2)
    at = [0.0, *(line.project(Point(p)) for p in line.coords[1:-1]), line.length]
    if math.hypot(*by) > 0.1:                     # some points more where it moves
        at = sorted({*at, *np.linspace(0, reach, 5)})
    pts = shapely.get_coordinates(line.interpolate(np.array(at)))
    share = np.clip(1 - np.array(at) / reach, 0, 1)
    return pts + share[:, None] * by


def run_on(line, by):
    """The line made longer by `by` at both ends, straight on."""
    pts = np.array(line.coords)
    ends = []
    for a, b in ((pts[0], pts[1]), (pts[-1], pts[-2])):
        ends.append(a + (a - b) / max(np.hypot(*(a - b)), 1e-9) * by)
    return LineString([ends[0], *pts, ends[1]])


def way_lengths(inside, start):
    """How far each pixel of `inside` lies from `start` without leaving `inside`, in pixels (diagonal steps count as
    such); infinite off it. None when the two do not touch."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    n = np.full(inside.shape, -1)
    n[inside] = np.arange(inside.sum())
    rows, cols, cost = [], [], []
    for (dr, dc), w in (((0, 1), 1.0), ((1, 0), 1.0), ((1, 1), math.sqrt(2)), ((1, -1), math.sqrt(2))):
        a = n[:n.shape[0] - dr, max(-dc, 0):n.shape[1] - max(dc, 0)]
        b = n[dr:, max(dc, 0):n.shape[1] + min(dc, 0)]
        ok = (a >= 0) & (b >= 0)
        rows.append(a[ok]), cols.append(b[ok]), cost.append(np.full(ok.sum(), w))
    first = n[inside & start]
    if not first.size:
        return None
    graph = coo_matrix((np.concatenate(cost), (np.concatenate(rows), np.concatenate(cols))), (inside.sum(),) * 2)
    out = np.full(inside.shape, np.inf)
    out[inside] = dijkstra(graph.tocsr(), directed=False, indices=first, min_only=True)
    return out


def distance_to(mask, far):
    """How far each pixel lies from the mask, as a share of `far` pixels: 1 there and beyond."""
    out, pad = np.ones(mask.shape), int(math.ceil(far)) + 1

    def part(b):
        win = tuple(slice(max(s.start - pad, 0), min(s.stop + pad, n)) for s, n in zip(b, mask.shape))
        if mask[win].any():
            d = ndimage.distance_transform_edt(~mask[win])
            out[b] = np.clip(d[tuple(slice(s.start - w.start, s.stop - w.start) for s, w in zip(b, win))] / far, 0, 1)
    each(part, blocks(np.ones(mask.shape, bool)))
    return out


def named(el, inner, extra=''):
    """A group with the id and the data attributes of `el`, holding `inner`, in its place."""
    names = ''.join(f' {a}={quoteattr(v)}' for a, v in el.attrib.items() if a == 'id' or a.startswith('data-'))
    for e in fragment(f'<g{names}{extra}>{inner}</g>'):
        el.addprevious(e)
    el.getparent().remove(el)


def place_slopes(dest, tokens):
    """The lines north of gradual slopes (style guide H-03) as brush strokes: thin at both ends, one filled outline
    each, so that nothing lies double where the ink is faint."""
    for el in list(dest):
        lines = SR.lines_of(SR.element_rings(el, 48))
        if lines:
            named(el, f'<path class="rm-f-ink" d="{" ".join(D.brush_d(ln, tokens, "slope") for ln in lines)}"/>',
                  f' opacity="{tokens["strokes"]["slope"]["opacity"]:g}"')


def room_shut(el):
    """(What a room's outline goes round, its doors shut; the lines that shut them): the free ends of its lines are joined
    two by two, with the shortest doors in all, so a room with several doors is one room, an outline with several nooks
    stays several, and a passage of two walls is shut across both its ends."""
    rings = SR.element_rings(el)
    lines = [LineString(p) for p, closed in rings if not closed and len(p) > 1]
    free = [Point(ln.coords[i]) for ln in lines for i in (0, -1)]
    doors = [LineString([free[i], free[j]]) for i, j in in_pairs(free)]
    shut = list(shapely.polygonize([shapely.union_all(lines + doors)]).geoms) if lines else []
    return shapely.union_all([SR.area_of([r for r in rings if r[1]]), *shut]), doors


def in_pairs(points):
    """The points two by two, [(i, j)], so that all distances together are shortest; of more than PAIRED, nearest first."""
    n = len(points)
    far = [[p.distance(q) for q in points] for p in points]
    if n > PAIRED:
        left, out = set(range(n)), []
        for _, i, j in sorted((far[i][j], i, j) for i in range(n) for j in range(i)):
            if {i, j} <= left:
                left -= {i, j}
                out.append((i, j))
        return out

    @functools.lru_cache(None)
    def best(left):
        if not left:
            return 0.0, ()
        i, rest = left[0], left[1:]
        return min((far[i][j] + (sub := best(tuple(k for k in rest if k != j)))[0], ((i, j), *sub[1])) for j in rest)
    return list(best(tuple(range(n)))[1])


def room_area(el):
    return room_shut(el)[0]


def room_floors(drawing):
    """The floor of the rooms, a path for each outline in `interiors`, to lie under all drawn floor (style guide R-01, F-02).
    The cartographer draws a room's outline only, open at its doors, so nothing else gives it a floor. It is laid, as in
    any building, and goes on through the doors to the floor outside."""
    ground = shapely.union_all(list(drawing.floors.values())) if drawing.floors else Polygon()
    out = []
    for el in [sub for top in drawing.groups.get('interiors', []) for sub in top.iter()]:
        if not isinstance(el.tag, str) or etree.QName(el).localname not in SR.SHAPES or not {'rm-m-room', 'rm-m-room_below'} & set(cls_of(el)):
            continue
        room, doors = room_shut(el)
        if room.difference(ground).area <= ROOM_BARE * room.area:
            continue
        way = [d.buffer(ROOM_DOOR, cap_style='flat') for d in doors if d.length and d.distance(ground) <= ROOM_DOOR]
        area = shapely.union_all([*polygons(room), *way])
        out.append(f'<path id={quoteattr(el.get("id") + ".floor")} class="rm-f-floor_built" fill-rule="evenodd" d="{D.poly_d(area)}"/>')
    return out


def rooms_under_gold(drawing, decor):
    """Takes the rooms out of the drawing of which more than half lies under the decorator's gold: a building the game
    map fills with gold is one gold shape, its room not shown (style guide R-06). Gold with no outline of its own is the
    fill of a room, in older drawings, and leaves it. Their ids."""
    gold = [SR.area_of([r for r in SR.element_rings(sub) if r[1]], True) for el in decor.get('landmarks', []) for sub in el.iter()
            if isinstance(sub.tag, str) and etree.QName(sub).localname in SR.SHAPES and {'rm-f-building', 'rm-m-building'} <= set(cls_of(sub))]
    gold, out = shapely.union_all(gold), []
    for el in list(drawing.groups.get('interiors', [])) if not gold.is_empty else ():
        room = shapely.union_all([room_area(sub) for sub in el.iter()
                                  if isinstance(sub.tag, str) and etree.QName(sub).localname in SR.SHAPES])
        if room.area and room.intersection(gold).area > room.area / 2:
            drawing.groups['interiors'].remove(el)
            out.append(el.get('id'))
    return out


def fitted_dash(length, tokens, closed=False):
    """(dash, gap) in map units for a line this long: the pattern of `dashes`, stretched or squeezed so that it begins and
    ends on a dash and shows two whole ones at least (style guide R-04); None for one too short even for that."""
    t, k = tokens['dashes'], tokens['units']['px_per_map_unit']
    dash, gap = (v / k for v in t['px'])
    if length < t['solid_px'] / k:
        return None
    n = max(2, round((length + (0 if closed else gap)) / (dash + gap)))
    gaps = n - (0 if closed else 1)
    by = length / (n * dash + gaps * gap)
    return ((length - gaps * gap) / n, gap) if by > 1 else (dash * by, gap * by)        # no gap wider than the pattern's


def join_hidden(drawing):
    """A wall that runs under a bridge and stops there in the open, though it goes on beyond (248, the walkway between the
    guild houses), is drawn through to the end of the wall ahead of it, of its own class and within UNDER. Its other end
    is on a wall, and no other covered end looks back at it: that is a doorway (9/2). How many ends."""
    rows = [(el, [p[:2] for p in ln.coords], ln.is_closed) for el, lns in drawing.lines('walls-hidden') for ln in lns]
    solid = [(set(cls_of(el)), ln) for g in ('walls', 'interiors', 'buildings') for el, lns in drawing.lines(g) for ln in lns]
    if not rows or not solid:
        return 0
    ends = [(cls, np.array(ln.coords[-side][:2])) for cls, ln in solid if not ln.is_closed for side in (0, 1)]
    near, changed = shapely.STRtree([ln for _, ln in solid]), {}
    met = lambda p: len(near.query(Point(p), 'dwithin', J.SAME)) > 0
    faces = [(n, side, np.array(pts[-side])) for n, (_, pts, closed) in enumerate(rows) if not closed for side in (0, 1)]
    for n, (el, pts, closed) in enumerate(rows):
        for side in (0, 1) if not closed else ():
            p, u = np.array(pts[-side]), J._out(pts, side)
            facing = any((m, e) != (n, side) and J.SAME < math.dist(q, p) <= 2 * UNDER and J._unit(q - p) @ u > 0.8 for m, e, q in faces)
            joined = any(m != n and LineString(q).distance(Point(p)) <= J.SAME for m, (_, q, _) in enumerate(rows))
            if met(p) or not met(pts[side - 1]) or facing or joined:
                continue
            ahead = [(math.dist(q, p), tuple(q)) for cls, q in ends if cls & set(cls_of(el)) and J.SAME < math.dist(q, p) <= UNDER
                     and J._unit(q - p) @ u > math.cos(math.radians(30))]
            if ahead:
                pts = pts + [min(ahead)[1]] if side else [min(ahead)[1]] + pts
                rows[n], changed[id(el)] = (el, pts, closed), changed.get(id(el), 0) + 1
    for el in {id(el): el for el, _, _ in rows if id(el) in changed}.values():
        redraw(el, ' '.join('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in pts) for e, pts, _ in rows if e is el), el.get('class'))
    return sum(changed.values())


def between(line, ink, least):
    """The parts of a dashed line that show between the solid lines it goes under; a scrap shorter than `least` beside a
    longer part is only the last bit up to the wall it joins, and left out."""
    if line.is_closed or not line.intersects(ink):
        return [line]
    parts = [ln for ln in shapely.get_parts(shapely.line_merge(line.difference(ink))) if ln.geom_type == 'LineString' and ln.length > 0.25]
    return [ln for ln in parts if ln.length >= least] or parts


HOLE_SHUT = 0.5           # map units (2 px): ends of a hole's outline this near each other are closed


def hole_mark(el):
    """'data-pit' or 'data-hole' (style guide W-12, W-11), whichever the line carries, None for neither. With both it is a pit."""
    return next((m for m in ('data-pit', 'data-hole') if el.get(m) is not None), None)


def hole_problems(drawing):
    """What keeps a `data-hole` or `data-pit` (style guide W-11, W-12) of the drawing from being filled as it should, a sentence each:
    an outline that is not closed, whose fill ends in a straight line between its ends and leaves a gap, and a mark that fills nothing,
    on a group, outside `walls` or on a line that is no wall."""
    out, walls = [], {id(el): lns for el, lns in drawing.lines('walls')}
    for el in drawing.root.iter():
        if not isinstance(el.tag, str) or (mark := hole_mark(el)) is None:
            continue
        name = f'{el.get("id") or "a line without an id"} has {mark}'
        if etree.QName(el).localname not in SR.SHAPES:
            out.append(f'{name} but is a group, so nothing is filled: mark each outline itself')
        elif id(el) not in walls:
            out.append(f'{name} but is not in the layer walls, so nothing is filled')
        elif not {'rm-m-wall', 'rm-m-wall_built'} & set(cls_of(el)):
            out.append(f'{name} but is no wall ({" ".join(cls_of(el)) or "no class"}), so nothing is filled: {'W-12' if mark == 'data-pit' else 'W-11'} wants rm-s-wall or rm-s-wall_built')
        else:
            for a, b in ((ln.coords[0], ln.coords[-1]) for ln in walls[id(el)] if ln.length):
                if (apart := math.dist(a, b)) > HOLE_SHUT:
                    out.append(f'{name} but is not closed: its ends, at {a[0] * 4:.0f},{a[1] * 4:.0f} and {b[0] * 4:.0f},{b[1] * 4:.0f} px, are '
                               f'{apart * 4:.0f} px apart, and the fill leaves a gap there')
    return out


def pits_of(drawing):
    """The pits nobody can enter (`data-pit`) as they are in the drawing, one shape."""
    rings = [Polygon(ln.coords) for el, lns in drawing.lines('walls') if hole_mark(el) == 'data-pit' for ln in lns if len(ln.coords) > 3]
    return functools.reduce(shapely.symmetric_difference, [shapely.make_valid(p) for p in rings], Polygon())


def ways_into_pits(drawing, found, fades, floor, near):
    """([(the id of a way's floor, what of the way fades)], the fades of the ways' floors) of the ways past an exit or passage that end at a pit (W-12), by PIT_END of the edge
    where they have faded out: the pit's colour lies under them there, so that they fade out into it. To the paper's colour they looked like
    platforms over the shaft (26/2). `fades` are full under a wall that stays and on the floor behind it, within `near`: the floor of such a way
    has its own, which goes on to under the walls and the pit's edge. With one for both a pale line was left along them."""
    pits, out, floors = pits_of(drawing), [], list(fades)
    if pits.is_empty:
        return out, floors
    for n, ((way, els), (win, grey)) in enumerate(zip(found, fades)):
        if way.distance(pits) > LINE_NEAR:
            continue
        inside = poly_part(way, WAY_GRID, win)[1]
        shape = lambda m: mask_polygons(m, WAY_GRID, (win[0].start, win[1].start)).buffer(LINE_NEAR)
        end = way.boundary.intersection(shape(inside & (grey == 0)))
        if end.length and end.intersection(pits.buffer(LINE_NEAR)).length >= PIT_END * end.length:
            core = inside & ndimage.binary_erosion(inside, iterations=int(math.ceil(near * WAY_GRID / 512)) + 1)
            ink = shapely.union_all([ln.buffer(LINE_NEAR) for _, lns in drawing.lines('walls') for ln in lns if ln.distance(way) < near])
            known = next((m for m in (core & ~poly_part(ink, WAY_GRID, win)[1], core, inside) if m.any()))        # no wall's own ink, where the fade is full too
            grey = nearest(grey, known)
            floors[n] = win, grey
            pale = way.buffer(WAY_WALL).intersection(shape(inside & (grey < 255))).difference(floor.difference(pits))      # to under the walls and the pit's edge, where the map's floor goes on under it
            out.append((els[0].get('id') or 'way', shapely.union_all(polygons(pale))))
    return [(i, g) for i, g in out if not g.is_empty], floors


def place_holes(root, drawing, lines, tokens, into=()):
    """The inside of every hole people can drop through (`data-hole`, style guide W-11) and of every pit nobody can enter (`data-pit`,
    W-12): the floor's own colour in `terrain.gen.holes` and over it the hole's shade, multiplied, in `shading.gen.holes`, or the pit's
    fill, which hide the darker edge and the height tones there. Both go to the middle of the outline as it is drawn, uneven as that is,
    so no gap shows. An outline inside another of the same line is an island, such as the platform in a lift's shaft, and stays free.
    `into`: ways_into_pits. A pit they end at and what lies under them are one shape, below the ways' floors: two would leave a line where they
    meet, pale between them or, as the fill lets the floor through, dark where they overlap.
    (How many holes, how many pits)."""
    field, built = shows(drawing, 'rm-f-floor_field'), shows(drawing, 'rm-f-floor_built')
    n = {'data-hole': 0, 'data-pit': 0}
    for el, lns in drawing.lines('walls'):
        if (mark := hole_mark(el)) is None:
            continue
        rings = [Polygon(g.coords) for key, ln in lines.items() if key[0] == id(el) and len((g := ln.geom()).coords) > 3]
        inside = functools.reduce(shapely.symmetric_difference, [shapely.make_valid(p) for p in rings], Polygon())
        if inside.is_empty:
            continue
        rim, under = inside.buffer(LINE_NEAR * 2), [g for _, g in into if mark == 'data-pit' and g.distance(inside) <= LINE_NEAR]
        cls = 'rm-f-floor_built' if rim.intersection(built).area > rim.intersection(field).area else 'rm-f-floor_field'
        d, all_d = (f'fill-rule="evenodd" d="{D.poly_d(g)}"' for g in (inside, shapely.union_all([inside, *under])))
        ground, shade = by_id(root, 'terrain.gen.tone' if under else 'terrain.gen.holes'), by_id(root, 'shading.gen.holes')
        name = lambda end: quoteattr(f'{el.get("id")}.{mark[5:]}{end}')
        ground.extend(fragment(f'<path id={name(".ground")} class="{cls}" {all_d}/>'))
        if mark == 'data-pit':                    # the shading is multiplied over the ground: white there leaves the fill as it is
            ground.extend(fragment(f'<path id={name("")} class="rm-f-pit" {all_d}/>'))
            shade.extend(fragment(f'<path id={name(".clear")} fill="#ffffff" {d}/>'))
        else:
            shade.extend(fragment(f'<path id={name("")} fill="{colour_of(tokens, tokens["shading"]["hole"]["colour"])}" {d}/>'))
        n[mark] += 1
    return n['data-hole'], n['data-pit']


def fit_dashes(root, tokens, water=None):
    """Gives every dashed line of the finished map its dashes, line by line (`fitted_dash`): the walls under a bridge, the
    lower of two rooms, covered exits and the sides of covered ways. A wall under a bridge with no room for two whole dashes is one
    short, faint line, and the bank of a river or canal, one with `water` at both its ends, is left out (`dashes.short`, style
    guide L-05). How many lines."""
    n, short, k = 0, tokens['dashes']['short'], tokens['units']['px_per_map_unit']
    wet = None if water is None or water.is_empty else water.buffer(SHORE_NEAR)
    hidden = by_id(root, 'walls.gen.hidden')
    for el in [e for e in root.iter() if isinstance(e.tag, str) and etree.QName(e).localname in SR.SHAPES]:
        up = list(el.iterancestors())
        if any(a.tag == f'{SVG}defs' for a in up):
            continue
        under = any(a is hidden for a in up)
        cls = [c for c in cls_of(el) if c.startswith('rm-m-')]
        if not cls or not (under or {'rm-m-room_below', 'rm-m-trail'} & set(cls)):
            continue
        lines = [ln for ln in SR.lines_of(SR.element_rings(el, 24)) if ln.length > 0]
        inner = ''
        bridged = under and 'rm-m-trail' not in cls and not (el.get('id') or '').startswith('context.')       # no side of a covered way
        for ln in lines:
            fit = fitted_dash(ln.length, tokens, ln.is_closed)
            if bridged and not ln.is_closed and ln.length < short['under_px'] / k:
                if 'rm-m-water_edge' in cls or wet is not None and all(wet.intersects(Point(ln.coords[i])) for i in (0, -1)):
                    continue
                inner += (f'<path class="{" ".join(cls)}" style="stroke-dasharray:none;stroke-linecap:butt;stroke-width:{short["width_px"] / k:g};'
                          f'stroke-opacity:{short["opacity"]:g}" d="M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in ln.coords) + '"/>')
                continue
            style = f'stroke-dasharray:{fit[0]:.4f} {fit[1]:.4f};stroke-linecap:butt' if fit else 'stroke-dasharray:none'
            pts = ln.coords[:-1] if ln.is_closed else ln.coords
            inner += (f'<path class="{" ".join(cls)}" style="{style}" d="M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in pts)
                      + (' Z' if ln.is_closed else '') + '"/>')
        keep = {a: v for a, v in el.attrib.items() if a in ('id', 'opacity', 'stroke-opacity', 'mask', 'transform', 'style') or a.startswith('data-')}
        new = fragment(f'<g>{inner}</g>')[0]
        for a, v in keep.items():
            new.set(a, v)
        fills = [c for c in cls_of(el) if c.startswith('rm-f-')]
        if fills:                                 # its fill stays below
            twin = copy.deepcopy(el)
            twin.attrib.pop('id', None)
            twin.set('class', ' '.join(fills))
            new.insert(0, twin)
        new.tail = el.tail
        el.getparent().replace(el, new)
        n += len(lines)
    return n


def place_rooms_below(dest, floors=None):
    """The lower of two rooms one above the other (style guide R-04), or a room under a street or walkway (F-07; 246's shops under Harbor Bridge): its outline is solid like any room's and dashed only where it runs inside
    what lies above. `floors`: {level: its floor}; a room stands on the lowest whose floor covers
    most of it. The cartographer gives the whole outline the class `room_below`."""
    below = [el for el in dest if 'rm-m-room_below' in cls_of(el)]
    if not below:
        return
    rooms = [room_area(el) for el in dest if 'rm-m-room' in cls_of(el)]
    for el in below:
        area = room_area(el)
        own = min((k for k, g in (floors or {}).items() if g.intersection(area).area > area.area / 2), default=None)
        over = [g for k, g in (floors or {}).items() if own is not None and k > own]
        upper = shapely.union_all([*over, *rooms]).buffer(-ROOM_EDGE)
        lines = shapely.union_all(SR.lines_of(SR.element_rings(el)))
        parts = []
        for cls, g in (('rm-m-room', lines.difference(upper)), ('rm-m-room_below', lines.intersection(upper))):
            g = [ln for ln in shapely.get_parts(shapely.line_merge(g)) if ln.length > 0] if g.length else []
            if g:
                cap = ' style="stroke-linecap:round"' if cls == 'rm-m-room' else ''        # its ends lie inside other lines
                parts.append(f'<path class="{cls}" d="{D.lines_d(g)}"{cap}/>')
        named(el, ''.join(parts))


def banks(ln):
    """The line `ln` of a coast in its stretches, [(points, whether it is a man-made bank)]: long straight sides at right
    angles, a quay say, are built and stay straight (style guide S-04). A closed line starts at a change."""
    pts = [p[:2] for p in ln.coords]
    pts = [p for i, p in enumerate(pts) if not i or p != pts[i - 1]]
    n, ring = len(pts) - 1, ln.is_closed
    side = np.diff(np.array(pts), axis=0)
    long = np.hypot(*side.T)
    turn = lambda i, j: abs((math.degrees(math.atan2(*side[j][::-1]) - math.atan2(*side[i][::-1])) + 180) % 360 - 180)
    built = long >= BANK_LONE
    square = [(i, (i + 1) % n, (i + s) % n) for i in range(n) for s in (1, 2) if ring or i + s < n]
    square = [(i, mid, j) for i, mid, j in square if min(long[i], long[j]) >= BANK_PART and abs(turn(i, j) - 90) <= 3
              and (mid == j or long[mid] <= BANK_CORNER and abs(turn(i, mid) - 45) <= 10)]
    for i, mid, j in square:
        built[[i, mid, j]] |= max(long[i], long[j]) >= BANK_SIDE
    while more := [q for q in square if (built[q[0]] or built[q[2]]) and not built[list(q)].all()]:       # shorter sides that go on from one
        built[[i for q in more for i in q]] = True
    if not built.any():
        return [(pts, False)]
    first = next((i for i in range(n) if built[i] != built[i - 1]), 0) if ring else 0
    runs = [[key, list(g)] for key, g in itertools.groupby([(first + i) % n for i in range(n)], key=lambda i: bool(built[i]))]
    out = []
    for key, g in runs:
        key = key or float(long[g].sum()) < BANK_REST
        if out and out[-1][0] == key:
            out[-1][1] += g
        else:
            out.append([key, g])
    return [([pts[g[0]]] + [pts[i + 1] for i in g], key) for key, g in out]


def redraw(el, d, cls='rm-f-ink', style=None):
    """Turns a shape into a path."""
    for a in ('points', 'x', 'y', 'width', 'height', 'x1', 'y1', 'x2', 'y2', 'cx', 'cy', 'r', 'rx', 'ry', 'transform', 'fill-rule'):
        el.attrib.pop(a, None)
    el.tag = f'{SVG}path'
    el.set('class', cls)
    el.set('d', d)
    if style:
        el.set('style', ';'.join(x for x in (el.get('style', '').strip(';'), style) if x))


def straight(lines, tokens):
    """(path d of the stroke, its style, path d of what is filled, path d of the corners) of the straight `lines` of one
    element, as joints.plan set their ends: round where they meet another line, tapered in the open, else as their class
    has it."""
    main, fill, corners = [], [], []
    token = tokens['strokes'][lines[0].stroke]['cap']
    ends = [['butt' if t else token if c == 'square' else c for c, t in zip(ln.cap, ln.taper)] for ln in lines]
    caps = {c for ln, own in zip(lines, ends) if not ln.closed for c in own} or {token}
    alike = caps.pop() if len(caps) == 1 else None         # a cap before a tip would stand out over it on both sides
    for ln, own in zip(lines, ends):
        pts = [tuple(p) for p in ln.pts]
        corners += ln.corners
        if not ln.closed and alike is None:       # no two caps on one stroke: they are drawn on their own
            for side in (0, 1):
                p, r = pts[-side], ln.wide
                if own[side] == 'round':
                    fill.append(f'M{p[0] - r:.3f},{p[1]:.3f} a{r:g},{r:g} 0 1 0 {2 * r:g},0 a{r:g},{r:g} 0 1 0 {-2 * r:g},0 Z')
                elif own[side] == 'square':
                    pts[-side] = tuple(np.array(p) + J._out(pts, side, 0.5) * r)
        if any(ln.taper):
            d, tips = D.tapered(LineString(pts), tokens, ln.stroke, ln.taper)
            main.append(d)
            fill += tips
        else:
            main.append('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in (pts[:-1] if ln.closed else pts)) + (' Z' if ln.closed else ''))
    bends = ' '.join('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in c) for c in corners)
    return ' '.join(main), None if alike == token else f'stroke-linecap:{alike or "butt"}', ' '.join(fill), bends


def drawn_lines(drawing, decor, coast, land, tapers, frame, tokens):
    """{(id of an element, number of its line, number of the part): joints.Line} of every line in ink: walls, coasts, the
    outline of the land, rooms and buildings, brought together where they meet. A coast's part is a stretch of `banks`."""
    field = frame['params']['theme_kind'] == 'field' or drawing.px
    out = []
    for el, lns in drawing.lines('walls') + drawing.lines('walls-covered'):
        stroke = next((c[len('rm-m-'):] for c in cls_of(el) if c.startswith('rm-m-wall')), None)
        if stroke:
            seed = D.wobble_seed(frame, el.get('id')) if stroke == 'wall' and field else None
            px = float(el.get('data-width') or 0) or None       # thinner where a remark asks for it (Revelation Rock, 125/0)
            out += [J.Line((id(el), i, 0), ln.coords, stroke, tokens, seed and f'{seed}.{i}', tapers.get((id(el), i), (False, False)), px=px)
                    for i, ln in enumerate(lns)]
    for el, lns in coast + land:
        seed = D.wobble_seed(frame, el.get('id') or 'coast')
        for i, ln in enumerate(lns):
            free, parts = tapers.get((id(el), i), (False, False)), banks(ln) if (el, lns) in coast else [(ln.coords, False)]
            out += [J.Line((id(el), i, n), pts, 'wall_built' if built else 'wall', tokens,
                           None if built else f'{seed}.{i}' + (f'.{n}' if n else ''), (free[0] and n == 0, free[1] and n == len(parts) - 1))
                    for n, (pts, built) in enumerate(parts)]
    shapes = [el for g in ('interiors', 'buildings') for el, _ in drawing.lines(g)]
    shapes += [e for g in ('landmarks', 'decorations') for top in decor.get(g, []) for e in top.iter()
               if isinstance(e.tag, str) and etree.QName(e).localname in SR.SHAPES]
    for el in shapes:
        stroke = next((c[len('rm-m-'):] for c in cls_of(el) if c in ('rm-m-room', 'rm-m-room_below', 'rm-m-building')), None)
        if stroke and not any(a.get('transform') for a in (el, *el.iterancestors())):
            out += [J.Line((id(el), i, 0), ln.coords, stroke, tokens) for i, ln in enumerate(SR.lines_of(SR.element_rings(el, CURVE)))]
    done = J.plan(out, tokens)
    ours = {id(el) for el, _ in coast + land}
    for el in shapes:                             # rooms and buildings are drawn from their elements
        mine = [ln for key, ln in done.items() if key[0] == id(el)] if id(el) not in ours else []
        if not any(ln.moved or 'round' in ln.cap for ln in mine):
            continue
        d, style, fill, bends = straight(mine, tokens)
        redraw(el, d, el.get('class'), style)
        if 'rm-m-room_below' in cls_of(el):       # place_rooms_below takes it apart
            continue
        extra = [(fill, 'rm-f-ink', None), (bends, el.get('class'), 'stroke-linecap:butt')]
        for n, (d, cls, style) in enumerate(e for e in extra if e[0]):
            new = etree.Element(f'{SVG}path', id=f'{el.get("id") or "line"}.joint{n or ""}', d=d)
            new.set('class', ' '.join(c for c in cls.split() if not c.startswith('rm-f-') or c == 'rm-f-ink'))
            if style:
                new.set('style', style)
            if el.getparent() is not None and any(el.getparent() is t for t in (*sum(drawing.groups.values(), []), *sum(decor.values(), []))):
                el.addnext(new)
            else:
                tops = next(t for t in (*drawing.groups.values(), *decor.values()) if any(e is el for e in t))
                put_after(tops, el, new)
    return done


def uneven(el, lines, tokens):
    """Turns the decorator's line `el` into the filled outline of a natural wall, in its place; its man-made banks into a
    built wall, `<id>.bank`, which is returned to go after it."""
    ways = [ln for ln in lines if ln.uneven is None]
    d = [D.outline_d(ln.middle, ln.half, ln.closed, ln.taper) for ln in lines if ln.uneven is not None]
    main, style, fill, bends = straight(ways, tokens) if ways else ('', None, '', '')
    redraw(el, ' '.join(d + [fill] * bool(fill)))
    if ways:
        bank = etree.Element(f'{SVG}path', id=f'{el.get("id") or "coast"}.bank', d=f'{main} {bends}'.strip())
        bank.set('class', 'rm-m-wall_built')
        if style:
            bank.set('style', style)
        return bank


def place_wall(root, el, k, lines, tokens):
    """A wall into walls.gen.L<k>, its `lines` as joints.plan left them: natural ones as the token wobble (a filled
    outline), which keeps the wall's name and area, others as strokes, with what they need at their ends."""
    dest = by_id(root, f'walls.gen.L{k}')
    names = ''.join(f' {a}={quoteattr(v)}' for a, v in el.attrib.items() if a.startswith('data-'))
    if lines and all(ln.uneven is not None for ln in lines):
        names = ''.join(f' {a}={quoteattr(el.get(a))}' for a in ('data-name', 'data-area', 'data-unreached', 'data-landing') if el.get(a) is not None)
        names += f' opacity={quoteattr(el.get("data-opacity"))}' if el.get('data-opacity') else ''        # paler, as `data-width` is thinner
        new = D.band(el.get('id'), ' '.join(D.outline_d(ln.middle, ln.half, ln.closed, ln.taper) for ln in lines), names)
    elif any(ln.moved or any(ln.taper) or 'round' in ln.cap for ln in lines):
        d, style, fill, bends = straight([ln for ln in lines if ln.uneven is None], tokens)
        cls, style = quoteattr(el.get('class')), f' style="{style}"' if style else ''
        new = f'<g id={quoteattr(el.get("id"))}{names}><path class={cls} d="{d}"{style}/>'
        new += f'<path class="rm-f-ink" d="{fill}"/>' if fill else ''
        new += f'<path class={cls} style="stroke-linecap:butt" d="{bends}"/>' if bends else ''
        new += '</g>'
    else:
        dest.append(copy.deepcopy(el))
        return
    for e in fragment(new):
        dest.append(e)


def walls_index(drawing, Y):
    """{'walls': [(el, lines)] of the `walls` group, k: [lines bounding level k, hidden walls on the lowest level],
    ('all', k): [(el, lines)]}. Shapes with no id get walls.<n>."""
    out = {'walls': drawing.lines('walls')}
    grown = {k: g.buffer(0.5 * Y) for k, g in drawing.floors.items()} if len(drawing.floors) > 1 else None
    for n, (el, lns) in enumerate(out['walls']):
        if not el.get('id'):
            el.set('id', f'walls.{n}')
        k = wall_level(lns, drawing.floors, Y, grown)
        out.setdefault(k, []).extend(lns)
        out.setdefault(('all', k), []).append((el, lns))
    lo = min(drawing.levels)
    for el, lns in drawing.lines('walls-hidden'):
        out.setdefault(lo, []).extend(lns)
        out.setdefault(('all', lo), []).append((el, lns))
    return out


def holds_core(geoms, r):
    """Whether the union of the shapes keeps any area after eroding it by `r`. A point inside one of them farther than
    `r` from its edge says so at once; only without one is the whole eroded."""
    for g in sorted((p for g in geoms for p in polygons(g)), key=lambda p: -p.area)[:20]:
        if g.representative_point().distance(g.boundary) > r * 1.01:
            return True
    return shapely.union_all(geoms).buffer(-r).area > 0


def contract_missing(root, bundle, levels, repo='.'):
    """A report row, never a failure (no agent can fix it): the ids of the layer contract (gen_ids) map.svg lacks for
    the levels the surveyor's floor needs drawn (those with floor left after eroding it by the core, as svgread.Data's
    `required`), or for the drawn levels where there is no walkable.geojson."""
    need = levels
    try:
        feats = bundle.read_features('geometry', 'walkable.geojson')
    except (OSError, ValueError):
        feats = None
    if feats:
        Y, core = bundle.frame()['s'], SR.FLOOR_TOL['core']
        by = {}
        for f in feats:
            if f['properties']['kind'] == 'walkable':
                by.setdefault(f['properties']['level'], []).append(f['geometry'])
        need = [k for k in sorted(by) if holds_core(by[k], core * Y)] or [0]
    ids = {el.get('id') for el in root.iter() if isinstance(el.tag, str)}
    return [i for i in gen_ids(need, repo) if i not in ids]


def addon_problem(svg_path):
    """A report row, never a failure (no role can fix it): why `mg compose-addon` could not make the addon's files from the
    map.svg just written (addon.build), a crash of it included, or None."""
    from . import addon
    try:
        addon.build(svg_path)
    except SystemExit as e:
        return str(e)
    except Exception as e:                        # map.svg is written and good without it
        return f'{svg_path}: compose-addon crashed: {type(e).__name__}: {e}'


def render_png(svg_path, png_path, size):
    subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size), svg_path, '-o', png_path], check=True)


SHADED = 'shading'           # in the map's cache: the shading of the drawings composed last (shading), by their inputs
SHADED_KEEP = 4             # how many are kept
CODE = os.path.dirname(os.path.abspath(__file__))


@functools.cache
def shading_code():
    """A hash of the code the shading runs: compose.py, the modules of tools/mapgen it imports at its top and theirs in
    turn, and relief.py and passage.py (imported where they are used). Worked out once a process, from the files it loaded."""
    todo, seen = ['compose'], set()
    while todo:
        name = todo.pop()
        if name in seen:
            continue
        seen.add(name)
        with open(os.path.join(CODE, f'{name}.py'), encoding='utf-8') as fh:
            tree = ast.parse(fh.read())
        todo += [n for node in tree.body if isinstance(node, ast.ImportFrom) and node.level == 1
                 for n in ([node.module] if node.module else [a.name for a in node.names])]
    return hashlib.sha256(' '.join(file_hash(os.path.join(CODE, f'{n}.py')) for n in sorted(seen | {'relief', 'passage'}))
                          .encode()).hexdigest()[:16]


def shading_key(bundle, src, frame, tokens, preview, repo='.'):
    """The key of a drawing's shading: what it is worked out from (the drawing, its height maps, the frame, the tokens
    as loaded and as stored, the preview's smaller rasters), the code and the versions of the packages it runs on."""
    parts = [file_hash(src), file_hash(os.path.join(repo, TOKENS)), json.dumps(tokens, sort_keys=True),
             json.dumps(frame, sort_keys=True), f'preview={bool(preview)}', shading_code(),
             np.__version__, shapely.__version__, scipy.__version__, PIL.__version__]
    parts += [f'{n} {file_hash(os.path.join(bundle.zone, n))}' for n in sorted(os.listdir(bundle.zone))
              if n.startswith('heightmap.')]
    return hashlib.sha256('\n'.join(parts).encode()).hexdigest()[:32]


def shading(bundle, drawing, walls, frame, tokens, src, floor_all, preview, repo='.', onward=(Polygon(), ())):
    """((Heights without its rasters, the pixels under_upper changed, tone(), {'edge', 'drops': relief.py's window, PNG and greys or None}),
    whether they came from the cache). `onward`: passage.open_ways(), where the floor has no edge. Kept in
    <cache>/shading/<shading_key>.pkl, the newest SHADED_KEEP of them."""
    folder = os.path.join(bundle.cache, SHADED)
    path = os.path.join(folder, f'{shading_key(bundle, src, frame, tokens, preview, repo)}.pkl')
    got = kept_shading(path)
    if got is not None:
        return got, True
    from . import relief as RL
    heights, upper_px = heights_of(bundle, drawing, walls, frame, tokens, PREVIEW_PX if preview else None)
    toned = tone(drawing, walls, heights, frame, tokens)
    natural = [ln for el, lns in drawing.lines('walls') if 'rm-m-wall' in cls_of(el) for ln in lns]
    grey = {'edge': RL.ground_edge(shows(drawing, 'rm-f-floor_field').union(onward[0]), floor_all.union(onward[0]), [*natural, *onward[1]], tokens),
            'drops': RL.drop_shadow(drawing, heights, frame, tokens)}
    grey = {k: g and (g[0], png_uri(g[1]), g[1]) for k, g in grey.items()}     # their PNGs, made once
    heights.h = {}                                    # what comes after needs none of the rasters
    got = (heights, upper_px, toned, grey)
    keep_shading(folder, path, got)
    return got, False


def kept_shading(path):
    """The shading kept at path, or None: when there is none, and when the file is damaged or not whole (a compose
    that died while writing it, which the rename in keep_shading should rule out), so it is worked out again."""
    try:
        with open(path, 'rb') as fh:
            got = pickle.load(fh)
    except FileNotFoundError:
        return None
    except Exception as e:
        log.warning(f'compose: the kept shading {path} does not load ({type(e).__name__}: {e}); working it out again')
        return None
    if not (isinstance(got, tuple) and len(got) == 4 and isinstance(got[0], Heights)):
        log.warning(f'compose: the kept shading {path} is not one; working it out again')
        return None
    try:
        os.utime(path)                                # the newest, for SHADED_KEEP
    except OSError:
        pass
    return got


def keep_shading(folder, path, got):
    """Write the shading to a temporary file and rename it into place, so a compose at the same time reads the whole
    file or none, then drop all but the newest SHADED_KEEP. A failure costs the next compose its time, nothing else."""
    tmp = None
    try:
        os.makedirs(folder, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=folder, prefix=os.path.basename(path) + '.', suffix='.tmp')
        with os.fdopen(fd, 'wb') as fh:
            pickle.dump(got, fh, protocol=pickle.HIGHEST_PROTOCOL)
        osys.replace(tmp, path)
    except Exception as e:
        log.warning(f'compose: the shading was not kept ({type(e).__name__}: {e})')
        return
    finally:
        if tmp and os.path.exists(tmp):
            os.remove(tmp)
    old = []
    for p in glob.glob(os.path.join(glob.escape(folder), '*.pkl')):
        try:
            old.append((os.path.getmtime(p), p))
        except OSError:                               # another compose dropped it
            continue
    for _, p in sorted(old)[:-SHADED_KEEP]:
        try:
            os.remove(p)
        except OSError:
            pass


def build(bundle, repo='.', preview=False, previous=None, folder=None, png_size=None, labels=True, role='cartographer'):
    """_build, with a line in log.txt when it fails too (236's refused compose left none; 2026-12-21)."""
    t0 = time.time()
    try:
        return _build(bundle, repo, preview, previous, folder, png_size, labels, role)
    except (SystemExit, Exception) as e:
        why = ' '.join(str(e).split())[:200] or type(e).__name__
        bundle.log('compose', t0, failed=f'"{why}"', preview=preview, role=role)
        raise


def _build(bundle, repo='.', preview=False, previous=None, folder=None, png_size=None, labels=True, role='cartographer'):
    """Compose map.svg (and map.png) from the drawing and the decor. Returns the svg path, or None when there is no
    drawing. `folder` holds drawing.svg, decor.svg and labels.json (default: zones/...; with preview, the role's
    sandbox: agent-in/out, or decor-in for the drawing and decor-in/out for the decor and labels). With labels=False
    (the walkable drawing step, SPEC 16) no label is drawn, exits included, and the ornament file is left alone."""
    from . import relief as RL
    from . import passage as PA
    from . import edge as EG
    from . import paper as PR
    from . import chains, woods as W
    from . import signs as SG
    from .sandbox import folder_of
    with_labels = labels
    t0 = time.time()
    sandbox = folder_of(bundle, role)
    if preview and role == 'decorator':
        folder, decor_folder = folder or sandbox, os.path.join(folder or sandbox, 'out')
    else:
        folder = folder or (os.path.join(sandbox, 'out') if preview else bundle.zone)
        decor_folder = folder
    src = os.path.join(folder, 'drawing.svg')
    if not os.path.exists(src):
        bundle.log('compose', t0, skipped='no drawing.svg')
        return None
    final = not preview and os.path.realpath(folder) == os.path.realpath(bundle.zone)
    if final:
        MADE.forget(bundle, 'compose')
    frame = bundle.frame()
    tokens = load_tokens(repo)
    theme = PR.Theme(tokens, PR.theme_of(bundle.map, repo))
    drawing = Drawing(src, repo)
    decor_skipped = [f'drawing.svg {g}' for g in DRAWING_DROPPED
                     if any(etree.QName(el).localname not in ('desc', 'title') for el in drawing.groups.get(g, []))]
    decor_skipped += drawing.dropped
    decor = read_decor(os.path.join(decor_folder, 'decor.svg'), repo, decor_skipped)
    woods = W.take(decor)
    laid = chains.lay(decor, tokens)
    signs, sign_problems = SG.for_compose(bundle, repo, decor) if with_labels and not preview else (None, [])
    live, banner = take_live(decor), take_banner(decor)
    levels = drawing.levels
    sh = tokens['shading']['height']
    walls = walls_index(drawing, frame['s'])
    floor_all = shapely.union_all(list(drawing.floors.values())) if drawing.floors else Polygon()
    exits, exit_sides, way_fade = ways(drawing, floor_all, [ln for k in levels for ln in walls.get(k, [])], frame, tokens)
    if signs:
        way_fade = SG.end_ways(signs.signs.values(), exits, way_fade, floor_all, way_near(frame), [ln for k in levels for ln in walls.get(k, [])])
    (heights, upper_px, (tone_paths, light_paths, tone_info), grey), kept = shading(
        bundle, drawing, walls, frame, tokens, src, floor_all, preview, repo, PA.open_ways(exits, exit_sides))
    into_pits, floor_fade = ways_into_pits(drawing, exits, way_fade, floor_all, way_near(frame))
    labels_path = os.path.join(decor_folder, 'labels.json')
    labels = read_labels(labels_path) if with_labels else []

    roads = [SR.area_of([r for r in SR.element_rings(e) if r[1]], True) for e in roads_of(decor.get('decorations', []), frame['params']['theme_kind'] == 'field')]
    if roads and grey['drops']:
        win, _, dark = grey['drops']
        dark = RL.off_roads(dark, win, shapely.union_all(roads), tokens)
        grey = {**grey, 'drops': (win, png_uri(dark), dark)}
    if heights.light:
        edge = grey['edge'] and (grey['edge'][0], grey['edge'][2])
        heights.light = RL.held_light(heights.light, shapely.union_all(roads), shows(drawing, 'rm-f-floor_field'), edge, tokens)
        light_paths = [light_picture(heights.light)]
    defs = []
    lit = any(not p.startswith('<path fill="#000000"') for p in light_paths)
    if lit:
        defs.append('<mask id="rm-tone-light" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
                    + ''.join(light_paths) + '</mask>')
    defs.append(f'<clipPath id="rm-clip-floor"><path d="{D.poly_d(floor_all)}"/></clipPath>')
    clip = 'rm-clip-floor'
    covered = covered_ways(drawing)
    if not covered.is_empty:                      # no tone over them (style guide)
        clip = 'rm-clip-tone'
        defs.append(f'<clipPath id="{clip}"><path clip-rule="evenodd" d="{D.poly_d(floor_all.difference(covered))}"/></clipPath>')
    for k, g in grey.items():
        if g:
            defs.append(f'<mask id="rm-{k}" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
                        f'<image {image_at(g[0], RL.GRID)} href="{g[1]}"/></mask>')
    if grey['edge']:
        defs.append(f'<clipPath id="rm-clip-natural"><path clip-rule="evenodd" d="{D.poly_d(shows(drawing, "rm-f-floor_field"))}"/></clipPath>')
    way_sides = [ln for ln, _ in exit_sides]
    shores = strokes_of([el for g, els in [*drawing.groups.items(), *decor.items()] if g not in ('walls', 'stairs') for el in els])
    shores += strokes_of(drawing.groups.get('walls', []), NO_SHORE - {WAY_SIDE}) + way_sides
    fine = min(heights.size, 2048)                # px: the grid of its mask, no finer than the map itself, which keeps the picture small
    fade = water_fade(decor, shapely.union_all([floor_all, *(way for way, _ in exits)]), frame, tokens, fine, shores)
    if fade:
        defs.append('<mask id="rm-water-fade" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
                    f'<rect x="0" y="0" width="512" height="512" fill="#ffffff"/>'
                    f'<image {image_at(fade[0], fine)} href="{png_uri(fade[1])}"/></mask>')
    for name, fades in (('rm-way-fade', way_fade), ('rm-way-fade.floor', floor_fade if into_pits else ())):
        if fades:
            defs.append(f'<mask id="{name}" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
                        '<rect x="0" y="0" width="512" height="512" fill="#ffffff"/>'
                        + ''.join(f'<image {image_at(win, WAY_GRID)} href="{png_uri(grey)}"/>' for win, grey in fades)
                        + '</mask>')
    defs += [D.symbol(s, repo) for s in sorted(drawing.stencils() | stencils_of(decor) | stencils_of({'live': live, 'banner': banner}))]
    with open(os.path.join(repo, TOKENS_CSS), encoding='utf-8') as fh:
        css = fh.read()
    meta = {'map': frame['map'], 'zone': frame['zone'], 'map_id': frame['map_id'], **frame['record'], **({} if theme.name == PR.DEFAULT else {'theme': theme.name}),
            **({} if preview else {'vectors': V.VERSION}), 'tool': 'tools/mapgen compose', 'drawing': file_hash(src), 'tokens': file_hash(os.path.join(repo, TOKENS))}
    root = etree.fromstring(skeleton(meta, levels, css, ''.join(defs), repo).encode('utf-8'),
                            etree.XMLParser(huge_tree=True))

    def add(gid, text):
        dest = by_id(root, gid)
        for e in fragment(text):
            dest.append(e)

    add('paper.gen.fill', '<rect id="paper.fill" class="rm-f-paper" x="0" y="0" width="512" height="512"/>')
    for gid, els in drawing.groups.items():
        for n, el in enumerate(els):
            if etree.QName(el).localname not in ('desc', 'title') and not el.get('id'):
                el.set('id', f'{gid}.{n}')
    for el, _ in drawing.lines('interiors'):      # a room's outline, by its older class
        el.set('class', ' '.join('rm-m-room' if c == 'rm-m-detail' else c for c in cls_of(el)))
    lines = [f['geometry'] for f in bundle.read_features('geometry', 'features.geojson')
             if f['properties'].get('kind') == 'zone_line'] if bundle.exists('geometry', 'features.geojson') else []
    indoors, through = indoor_stairs(drawing, decor, ways_to_maps(drawing, lines, way_near(frame))), join_hidden(drawing)
    under_gold = rooms_under_gold(drawing, decor)
    rooms = room_floors(drawing)
    zone_svg = os.path.join(bundle.zone, 'map.svg')
    exits_covered = covered_exits(bundle, exits, drawing, frame, previous or zone_svg, water_of(decor))
    before = {id(el): k for k in levels for el, _ in walls.get(('all', k), [])}
    way_walls(drawing, exits, exit_sides, exits_covered, frame, frame['params']['theme_kind'] == 'field')
    grown = {k: g.buffer(0.5 * frame['s']) for k, g in drawing.floors.items()} if len(drawing.floors) > 1 else None
    walls = {('all', k): [] for k in levels}
    for el, lns in drawing.lines('walls'):        # with the sides of the ways
        walls[('all', before[id(el)] if id(el) in before else wall_level(lns, drawing.floors, frame['s'], grown))].append((el, lns))
    arrows = hand_arrows(decor)
    treads = close_treads(decor)
    coast = draw_coast(drawing, decor)
    land = land_edges(decor, floor_all, drawing, coast)
    shore = {id(el) for el, _ in coast + land}
    others = [ln for g in ('walls-hidden', 'interiors', 'buildings') for _, lns in drawing.lines(g) for ln in lns]
    others += [ln for _, lns in drawing.lines('walls-covered') for ln in lns]
    others += [ln for g, els in decor.items() if g not in ('decorations', 'stairs') for el in els for sub in el.iter()
               if isinstance(sub.tag, str) and id(sub) not in shore and etree.QName(sub).localname in SR.SHAPES
               and (g != 'water' or any(c.startswith('rm-m-') for c in cls_of(sub))) for ln in SR.lines_of(SR.element_rings(sub))]
    beside = [ln for el in decor.get('decorations', []) for sub in el.iter() if isinstance(sub.tag, str) and id(sub) not in shore      # kerbs, garden edges
              and etree.QName(sub).localname in SR.SHAPES and any(c.startswith('rm-m-') for c in cls_of(sub))
              for ln in SR.lines_of(SR.element_rings(sub))]
    tapers = RL.open_ends(drawing.lines('walls') + coast + land, others, floor_all, frame, tokens, beside,
                          shows(drawing, 'rm-f-floor_field').difference(shapely.union_all([way.buffer(LINE_NEAR) for way, _ in exits])))
    lines = drawn_lines(drawing, decor, coast, land, tapers, frame, tokens)
    place_drawing(root, drawing, tokens, walls, lines)
    for el, _ in coast + land:
        bank = uneven(el, [ln for key, ln in lines.items() if key[0] == id(el)], tokens)
        if bank is not None:
            put_after(next(els for els in decor.values() if any(el is e for top in els for e in top.iter())), el, bank)
    lowest = by_id(root, f'terrain.gen.walkable-L{levels[0]}')
    for n, el in enumerate(fragment(''.join(rooms))):
        lowest.insert(n, el)
    place_decor(root, decor)
    unreached = fade_unreached(root, tokens)
    fade_landings(root, tokens)
    roads = place_roads(root, tokens, frame['params']['theme_kind'] == 'field')
    dashed = fit_dashes(root, tokens, water_of(decor))
    if grey['edge']:
        add('terrain.gen.edge', '<rect id="ground.edge" class="rm-f-floor_edge" x="0" y="0" width="512" height="512" '
            'mask="url(#rm-edge)" clip-path="url(#rm-clip-natural)"/>')
    if grey['drops']:
        add('shading.gen.drops', f'<rect id="drops" x="0" y="0" width="512" height="512" '
            f'fill="{colour_of(tokens, tokens["shading"]["drops"]["colour"])}" mask="url(#rm-drops)" clip-path="url(#rm-clip-floor)"/>')
    if way_fade:
        outside = shapely.union_all([way for way, _ in exits]).difference(floor_all)
        for gid in ('terrain.gen.context', 'walls.gen'):
            by_id(root, gid).set('mask', 'url(#rm-way-fade.floor)' if into_pits and gid == 'terrain.gen.context' else 'url(#rm-way-fade)')
        fade_treads(by_id(root, DECOR_MAP['stairs']), [way for way, _ in exits], floor_all, way_near(frame))
        fade_tints(by_id(root, DECOR_MAP['decorations']), outside)
    if tone_paths:
        add('shading.gen.tone', f'<g id="tone" opacity="{sh["opacity"]}" clip-path="url(#{clip})">'
            + ''.join(tone_paths) + '</g>')
    if lit:
        add('terrain.gen.tone', f'<rect id="tone.light" x="0" y="0" width="512" height="512" '
            f'fill="{colour_of(tokens, sh["light"])}" opacity="{sh["light_opacity"]}" mask="url(#rm-tone-light)" '
            f'clip-path="url(#{clip})"/>')
    (holes, pits), bad_holes = place_holes(root, drawing, lines, tokens, into_pits), hole_problems(drawing)      # over the tones
    if fade:
        by_id(root, 'water.gen').set('mask', 'url(#rm-water-fade)')
        for i in coast_ends(drawing.lines('walls') + coast, tapers, decor, floor_all, fade, fine):
            for part in root.xpath('//*[@id=$a or @id=$b]', a=i, b=f'{i}.bank'):
                part.set('mask', 'url(#rm-water-fade)')
    seams = PA.carry_on(root, exits, floor_all, way_near(frame), grey['edge'], [ln for _, lns in drawing.lines('walls') for ln in lns])
    add('grid.gen', D.path('grid.lines', 'rm-m-grid', D.grid_lines()) + D.grid_letters(tokens))
    doc = ornaments(bundle, labels, repo, not preview, removed_labels(labels_path)) if with_labels else None
    items = [o for o in label_items(doc) if not signs or o['id'] not in signs.instead] if doc else []
    kinds = kind_glows(labels_path) if with_labels else {}
    glows = {o['id']: glow for o in items if (glow := G.merged(kinds.get(G.kind_of_label(o)), D.look_of(o).get('glow')))}
    if signs:
        add('labels.gen', ''.join(map(signs.number_svg, signs.signs)))
        glows |= signs.glows(tokens)
    if doc:
        name = zone_namer(repo)
        add('labels.gen', ''.join(D.label_svg(o, frame, tokens, name) for o in items) + (signs.arrow_svg(label_items(doc), frame, tokens, name) if signs else ''))
    on_sea = [] if open_sea(water_of(decor)) == [] else label_shapes(root)
    sea = sea_fade(decor, floor_all, tokens, shores, on_sea, sea_seed(bundle.map, repo))
    if sea is not None:                           # inside the other mask: the two fades multiply
        root.find('svg:defs', NS).extend(fragment('<mask id="rm-sea-fade" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
                                                  f'<image x="0" y="0" width="512" height="512" preserveAspectRatio="none" href="{png_uri(sea[0])}"/></mask>'))
        by_id(root, 'water.gen.fill').set('mask', 'url(#rm-sea-fade)')
    no_title = no_levels = no_compass = on_title = None
    if with_labels and not preview:
        from . import compass
        from . import title as T
        try:
            title = T.drawn(bundle, tokens, repo)
            if title is not None:
                by_id(root, 'ornaments.gen').append(title[0])
                next(root.iter('{*}mapgen')).set('level', title[1])      # levels.late reads it
                no_levels = title[2]
        except (SystemExit, Exception) as e:      # a map is finished without a title too, and no role can mend title.json
            no_title = f'{type(e).__name__}: {e}'
        try:
            rose = compass.drawn(bundle, tokens, repo, title=None if no_title else T.standing(bundle, repo))
            if rose is not None:
                by_id(root, 'ornaments.gen').append(rose[0])
                on_title = rose[1]
        except (SystemExit, Exception) as e:
            no_compass = f'{type(e).__name__}: {e}'
    if signs:
        signs.lay(root, tokens, fragment)
    hidden = set() if preview else hidden_ids(bundle.map, repo)
    under = PA.thin_under(root, tokens, hidden)
    trees, tree_symbols = W.fill(root, woods, tokens, zlib.crc32(str(frame['map']).encode()), repo) if woods else ([], [])
    root.find('svg:defs', NS).extend(fragment(''.join(tree_symbols)))
    standing = W.stand(root, trees, tokens, hidden)
    texts = [e for e in by_id(root, 'labels.gen') if isinstance(e.tag, str) and etree.QName(e).localname == 'text']
    tinted = tinted_labels(root, texts, tokens) if texts else []
    jumps, bad_jumps = place_jumps(root, bundle, tokens, repo) if with_labels and not (preview and role == 'cartographer') else (0, [])
    settle_glows(root, tokens, kinds)
    dark = banner_ground(root, banner, tokens)
    on_dark = [(u, d) for u, d in zip(banner, dark) if d.any()]
    halos, symbols = halo(root, tokens, tinted, hidden, not preview, glows, *(zip(*on_dark) if on_dark else ()))
    glow_labels(root, tokens, tinted, glows)
    light_under(root, tokens, hidden)
    AF.fade(root, tokens, hidden)
    place_live(root, live)                        # last: nothing else may know of them
    place_banner(root, banner, tokens, dark)

    copied, missing = {'art': [], 'layers': [], 'defs': [], 'namedview': False}, []
    if not preview:
        prev = previous if previous is not None else (zone_svg if os.path.exists(zone_svg) else None)
        if prev:
            copied = carry_over(root, EG.off(etree.parse(prev, etree.XMLParser(huge_tree=True)).getroot()),
                                {lid for lid, _ in layer_ids(repo)})
        missing = apply_hidden(root, hidden)
        shades = {f'rm-{k}': [V.Shade(g[2] / 255, RL.GRID, g[0])] for k, g in grey.items() if g}
        shades['rm-way-fade'] = [V.Shade(g / 255, WAY_GRID, win) for win, g in way_fade]
        if into_pits:
            shades['rm-way-fade.floor'] = [V.Shade(g / 255, WAY_GRID, win) for win, g in floor_fade]
        shades |= {k: [v] for k, v in (('rm-tone-light', heights.light), ('rm-water-fade', fade and V.Shade(fade[2], fine, fade[0])),
                                       ('rm-sea-fade', sea and V.Shade(sea[1], SEA_GRID)), *symbols.items()) if v}
        V.add(root, {**shades, 'ways': seams}, tokens)            # last: from what is there, hidden or not
    cut = end_at_grid(root, tokens)               # after them: the addon's lines go on
    chosen = {i for e in root.iter() if isinstance(e.tag, str) and G.CHOSEN.search(i := e.get('id') or '')}
    PR.recolour(root, theme, {*copied['layers'], *copied['defs'], *chosen})       # of all that is there by now
    if not preview:                               # the roles see flat paper
        PR.lay(by_id(root, 'texture.gen'), theme.name)
    contract = contract_missing(root, bundle, levels, repo)
    size = png_size or (PREVIEW_PX if preview else frame['grid'])
    if preview:
        os.makedirs(os.path.join(sandbox, 'preview'), exist_ok=True)
        png_path = os.path.join(sandbox, 'preview', 'map.png')
        svg_path = os.path.join(sandbox, 'preview', 'map.svg')     # for `ximap ... --maps map` at any zoom
        tmp = svg_path + '.tmp'
        etree.ElementTree(root).write(tmp, xml_declaration=True, encoding='UTF-8')
        osys.replace(tmp, svg_path)
        render_png(svg_path, png_path, size)
        out = png_path
    else:
        svg_path = zone_svg
        tmp = svg_path + '.tmp'
        etree.ElementTree(root).write(tmp, xml_declaration=True, encoding='UTF-8')
        osys.replace(tmp, svg_path)
        render_png(svg_path, os.path.join(bundle.zone, 'map.png'), size)
        if EG.torn(bundle.map, repo):             # after the picture that the checks look at
            EG.lay(root, tokens, theme, repo)
            etree.ElementTree(root).write(tmp, xml_declaration=True, encoding='UTF-8')
            osys.replace(tmp, svg_path)
        out = svg_path
    info = {'preview': preview, 'role': role, 'decor': sum(len(v) for v in decor.values()),
            'decor_skipped': decor_skipped, 'copied': copied, 'hidden_missing': missing,
            'contract_missing': contract, 'addon_problem': None if preview else addon_problem(svg_path), 'paper_problem': None if preview else PR.missing(theme.name, repo), 'title_problem': no_title, 'level_problem': no_levels, 'compass_problem': no_compass, 'compass_on_title': on_title, 'sign_problems': sign_problems, 'signs': len(signs.signs) if signs else 0, 'tone': tone_info, 'labels': len(labels), 'levels': levels,
            'height_range': [round(heights.lo, 2), round(heights.hi, 2)], 'main_floor': round(heights.main, 2),
            'tone_points': {k: round(v, 2) for k, v in heights.points.items()}, 'tone_set': sorted(drawing.tone[0]),
            'tone_notes': heights.notes, 'tone_from_upper_px': upper_px, 'heights_taken_out_px': heights.bared,
            'ways': len(way_fade), 'ways_covered': sum(c is not None for c in exits_covered), 'dashed': dashed, 'holes': holes, 'pits': pits, 'ways_into_pits': len(into_pits), 'hole_problems': bad_holes, 'thin_under': under, 'treads_indoors': indoors, 'drawn_through': through, 'trees': len(trees), 'standing': standing, 'chains': laid, 'hand_arrows': arrows, 'roads': roads, 'halos': halos, 'live': len(live), 'banner': len(banner), 'jumps': jumps, 'jump_problems': bad_jumps, 'labels_on_tint': len(tinted), 'unreached': unreached, 'sea': sea is not None, 'coast': len(coast), 'land_edges': len(land), 'ended_at_grid': cut, 'treads_added': treads, 'rooms_under_gold': under_gold, 'room_floors': len(rooms), 'tapered_ends': sum(bool(e) for v in tapers.values() for e in v),
            'ground_edge': bool(grey['edge']), 'drop_shadow': bool(grey['drops'])}
    bundle.write_json(info, 'compose', 'preview.json' if preview else 'compose.json')
    if final:
        MADE.record(bundle, 'compose', [svg_path])
    bundle.log('compose', t0, preview=preview, levels=len(levels), regions=tone_info['regions'],
               shapes=tone_info['shapes'], labels=len(labels), art=len(copied['art']),
               **({'tone_from_upper_px': upper_px} if upper_px else {}), **({'shading': 'kept'} if kept else {}))
    return out
