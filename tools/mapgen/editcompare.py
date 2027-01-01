"""The other pictures of a map that the map editor can show against ours (docs/mapgen/EDITOR.md, "Comparing"). Our own code.

Four kinds: the game map, the hand-drawn map, the texture map and the height map. `offers` says which of them this computer has of a map,
where each lies on ours, and why one is not there. `picture` gives the file of one. Nothing is rendered for it and nothing is written: a
picture is read where it is, and what has to be decoded or made smaller stays in memory.

**Where a picture lies** is in px of the 2048 px map, [x, y, width, height]:
- texture map and height map: rendered in the map's own frame (frame.json), so they fill it. One in another scale is left out;
- game map: the map's frame is that of the game's record, so it fills it too, moved by the shift that `refs` measures, as `ximap` does.
  A map with a frame of ours has no game map (SPEC 32);
- hand-drawn map: placed as the old addon placed the player on it. Its metadata gives some maps a transform (`bounds`); where it gives
  none, the picture lies in the frame of the game's record. Where there is neither, nobody knows its place, and it is left out.

The hand-drawn maps are in the folder `handDrawnMaps` of local.settings.json. Which file is a map's is the `image` in zones/<zone>/zone.json.
"""
import functools
import io
import logging
import math
import os
import re
import threading

from PIL import Image

from . import config, imgio, made, zonefile
from .frame import zone_doc

log = logging.getLogger('mapgen.edit')

SIDE = 2048                     # px of the map, as everywhere in the editor
LARGE = 4096                    # a texture map is made this small, or a little larger
FOLDER = 'handDrawnMaps'        # the key of local.settings.json
WHOLE = [0, 0, SIDE, SIDE]
TYPES = {'.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg'}

_one = threading.Lock()         # a large texture map takes seconds and a core: one at a time


class Missing(Exception):
    """Why this computer does not have a picture of this map, as a sentence for a person."""


# ---- the game map -----------------------------------------------------------------------------------------------------------

@functools.lru_cache(1)
def _client(root):
    from tools.gatherers.dat import Client
    return Client(root)


@functools.lru_cache(8)
def _decoded(path, mtime):
    from . import refs
    with open(path, 'rb') as fh:
        return refs.decode_map_dat(fh.read())


@functools.lru_cache(64)
def _shift(key, repo, path, mtime, walkable):
    from . import refs
    from .bundle import Bundle
    return refs.client_shift(Bundle(key, repo), _decoded(path, mtime))


def _game_file(bundle):
    """(the DAT of the map's game map, when it changed) in the game's own folder."""
    root = os.environ.get('FFXI_DIR') or config.local(bundle.repo, 'ffxi_dir')
    if not root:
        raise Missing('It is not in the work folder, and local.settings.json does not say where the game is (ffxi_dir).')
    try:
        path = _client(root).path(bundle.frame()['record']['file_id'])
        return path, os.stat(path).st_mtime_ns
    except (OSError, TypeError):
        raise Missing('It is not in the work folder, and the game is not where local.settings.json says (ffxi_dir).') from None


def _kept_game(bundle):
    """The sidecar of the game map in the work root, None when there is none of the map's record."""
    side = imgio.sidecar(bundle.cache, 'gamemap')
    fits = side and side.get('source', {}).get('file_id') == bundle.frame()['record']['file_id']
    return side if fits and os.path.exists(os.path.join(bundle.cache, 'gamemap.webp')) else None


def _game(bundle):
    if bundle.frame()['record']['file_id'] is None:
        raise Missing('The game has no map of this place in the frame that ours has.')
    side = _kept_game(bundle)
    if side:
        shift = (side.get('shift') or {}).get('px_2048')
    else:
        path, mtime = _game_file(bundle)
        walkable = os.path.join(bundle.zone, 'walkable.geojson')
        shift = _shift(bundle.map, bundle.repo, path, mtime, os.path.exists(walkable) and os.stat(walkable).st_mtime_ns)
    dx, dy = shift or (0, 0)
    note = f'Moved by {-dx}, {-dy} px, the shift that mapgen measured.' if dx or dy else ''
    return [{'id': 'map', 'name': '', 'at': [-dx, -dy, SIDE, SIDE], 'note': note}]


def _game_picture(bundle, _):
    """Without its alpha, as the other tools read it: the game keeps half of it, and the page would shine through."""
    if _kept_game(bundle):
        img = Image.open(os.path.join(bundle.cache, 'gamemap.webp'))
    else:
        img = Image.fromarray(_decoded(*_game_file(bundle)))
    out = io.BytesIO()
    img.convert('RGB').save(out, 'PNG', compress_level=1)
    return out.getvalue(), 'image/png'


# ---- the hand-drawn map -----------------------------------------------------------------------------------------------------

def _drawn_file(bundle):
    folder = config.local(bundle.repo, FOLDER)
    if not folder:
        raise Missing(f'local.settings.json names no folder of hand-drawn maps ({FOLDER}).')
    folder = os.path.join(bundle.repo, os.path.expanduser(folder))
    if not os.path.isdir(folder):
        raise Missing(f'The folder of hand-drawn maps in local.settings.json ({FOLDER}) is not there.')
    name = zonefile.entry(bundle.map, bundle.repo).get('image')
    if not name:
        raise Missing('There is no hand-drawn map of this one.')
    path = os.path.join(folder, name)
    if os.path.basename(name) != name or os.path.splitext(name)[1] not in TYPES or not os.path.isfile(path):
        raise Missing('The folder of hand-drawn maps has no picture of this one.')
    return path


def transform(frame, entry):
    """(map units per yalm, off_x, off_y) of the hand-drawn map, by the old addon's `entry` of it, or None when it has none. Of several,
    for rooms at several places of the zone, it is the one for the place nearest the middle of our map."""
    r, s = frame['record'], frame['s']
    x, n = (256 + r['off_x']) / s, -(256 + r['off_y']) / s

    def away(b):
        out = lambda v, lo, hi: 0 if lo is None or hi is None else max(lo - v, v - hi, 0)
        return math.hypot(out(x, b.get('x1'), b.get('x2')), out(n, b.get('y1'), b.get('y2')))
    have = [b for b in (entry or {}).get('bounds') or [] if all(b.get(k) is not None for k in ('scale', 'x_offset', 'y_offset')) and b['scale']]
    if not have:
        return None
    b = min(have, key=away)
    return 2 * b['scale'], -2 * b['x_offset'], -2 * b['y_offset']        # the addon works in halves of map units


def placed(frame, scale, off_x, off_y):
    """Where a picture of 512 x 512 map units in another frame lies on the map, in px."""
    r, k, px = frame['record'], frame['s'] / scale, SIDE / 512
    return [round(v, 2) for v in ((off_x * k - r['off_x']) * px, (off_y * k - r['off_y']) * px, SIDE * k, SIDE * k)]


def _old_entry(bundle):
    """What the old addon says of the map's hand-drawn picture. Two maps of the game can share one, and each may have its own entry."""
    zone, mid = (int(v) for v in bundle.map.split('/'))
    try:
        maps = zone_doc(zone, bundle.repo)['maps']
    except FileNotFoundError:
        return None
    image = zonefile.entry(bundle.map, bundle.repo)['image']
    mine = [m for m in maps if m.get('bg') == image]
    return next((m for m in mine if mid in (m['id'] if isinstance(m.get('id'), list) else [m.get('id')])), mine[0] if mine else None)


def _shared(bundle):
    """Whether another map of the zone has the same hand-drawn picture."""
    image = zonefile.entry(bundle.map, bundle.repo)['image']
    return sum(m.get('image') == image for m in zonefile.load(bundle.map.split('/')[0], bundle.repo)['maps']) > 1


def _drawn(bundle):
    _drawn_file(bundle)
    frame = bundle.frame()
    how = transform(frame, _old_entry(bundle))
    if how and frame['record']['file_id'] is not None and _shared(bundle) and placed(frame, *how) != WHOLE:
        raise Missing('There is one for this map and another together, and nothing says for certain where it lies on this one.')       # 205/18
    if how is None and frame['record']['file_id'] is None:
        raise Missing('There is one, but nothing says where it lies on this map, which has a frame of our own.')
    at = placed(frame, *how) if how else WHOLE
    if not all(at[i] <= SIDE / 2 <= at[i] + at[i + 2] for i in (0, 1)):          # 275/2: zone.json links a picture of other rooms
        raise Missing('There is one, but it shows another part of the zone.')
    return [{'id': 'map', 'name': '', 'at': at, 'note': ''}]


# ---- the texture map and the height map ---------------------------------------------------------------------------------------

def _levels(folder, name):
    """[(level, sidecar)] of the pictures <name>.L<k> in a folder, the lowest level first."""
    found = [re.fullmatch(rf'{name}\.L(\d+)\.json', n) for n in (os.listdir(folder) if os.path.isdir(folder) else ())]
    return [(k, imgio.sidecar(folder, f'{name}.L{k}')) for k in sorted(int(m[1]) for m in found if m)]


def _texture(bundle):
    frame, got = bundle.frame(), [(f'L{k}', f'Level {k}', side) for k, side in _levels(bundle.cache, 'texturemap')]
    full = imgio.sidecar(bundle.cache, 'texturemap.full')
    got += [('full', 'With roofs', full)] if full else []
    if not got:
        raise Missing('The work folder has none of this map. Only mapgen makes one, when it sets the map up.')
    fits = [(i, name) for i, name, side in got if math.isclose(side['px_per_yalm'] * 512 / side['size'][0], frame['s'], rel_tol=1e-3)]
    if not fits:
        raise Missing('The one in the work folder was made in another frame than the map has now.')
    old = made.holds(bundle, 'refs', [os.path.join(bundle.cache, 'gamemap.json')])
    note = 'The frame file of the map was written again since it was made, so it may lie a little beside it.' if old else ''
    return [{'id': i, 'name': name, 'at': WHOLE, 'note': note} for i, name in fits]


@functools.lru_cache(12)
def _small(folder, name, mtime):
    out = io.BytesIO()
    imgio.reduced(folder, name, LARGE).save(out, 'JPEG', quality=90)
    return out.getvalue()


def _texture_picture(bundle, floor):
    name = f'texturemap.{floor}'
    with _one:
        return _small(bundle.cache, name, os.stat(os.path.join(bundle.cache, f'{name}.json')).st_mtime_ns), 'image/jpeg'


def _height(bundle):
    got = [(k, side) for k, side in _levels(bundle.zone, 'heightmap') if os.path.exists(os.path.join(bundle.zone, f'heightmap.L{k}.webp'))]
    if not got:
        raise Missing('This map has no height map.')
    say = lambda h: f'Black is {h["min"]:.1f} yalms high, white {h["max"]:.1f}.'
    return [{'id': f'L{k}', 'name': f'Level {k}', 'at': WHOLE, 'note': say(side['height'])} for k, side in got]


def _height_picture(bundle, floor):
    return _file(os.path.join(bundle.zone, f'heightmap.{floor}.webp'))


# ---- what the server asks -----------------------------------------------------------------------------------------------------

def _file(path):
    with open(path, 'rb') as fh:
        return fh.read(), TYPES[os.path.splitext(path)[1]]


# {id: (name, the floors that there are, the picture of one)}
KINDS = {'game': ('Game map', _game, _game_picture), 'drawn': ('Hand-drawn map', _drawn, lambda b, _: _file(_drawn_file(b))),
         'texture': ('Texture map', _texture, _texture_picture), 'height': ('Height map', _height, _height_picture)}


def _floors(bundle, kind):
    """([floor], why there is none). A file that cannot be read takes only its own kind away."""
    try:
        return KINDS[kind][1](bundle), None
    except (Missing, config.Bad) as e:
        return [], str(e)
    except Exception as e:
        log.warning('%s: its %s cannot be read: %s', bundle.map, KINDS[kind][0].lower(), type(e).__name__)
        return [], 'It is there, but it cannot be read.'


def offers(bundle):
    """[{id, name, floors: [{id, name, at, note}], why}] of the four kinds; `why` a sentence where there are no floors, else None."""
    return [{'id': k, 'name': name, 'floors': floors, 'why': why} for k, (name, _, _) in KINDS.items() for floors, why in [_floors(bundle, k)]]


def picture(bundle, kind, floor):
    """(bytes, MIME type) of a picture that `offers` has, else None."""
    if kind not in KINDS or not any(f['id'] == floor for f in _floors(bundle, kind)[0]):
        return None
    return KINDS[kind][2](bundle, floor)
