"""The compass of a map (SPEC 45): the rose of the hand-drawn maps, north up.

    python -m tools.mapgen compass <map or zone> ...      finds the compass's place on each finished map and writes compass.json
    python -m tools.mapgen compass --finished [--dry]     on every finished map; --dry only says what it would write

As the title (title.py): a run finds the place just before it composes the finished map, after the title's, and `drawn` is what
compose puts into ornaments.gen. The title never moves for the compass. zones/<zone>/<id>/compass.json, in px of the 2048 px map:

    {"format": "remapster-compass/1", "units": "px", "generated": {"place": "bottom right", "at": [1728, 1728], "size": 1}, "by_hand": {}}

- `at` is the middle of its circle. `size`: 1, or one of the smaller SIZES where nothing is free for that.
- `by_hand` is the editors': any of HAND. It goes first, and the step never changes it.
- What they leave open is the step's: a place by hand without a size gets the largest that is free there.
- With no compass `generated` has a `why`. The zones of WITHOUT get none, unless `by_hand` says something: a place, a size, or
  only "hidden": false. The step then finds what is left open, so run it before compose.

The shape is assets/ornaments/compass.svg, which says itself how it is used. North is up on every map: a map's frame only scales and
moves the game's x and north (frame.project).
"""
import os

import shapely
from lxml import etree
from shapely.geometry import box

from . import title as T
from .bundle import Bundle

FILE = 'compass.json'
FORMAT = 'remapster-compass/1'
SHAPE = 'assets/ornaments/compass.svg'
HAND = ('place', 'at', 'size', 'hidden')
SIZES = 1, 0.8, 0.7, 0.6
# Its middle in px, the best first: a crossing of the grid's lines, which run through its points, as on the hand-drawn maps. Of 375 of
# those, 302 have it at the bottom right and 68 at the bottom left (docs/ornaments/survey.md).
PLACES = {'bottom right': (1728, 1728), 'bottom left': (320, 1728), 'top left': (320, 320), 'top right': (1728, 320)}
FAR = 'far '                       # and for each of them one as far into the corner as it may stand, where it is not free

# The zones whose hand-drawn maps have no compass (docs/ornaments/survey.md), so mapgen gives theirs none (Akaden, 2026-12-24). After
# a change here: compass, compose and picture for the maps of the zone. The cloisters' hand-drawn maps are unfinished ones, without a
# title too, so it may be no choice there. To give them a compass, take their two lines out.
WITHOUT = {
    16: 'Promyvion - Holla', 18: 'Promyvion - Dem', 20: 'Promyvion - Mea', 22: 'Promyvion - Vahzl',
    38: 'Apollyon',
    182: 'Walk of Echoes', 279: 'Walk of Echoes [P2]', 298: 'Walk of Echoes [P1]',
    201: 'Cloister of Gales', 202: 'Cloister of Storms', 203: 'Cloister of Frost',
    207: 'Cloister of Flames', 209: 'Cloister of Tremors', 211: 'Cloister of Tides',
}


class Compass:
    """assets/ornaments/compass.svg, read once."""

    def __init__(self, repo='.'):
        root, part = T.parts(repo, SHAPE, ('compass', 'ring'))
        page = [float(v) for v in root.get('viewBox').replace(',', ' ').split()]
        ring, all_ = T.bounds(part['ring'], SHAPE), T.bounds(part['compass'], SHAPE)
        if not box(page[0], page[1], page[0] + page[2], page[1] + page[3]).covers(box(*all_)):
            raise SystemExit(f'{SHAPE}: the compass goes past its page. Make the page as large as what is drawn')
        self.x, self.y = (ring[0] + ring[2]) / 2, (ring[1] + ring[3]) / 2
        self.room = page[0] - self.x, page[1] - self.y, page[0] + page[2] - self.x, page[1] + page[3] - self.y      # round its middle
        if any(a.get('transform') for a in part['compass'].iterancestors()):       # a layer moved in Inkscape: its transform would be lost
            raise SystemExit(f'{SHAPE}: the layer round the compass was moved or sized. Move the group "compass" itself')
        self.body = T.body(part['compass'])

    def box_at(self, at, size):
        return [round(at[i % 2] + v * size) for i, v in enumerate(self.room)]

    def spots(self, size):
        """{place: at} of the compass at a size, the best first."""
        lo, hi = T.FIELD
        x0, y0, x1, y1 = (v * size for v in self.room)
        far = {FAR + n: (round(hi - x1 if x > 1024 else lo - x0), round(hi - y1 if y > 1024 else lo - y0)) for n, (x, y) in PLACES.items()}
        return {n: list(at) for n, at in {**PLACES, **far}.items()}

    def drawn(self, at, size, px_per_unit=4):
        """The compass as one group in the map's units."""
        k = size / px_per_unit
        x, y = at[0] / px_per_unit - self.x * k, at[1] / px_per_unit - self.y * k
        out = etree.Element(T.SVG + 'g', id='compass', transform=f'matrix({k:g} 0 0 {k:g} {x:.8g} {y:.8g})')
        out.append(self.body)
        return out


def place(compass, mask, hand=None):
    """{place, at, size}: the first that is free in `mask`, the largest first, of what the editors leave open; {'why'} when none
    is. A place of theirs is taken in any case, at the largest size when none is free there."""
    hand, first = hand or {}, None
    for size in (hand['size'],) if hand.get('size') else SIZES:
        spots = compass.spots(size)
        if hand.get('at') or hand.get('place'):
            spots = {hand.get('place') or 'by hand': hand.get('at') or spots[hand['place']]}
            first = first or {'place': next(iter(spots)), 'at': next(iter(spots.values())), 'size': size}
        for name, at in spots.items():
            if T.free(mask, compass.box_at(at, size)):
                return {'place': name, 'at': at, 'size': size}
    if first:
        return first
    return {'why': f'no corner is free for it, at {size:.0%} neither'}


def read(bundle):
    """compass.json, or None. SystemExit names what is wrong in what an editor wrote."""
    return T.read_json(os.path.join(bundle.zone, FILE), HAND, [f + n for f in ('', FAR) for n in PLACES])


def build(bundle, repo='.', dry=False):
    """compass.json of a map with a drawing, by what is on the map and where its title stands. Returns the line that says what it
    did, None for a map without a drawing."""
    if not os.path.exists(os.path.join(bundle.zone, 'drawing.svg')):
        return None
    hand = (read(bundle) or {'by_hand': {}})['by_hand']
    zone = WITHOUT.get(int(bundle.map.split('/')[0]))
    compass, there, title = Compass(repo), T.obstacles(bundle, repo), T.standing(bundle, repo)
    if title:
        there = shapely.union_all([there, box(*[v / 4 for v in title[0].box_at(*title[1:])])])
    mask = T.taken(there)
    got = {'why': f'the hand-drawn maps of {zone} have none'} if zone and (hand.get('hidden') or not hand) else place(compass, mask, hand)
    if hand.get('hidden'):
        line = 'no compass: hidden by hand'
    elif 'why' in got:
        line = f'no compass: {got["why"]}'
    else:
        line = f'compass: {got["place"]}' + (f', at {got["size"]:.0%} of its size' if got['size'] != 1 else '')
        line += '' if T.free(mask, compass.box_at(got['at'], got['size'])) else '; it covers something there'
    if not dry:
        bundle.write_json({'format': FORMAT, 'units': 'px', 'generated': got, 'by_hand': hand}, FILE)
    return line


def drawn(bundle, tokens, repo='.', title=None):
    """(the compass as compose draws it, by compass.json, what is wrong with its place or None); None for a map without one.
    `title`: title.standing's, for a title that was moved after the compass got its place."""
    doc = read(bundle)
    if not doc or doc['by_hand'].get('hidden'):
        return None
    compass, hand, found = Compass(repo), doc['by_hand'], doc.get('generated', {})
    size = hand.get('size') or found.get('size') or 1
    name = hand.get('place') or (found.get('place') if hand.get('size') else None)       # another size stands elsewhere in its corner
    at = hand.get('at') or compass.spots(size).get(name) or found.get('at')
    if not at:
        return None
    on_title = title and box(*compass.box_at(at, size)).intersects(box(*title[0].box_at(*title[1:])))
    wrong = f'mapgen compass {bundle.map} finds it another place, unless by_hand gives it this one' if on_title else None
    return compass.drawn(at, size, tokens['units']['px_per_map_unit']), wrong


def main(argv):
    keys, dry = T.asked(argv, 'compass')
    return T.tell('compass', ((k, *T.tried('compass', lambda: build(Bundle(k), dry=dry))) for k in keys))
