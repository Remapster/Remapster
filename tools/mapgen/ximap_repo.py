"""What `ximap` (agent/ximap.py, SPEC 26) can draw only in the repository: who made each shape of the composed map
(`roles`), and the surveyor's layers as one picture (the layer `merged`), which needs the floor the agents do not get."""
import json
import os
import re

import numpy as np

from . import compose, edge, imgio, levels, paper
from . import made as MADE
from .bundle import file_hash

from .agent.ximap import MAKERS   # noqa: E402  each maker's colour (one table for the repository and the sandbox)

NEAR = 1.0                        # yalm round a layer's target floor still taken from that layer (railings, walls)
INK, PALE = 0.2, 0.95             # the luminance that becomes the full colour, and the one that becomes white


def _ximap():
    import sys
    for name in ('__main__', 'ximap', 'tools.mapgen.agent.ximap'):
        m = sys.modules.get(name)
        if m is not None and hasattr(m, 'Picture') and hasattr(m, 'TYPES'):
            return m
    raise RuntimeError('ximap_repo is used by ximap only')




# ---- merged: the surveyor's layers as one picture ------------------------------------------------------------------------

def check_merged(place):
    x = _ximap()
    b = place.bundle
    if not os.path.exists(os.path.join(b.zone, 'trim.json')):
        raise x.Missing(f'no {place.show(os.path.join(b.zone, "trim.json"))}', place.step('trim.json'))
    if not os.path.exists(os.path.join(b.cache, 'nav', 'reach.npz')):
        raise x.Missing(f'no {place.show(os.path.join(b.cache, "nav", "reach.npz"))}', place.step('reach.npz'))
    for name in layer_names(place):
        for kind in ('heightmap', 'texturemap'):
            place.raster(f'{kind}.{name}')


def layer_names(place):
    with open(os.path.join(place.bundle.zone, 'trim.json'), encoding='utf-8') as fh:
        return [lay['name'] for lay in json.load(fh)['trims']]


def choose(target, has):
    """Which layer each pixel shows: per layer (in trim.json's order) `target`, its highest target floor there in yalm
    (NaN for none), and `has`, where its picture has a surface. The layer with the highest target floor that has a
    surface, else the first that has one; -1 for none."""
    out = np.full(has[0].shape, -1, np.int8)
    best = np.full(has[0].shape, -np.inf, np.float32)
    for k, (t, ok) in enumerate(zip(target, has)):
        h = np.where(ok & np.isfinite(t), t, -np.inf)
        take = h > best
        out[take], best[take] = k, h[take]
    for k, ok in enumerate(has):
        out[(out < 0) & ok] = k
    return out


def target_heights(bundle, trim, size):
    """Per layer, the highest target floor on a size x size grid, widened by NEAR yalm; NaN where it has none."""
    from scipy import ndimage
    from . import extract
    sp = extract.floor_spans(bundle, trim)
    k = size / 512
    reach = max(1, int(round(NEAR * bundle.frame()['s'] * k)))
    out = []
    for lay in trim['trims']:
        m = extract.targets(lay, sp)
        row, col = (np.clip((sp[a][m] * k).astype(int), 0, size - 1) for a in 'vu')
        a = np.full((size, size), -np.inf, np.float32)
        np.maximum.at(a, (row, col), sp['h'][m].astype(np.float32))
        a = np.where(np.isfinite(a), a, ndimage.maximum_filter(a, 2 * reach + 1))
        out.append(np.where(np.isfinite(a), a, np.nan))
    return out


def merged(view):
    """(heights over the view's box, {layer: where it shows}): each point from the layer whose own target floor is
    highest there (trim.json's `target`, the rule `extract` uses), up to NEAR yalm round that floor, elsewhere from
    the first layer that has something there. So galleries, bridges and upper rooms show over the street."""
    place = view.place
    with open(view.use(os.path.join(place.bundle.zone, 'trim.json')), encoding='utf-8') as fh:
        trim = json.load(fh)
    names = [lay['name'] for lay in trim['trims']]
    for n in names:
        view.use(place.file_of(f'heightmap.{n}'))
    whole = [imgio.read_height(place.raster(f'heightmap.{n}'), f'heightmap.{n}')[0] for n in names]
    size = whole[0].shape[0]
    pick = choose(target_heights(place.bundle, trim, size), [np.isfinite(h) for h in whole])
    x0, y0, x1, y1 = view.box
    k = size / 2048
    cols = np.floor((x0 + (np.arange(view.size[0]) + 0.5) / view.zoom) * k).astype(int)
    rows = np.floor((y0 + (np.arange(view.size[1]) + 0.5) / view.zoom) * k).astype(int)
    inside = ((rows >= 0) & (rows < size))[:, None] & ((cols >= 0) & (cols < size))[None, :]
    here = np.where(inside, pick[np.clip(rows, 0, size - 1)][:, np.clip(cols, 0, size - 1)], -1)
    heights = np.full(here.shape, np.nan, np.float32)
    masks = {}
    for i, n in enumerate(names):
        masks[n] = here == i
        heights[masks[n]] = view.heights(n)[masks[n]]
    return heights, masks


# ---- roles: who drew what ------------------------------------------------------------------------------------------------

def maker_of(gid):
    """Who filled a group of map.svg: compose's own tables say where it puts each group of drawing.svg and decor.svg.
    None for a group that only holds others; labels.gen is mixed (`role_svg`)."""
    if gid.endswith('.art'):
        return 'by hand'
    if gid.startswith('thin.'):                   # its lighter lines, under the walls (passage.thin_under)
        return maker_of(gid[5:])
    if gid == 'walls.gen.thin':
        return None
    if gid in (*compose.DECOR_MAP.values(), 'water.gen.edge', 'terrain.gen.roads', 'decorations.gen.stencils.standing', compose.LIVE_GROUP, compose.BANNER_GROUP):
        return 'decorator'
    if gid in compose.GROUP_MAP.values() or gid.startswith(('terrain.gen.walkable-L', 'walls.gen.L')):
        return 'cartographer'
    layer, _, rest = gid.partition('.gen')
    if layer in compose.GEN_GROUPS and (rest.startswith('.') or layer in ('grid', 'ornaments')):
        return 'compose'
    return None


def filter_id(maker):
    return 'maker-' + maker.replace(' ', '-')


def role_svg(svg, labels):
    """map.svg with every group tinted by its maker, as text. `labels` is the decorator's labels.json; the other texts
    (the exits with their arrows) are compose's."""
    from lxml import etree
    root = edge.off(compose.V.without(etree.parse(svg, etree.XMLParser(huge_tree=True)).getroot()))
    ns = compose.SVG
    own = {compose.agent_ornament(lab)['id'] for lab in labels}
    own |= {f'{i}.{part}' for i in own for part in ('leader', 'arrow')}
    defs = etree.SubElement(root, f'{ns}defs')
    for name, rgb in MAKERS.items():
        f = etree.SubElement(defs, f'{ns}filter', {'id': filter_id(name), 'filterUnits': 'userSpaceOnUse', 'x': '0',
                                                   'y': '0', 'width': '512', 'height': '512',
                                                   'color-interpolation-filters': 'sRGB'})
        rows = []
        for v in rgb:
            k = (1 - v / 255) / (PALE - INK)
            rows.append(f'{0.2126 * k:.5f} {0.7152 * k:.5f} {0.0722 * k:.5f} 0 {v / 255 - INK * k:.5f}')
        etree.SubElement(f, f'{ns}feColorMatrix', {'type': 'matrix', 'values': ' '.join(rows) + ' 0 0 0 1 0'})
    for g in list(root.iter(f'{ns}g')):
        gid = g.get('id') or ''
        if gid == 'labels.gen':
            for held in [e for e in g if (e.get('id') or '').startswith(('labels.text', 'labels.on-tint', 'labels.glow'))]:     # tinted without the glow
                g.extend(list(held))
                g.remove(held)
            for name in ('compose', 'decorator'):
                part = [e for e in g if (e.get('id') in own) == (name == 'decorator')]
                box = etree.Element(f'{ns}g', {'filter': f'url(#{filter_id(name)})'})
                box.extend(part)
                if part:
                    g.append(box)
        elif len(g) and maker_of(gid):
            g.set('filter', f'url(#{filter_id(maker_of(gid))})')
    return etree.tostring(root, encoding='unicode')


def whole(text):
    """A map.svg as text without its torn edge (SPEC 49): the pictures of ximap are for looking at the map. A sandbox's has none."""
    from lxml import etree
    if not edge.drawn(text[:4096]):
        return text
    return etree.tostring(edge.off(etree.fromstring(text.encode('utf-8'), etree.XMLParser(huge_tree=True))), encoding='unicode')


def roles(view):
    x = _ximap()
    path = view.use(view.place.svg('map.svg'))
    view.used['map.svg'] = path
    box = os.path.dirname(os.path.dirname(path))       # a preview's labels are its sandbox's
    found = (os.path.join(box, 'out', 'labels.json') if os.path.basename(box) == 'decor-in'
             else os.path.join(view.place.bundle.zone, 'labels.json'))
    labels = compose.read_labels(view.use(found)) if os.path.exists(found) else []
    img = view.paint(x.rsvg(x.viewport(role_svg(path, labels), view.box, view.size), view.size))
    px = np.asarray(img).astype(int)
    return x.Picture(img, ', '.join(MAKERS), x.role_key(), np.ptp(px, axis=-1) == 0)     # grey: compose's paper


# ---- where a file came from, and whether it is out of date ----------------------------------------------------------------

COMPOSE_CODE = ('tools/mapgen/compose.py', 'tools/mapgen/relief.py', 'tools/mapgen/draw.py', 'tools/mapgen/paper.py', 'tools/mapgen/edge.py', edge.FILE, 'assets/style/tokens.json', 'assets/style/tokens.css',
                'docs/style/tokens.json', 'docs/style/tokens.css')     # where the tokens were until 2026-12-22
REFS_CODE = ('tools/mapgen/refs.py',)
ROLE_OF = {'drawing.svg': 'cartographer', 'decor.svg': 'decorator', 'labels.json': 'decorator', 'trim.json': 'surveyor'}


def _git(repo, *args):
    """git's output, its line ends (CRLF on Windows too) stripped, or None."""
    import subprocess
    try:
        r = subprocess.run(['git', '-C', repo, *args], capture_output=True, stdin=subprocess.DEVNULL)
    except OSError:                               # no git on this machine
        return None
    return r.stdout.decode('utf-8', 'replace').strip() if r.returncode == 0 else None


_GIT = {}


def git_state(place, path):
    """(short commit, its unix time, its date) of a file committed and unchanged since, or None."""
    rel = _ximap().rel_in(path, place.base)       # with /, as git takes it on every system
    if rel is None:
        return None
    key = (place.base, rel)
    if key not in _GIT:
        state = None
        if _git(place.base, 'status', '--porcelain', '--', rel) == '' and _git(place.base, 'ls-files', '--error-unmatch',
                                                                                  '--', rel) is not None:
            got = _git(place.base, 'log', '-1', '--format=%h %ct %cs', '--', rel)
            if got:
                h, t, d = got.split()
                state = (h, int(t), d)
        _GIT[key] = state
    return _GIT[key]


def made_at(place, path):
    """When a file took its present content: its commit when it is committed and unchanged, else its mtime."""
    from .alternate import dated
    path = dated(place.bundle, path)
    g = git_state(place, path)
    return g[1] if g else os.path.getmtime(path)


def stamp(place, path):
    """Where a file came from, in a few words."""
    from time import localtime, strftime
    x, b = _ximap(), place.bundle
    t = strftime('%Y-%m-%d %H:%M', localtime(os.path.getmtime(path)))
    g = git_state(place, path)
    if g:
        return f'commit {g[0]} {g[2]}'
    for root, word in ((b.root, 'run'), (b.cache, 'cache')):
        if x.within(path, root):
            return f'{word}, {t}'
    if x.within(path, place.base):
        return f'not committed, {t}'
    return t


def built_at(place, path, stage):
    """When a stage last wrote a cached file: its mtime, or the stage's last line in the run's log.txt (a rebuild that
    changes nothing leaves the file and its date alone)."""
    import time
    at = os.path.getmtime(path)
    log = os.path.join(place.bundle.root, 'log.txt')
    if os.path.exists(log):
        with open(log, encoding='utf-8') as fh:
            for line in fh:
                parts = line.split()
                if len(parts) > 1 and parts[1] == stage:
                    at = max(at, time.mktime(time.strptime(parts[0], '%Y-%m-%dT%H:%M:%S')))
    return at


def code_time(place, paths, but=(), zone=None):
    """The newest commit time of the code that makes a file, but for commits that change nothing it makes (made.changes), or
    have one of the lines `but`, or name other zones than `zone`."""
    return max((c.time for p in paths for c in MADE.changes(place.base, p, zone, but)[1]), default=0)


def warnings(place, paths):
    """[(path, why)]: the sources that are out of date, each with the command that refreshes it. Nothing is rebuilt."""
    x, b, out = _ximap(), place.bundle, []
    key = place.key
    stale = None
    for path in paths:
        name, folder = os.path.basename(path), os.path.dirname(x.real(path))
        in_zones, in_extract = x.same(folder, b.zone), x.same(folder, b.extract)
        role = ROLE_OF.get(name) or ('surveyor' if in_extract and not name.startswith('water') else None)
        if (in_zones or in_extract) and (role or name == 'map.svg'):
            if stale is None:
                try:
                    from . import notes
                    stale = dict(notes.stale(b))
                except Exception:                # no git, no status files: nothing to say
                    stale = {}
            for r in ([role] if role else list(stale)):
                if stale.get(r):
                    out.append((path, f'the {r} is stale ({"; ".join(stale[r])}); see '
                                      f'`mapgen stale {key}`'))
                    break
        if name == 'map.svg':
            out += [(path, why) for why in map_late(place, path)]
        elif name.startswith('gamemap'):
            side = os.path.join(os.path.dirname(path), 'gamemap.json')
            with open(side, encoding='utf-8') as fh:
                date = (json.load(fh).get('source') or {}).get('date', '')
            code = code_time(place, REFS_CODE)
            from time import localtime, strftime
            if code and date < strftime('%Y-%m-%d', localtime(code)):
                out.append((path, f'its shift was measured by an older `refs` ({date}); run `mapgen refs {key}` and '
                                  f'`mapgen brief {key}`'))
            frame = os.path.join(b.zone, 'frame.json')
            held = MADE.holds(b, 'refs', [side])  # the blobs refs recorded: a commit changes none of them
            if held is None:
                held = os.path.exists(frame) and built_at(place, side, 'refs') < made_at(place, frame)
            if held:
                out.append((path, f'older than {place.show(frame)}; run `mapgen refs {key}`'))
        elif in_extract:
            trim = os.path.join(b.zone, 'trim.json')
            side = os.path.splitext(path)[0] + '.json'      # a picture in tiles is named by its sidecar already
            held = MADE.holds(b, 'extract')
            if held is None:
                held = os.path.exists(trim) and built_at(place, side, 'extract') < made_at(place, trim)
            if held:
                old = [place.show(trim)] if held is True or any(x.endswith(' trim.json') for x in held) else []
                if held is not True and any(x.endswith(MADE.EXCLUDES) for x in held):
                    old.append("the editors' exclude remarks")
                out.append((path, f'the replay is older than {" and ".join(old)}; run `mapgen extract build {key}`'))
    return out


def drawing_hashes(path):
    """The hash compose records for a drawing, as the file is and with its line ends made LF: a Windows checkout
    (git's `text=auto`) has CRLF where the drawing was composed with LF."""
    with open(path, 'rb') as fh:
        data = fh.read()
    import hashlib
    return {file_hash(path), hashlib.sha256(data.replace(b'\r\n', b'\n')).hexdigest()[:16]}


def map_late(place, path):
    """Why a composed map (zones/ map.svg or a preview's) is older than what it is made from."""
    b = place.bundle
    with open(path, encoding='utf-8') as fh:
        head = fh.read(4096)
    box = os.path.dirname(os.path.dirname(path))
    in_zone = _ximap().same(os.path.dirname(_ximap().real(path)), b.zone)
    if in_zone:
        drawing, parts = os.path.join(b.zone, 'drawing.svg'), [os.path.join(b.zone, n) for n in ('decor.svg', 'labels.json')]
        parts += [os.path.join(b.zone, n) for n in os.listdir(b.zone) if re.fullmatch(r'heightmap\.L\d+\.(webp|json)', n)]
    elif os.path.basename(box) == 'decor-in':
        drawing, parts = os.path.join(box, 'drawing.svg'), [os.path.join(box, 'out', n) for n in ('decor.svg', 'labels.json')]
    else:
        drawing, parts = os.path.join(box, 'out', 'drawing.svg'), []
    out = []
    made = re.search(r'\bdrawing="(\w+)"', head)
    if made and os.path.exists(drawing) and made.group(1) not in drawing_hashes(drawing):
        out.append(f'composed from another {place.show(drawing)} than the one there now; run `mapgen compose {place.key}`'
                   + (' --preview' if 'preview' in path else ''))
    when = made_at(place, path)
    held = MADE.holds(b, 'compose', [path]) if in_zone else None
    if held is not None:                          # the blobs compose recorded: a commit changes none of them
        newer = [place.show(os.path.join(b.zone, d.split(' ', 1)[1])) for d in held]
    else:
        newer = [place.show(p) for p in parts if os.path.exists(p) and made_at(place, p) > when]
    if newer:
        out.append(f'older than {", ".join(newer)}; run `mapgen compose {place.key}`')
    late = levels.late(b) if in_zone else None
    if late:
        out.append(levels.late_line(place.key, late))
    if in_zone and (was := paper.drawn(head)) != (now := paper.theme_of(b.map, b.repo)):
        out.append(f'its colours are those of the theme {was}, zones/world.json has {now}; run `mapgen compose {place.key}`')
    if in_zone and (was := edge.drawn(head)) != (now := edge.torn(b.map, b.repo)):
        said = 'straight', 'torn'
        out.append(f'its edge is {said[was]} and should be {said[now]}; run `mapgen compose {place.key}`')
    if code_time(place, COMPOSE_CODE, (MADE.NEW_LOOK,), b.map.split('/')[0]) > when:
        out.append(f'made by older compose code; run `mapgen compose {place.key}`')
    return out
