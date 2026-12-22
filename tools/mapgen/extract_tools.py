"""The surveyor's helpers around extract.py (SPEC 16): look at a point, a room, a hidden blob or a walls trace before
changing trim.json, and change it through a schema check instead of by hand.

    mg extract probe  <map> --layer L --at U V [U V ...] [--r R]
                                                          floor spans, layer surface, cut and the op that set it, the
                                                          surfaces over the point (top first, what removed the rest);
                                                          many points: a line for each, the rest in a file
    mg extract rooms  <map> [--layer L] [--json] [--small] per room: box, floor, storeys, stacking, visible share per
                                                          layer, top hider, the lowest surface over its floor, markers
    mg extract floors <map> [--level K] [--box ...]       the walkable pieces of walkable.geojson
    mg extract hidden <map> --layer L [--min-area A] [--as-selectors]
                                                          clusters of hidden and empty target floor with their hiders
    mg extract bare   <map>                               reached floor with no visual mesh over it (a vehicle's deck)
    mg extract meshes <map> --name REGEX [--box ...] [--ids]
    mg extract view   <map> --kind compare|gamemap ...    the game map beside the untrimmed and trimmed texture
    mg extract walls  <map> --trim out [--layer L] [--box ...] --preview    trace into views/, never the cache
    mg extract walls  --diff OLD.svg NEW.svg              lines kept, moved, added and removed between two traces
    mg extract cover  <map> [--json] [--diff [N|prev]]    each run is kept in the cover history (scratch/cover-history);
                                                          --json --diff puts the change in the report as `diff`
    mg extract trim   <map> show|validate|add-op|rm-op|set|unset|add-sel|rm-sel|layer|restore ...
                                                          (`mg trim` once cli.py routes it)

Positions are map units (0-512, u east, v south) and heights yalm, as in trim.json. Nothing here writes into the map's
cache folder or zones/: pictures and traces go to the surveyor's views/ (or the run's extract/views/ without a
sandbox), the cover history to its scratch/, and trim edits to its out/trim.json (or the file given with --file).
"""
import argparse
import copy
import dataclasses
import difflib
import fnmatch
import glob
import hashlib
import json
import os
import re
import time

import numpy as np

from . import extract as X
from .frame import project
from .geolines import settings as TS

FLAG = 0.95                 # rooms with less of their floor visible in some layer are flagged (R5, report only)
SMALL_YALM2 = 20.0          # walkable pieces above level 0 smaller than this are candidates for notfloor (235's carts: 19)
STACK_SHARE = 0.25          # two rooms are stacked when their floors overlap by this share of the smaller one ...
HISTORY = 'cover-history'
TRIM_OPS = ('cut', 'drop', 'keep', 'scenery', 'notfloor')
MESH_ID = re.compile(r'^\d+:\d+$')
SOURCE = re.compile(r'^(main|sub|sa\d+)$')


# ---- triangles in map units ----------------------------------------------------------------------------------------

@dataclasses.dataclass
class Soup:
    u: np.ndarray           # (N, 3) map units, per triangle corner
    v: np.ndarray
    h: np.ndarray           # (N, 3) yalm
    k: np.ndarray           # (N,) placed index
    t: np.ndarray           # (N,) triangle index within placed k
    start: np.ndarray       # (len(placed) + 1,) first row of each placed


def soup(sc, frame=None):
    """Every triangle of the scene with its corners in map units, cached on the scene (needs its frame)."""
    got = getattr(sc, '_soup', None)
    if got is not None:
        return got
    frame = frame or getattr(sc, 'frame', None)
    if frame is None:
        raise ValueError('the scene has no frame: load it with extract.scene')
    us, vs, hs, ks, ts, start = [], [], [], [], [], [0]
    for k, p in enumerate(sc.placed):
        u, v = project(frame, p.xnh[:, 0], p.xnh[:, 1])
        us.append(np.asarray(u, np.float32)[p.tri])
        vs.append(np.asarray(v, np.float32)[p.tri])
        hs.append(p.xnh[:, 2].astype(np.float32)[p.tri])
        ks.append(np.full(len(p.tri), k, np.int32))
        ts.append(np.arange(len(p.tri), dtype=np.int32))
        start.append(start[-1] + len(p.tri))
    cat = (lambda a, shape: np.concatenate(a) if a else np.zeros(shape, np.float32))
    sc._soup = Soup(cat(us, (0, 3)), cat(vs, (0, 3)), cat(hs, (0, 3)), cat(ks, (0,)).astype(np.int32),
                    cat(ts, (0,)).astype(np.int32), np.array(start))
    return sc._soup


def tri_boxes(sc, k):
    """(u0, v0, u1, v1) arrays: the footprint box of each triangle of placed k."""
    s = soup(sc)
    a, b = s.start[k], s.start[k + 1]
    return s.u[a:b].min(1), s.v[a:b].min(1), s.u[a:b].max(1), s.v[a:b].max(1)


def heights_at(sc, pts, rows=None):
    """For each point (u, v), the triangles whose footprint holds it: [(rows, h)] with h the surface height there,
    highest first. `rows` limits the search to those soup rows."""
    s = soup(sc)
    idx = np.arange(len(s.k)) if rows is None else np.asarray(rows)
    U, V, H = s.u[idx], s.v[idx], s.h[idx]
    lo_u, hi_u, lo_v, hi_v = U.min(1), U.max(1), V.min(1), V.max(1)
    out = []
    for pu, pv in np.asarray(pts, float).reshape(-1, 2):
        c = np.flatnonzero((lo_u <= pu) & (hi_u >= pu) & (lo_v <= pv) & (hi_v >= pv))
        if not len(c):
            out.append((np.zeros(0, int), np.zeros(0, np.float32)))
            continue
        x0, y0 = U[c, 0], V[c, 0]
        x1, y1, x2, y2 = U[c, 1] - x0, V[c, 1] - y0, U[c, 2] - x0, V[c, 2] - y0
        d = x1 * y2 - x2 * y1
        ok = np.abs(d) > 1e-9
        dd = np.where(ok, d, 1.0)
        px, py = pu - x0, pv - y0
        b1 = (px * y2 - x2 * py) / dd
        b2 = (x1 * py - px * y1) / dd
        e = 1e-5
        inside = ok & (b1 >= -e) & (b2 >= -e) & (b1 + b2 <= 1 + e)
        c, b1, b2 = c[inside], b1[inside], b2[inside]
        hh = H[c, 0] + b1 * (H[c, 1] - H[c, 0]) + b2 * (H[c, 2] - H[c, 0])
        o = np.argsort(-hh, kind='stable')
        c, hh = c[o], hh[o]
        k = s.k[idx[c]]
        # a point on the edge between two triangles of one mesh at one height is one surface
        keep = np.ones(len(c), bool)
        for i in range(1, len(c)):
            j = np.flatnonzero(keep[:i])
            keep[i] = not np.any((k[j] == k[i]) & (np.abs(hh[j] - hh[i]) < 1e-3))
        out.append((idx[c[keep]], hh[keep].astype(np.float32)))
    return out


def near_rows(sc, box, pad=0.0):
    """Soup rows whose footprint touches box (u0, v0, u1, v1) grown by pad."""
    s = soup(sc)
    return np.flatnonzero((s.u.max(1) >= box[0] - pad) & (s.u.min(1) <= box[2] + pad) &
                          (s.v.max(1) >= box[1] - pad) & (s.v.min(1) <= box[3] + pad))


# ---- the trim's names ----------------------------------------------------------------------------------------------

def names_match(op, mesh):
    return any(fnmatch.fnmatchcase(mesh, g) for g in op.get('names', []))


def resolve_names(trim, sc):
    """A copy of the trim with each op's `names` (mesh name globs) added to its `ids`, for readers that know only
    ids (the tracer's scenery, the height map's sidecar)."""
    if not any('names' in op for lay in trim.get('layers', []) for op in lay.get('ops', [])):
        return trim
    out = copy.deepcopy(trim)
    for lay in out['layers']:
        for op in lay.get('ops', []):
            if 'names' in op:
                ids = list(op.get('ids', []))
                ids += [sc.ids[k] for k, p in enumerate(sc.placed) if names_match(op, p.mesh) and sc.ids[k] not in ids]
                op['ids'] = ids
                del op['names']
    return out


def mesh_ids(sc, pattern, box=None):
    """[(id, mesh, triangles, footprint box)] of the meshes whose name matches the regex, with a triangle centroid
    in box when given; one row per id (a placement's submeshes together)."""
    rx = re.compile(pattern)
    by = {}
    for k, p in enumerate(sc.placed):
        if not rx.search(p.mesh):
            continue
        c = sc.cent[k]
        if box is not None and not X.in_box(c[:, 0], c[:, 1], box).any():
            continue
        by.setdefault(sc.ids[k], []).append(k)
    out = []
    for i, ks in by.items():
        c = np.concatenate([sc.cent[k] for k in ks])
        out.append((i, ', '.join(sorted({sc.placed[k].mesh for k in ks})), len(c),
                    [round(float(f(c[:, j])), 1) for f, j in ((np.min, 0), (np.min, 1), (np.max, 0), (np.max, 1))]))
    return out


def overlap_only(sc, box):
    """Ids of meshes with a triangle whose footprint overlaps box while its centroid lies outside: what a centroid
    selection misses (big floor and roof triangles)."""
    s = soup(sc)
    rows = near_rows(sc, box)
    out = set()
    for r in rows:
        k, t = int(s.k[r]), int(s.t[r])
        c = sc.cent[k][t]
        if not (box[0] <= c[0] <= box[2] and box[1] <= c[1] <= box[3]):
            out.add(sc.ids[k])
    return sorted(out)


# ---- the trim file -------------------------------------------------------------------------------------------------

def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _box_err(where, b):
    if not (isinstance(b, list) and len(b) == 4 and all(_num(x) for x in b)):
        return [f'{where}.box: 4 numbers u0 v0 u1 v1, got {json.dumps(b)}']
    if b[0] > b[2] or b[1] > b[3]:
        return [f'{where}.box: u0 > u1 or v0 > v1 in {b}']
    return []


def _h_err(where, h):
    if not (isinstance(h, list) and len(h) == 2 and all(_num(x) for x in h)):
        return [f'{where}.h: 2 numbers lo hi, got {json.dumps(h)}']
    if h[0] > h[1]:
        return [f'{where}.h: lo > hi in {h}']
    return []


def check_selector(where, sel):
    if not isinstance(sel, dict):
        return [f'{where}: a selector is an object, got {json.dumps(sel)}']
    errs = [f'{where}: unknown key {k!r} (source, level, box, h)' for k in sel if k not in ('source', 'level', 'box', 'h')]
    if 'source' in sel and not (isinstance(sel['source'], str) and SOURCE.match(sel['source'])):
        errs.append(f'{where}.source: main, sub or sa<id>, got {json.dumps(sel["source"])}')
    if 'level' in sel and not (isinstance(sel['level'], int) and not isinstance(sel['level'], bool)):
        errs.append(f'{where}.level: an integer, got {json.dumps(sel["level"])}')
    if 'box' in sel:
        errs += _box_err(where, sel['box'])
    if 'h' in sel:
        errs += _h_err(where, sel['h'])
    return errs


OP_KEYS = {'cut': {'op', 'why', 'above', 'h', 'box'},
           'drop': {'op', 'why', 'ids', 'names', 'box', 'h', 'overlap'},
           'keep': {'op', 'why', 'ids', 'names', 'box', 'h', 'overlap'},
           'scenery': {'op', 'why', 'ids', 'names', 'box', 'h'},
           'notfloor': {'op', 'why', 'ids', 'names', 'source', 'box', 'h'}}


def check_op(where, op):
    """Errors in one op of a layer."""
    if not isinstance(op, dict):
        return [f'{where}: an op is an object, got {json.dumps(op)}']
    kind = op.get('op')
    if not isinstance(kind, str) or kind not in OP_KEYS:
        return [f'{where}.op: one of {", ".join(TRIM_OPS)}, got {json.dumps(kind)}']
    errs = [f'{where}: unknown key {k!r} for {kind} ({", ".join(sorted(OP_KEYS[kind] - {"op"}))})'
            for k in op if k not in OP_KEYS[kind]]
    if not (isinstance(op.get('why'), str) and op['why'].strip()):
        errs.append(f'{where}.why: every op says why, in words')
    if kind == 'cut':
        if ('above' in op) == ('h' in op):
            errs.append(f'{where}: a cut has exactly one of above (over the floor surface) or h (a fixed height)')
        for k in ('above', 'h'):
            if k in op and not _num(op[k]):
                errs.append(f'{where}.{k}: a number, got {json.dumps(op[k])}')
    else:
        if 'h' in op:
            errs += _h_err(where, op['h'])
        if kind == 'scenery' and not any(k in op for k in ('ids', 'names', 'box')):
            errs.append(f'{where}: scenery needs ids, names or a box (a vehicle deck)')
        if kind == 'notfloor':
            if not any(k in op for k in ('ids', 'names', 'source', 'box')):
                errs.append(f'{where}: notfloor needs a box, a source, ids or names')
            src = op.get('source')
            if 'source' in op and not (isinstance(src, str) and SOURCE.match(src)):
                errs.append(f'{where}.source: main, sub or sa<id>, got {json.dumps(src)}')
            elif src in ('main', 'sub') and not any(k in op for k in ('ids', 'names', 'box', 'h')):
                errs.append(f'{where}: source {src} alone is every floor of the map: add a box, h, ids or names')
    if 'box' in op:
        errs += _box_err(where, op['box'])
    if 'ids' in op:
        if not (isinstance(op['ids'], list) and all(isinstance(i, str) and MESH_ID.match(i) for i in op['ids'])):
            errs.append(f'{where}.ids: a list of "<source>:<placement>" mesh ids, got {json.dumps(op["ids"])[:80]}')
    if 'names' in op:
        if not (isinstance(op['names'], list) and op['names'] and all(isinstance(g, str) and g for g in op['names'])):
            errs.append(f'{where}.names: a list of mesh name globs, got {json.dumps(op["names"])}')
    if 'overlap' in op and not isinstance(op['overlap'], bool):
        errs.append(f'{where}.overlap: true or false')
    return errs


def check_trim(trim):
    """Every schema error of a trim (remapster-trim/1), each naming where it is."""
    if not isinstance(trim, dict):
        return ['the trim is a JSON object']
    errs = [f'unknown top-level key {k!r} (format, layers)' for k in trim if k not in ('format', 'layers')]
    if trim.get('format') != 'remapster-trim/1':
        errs.append(f'format: "remapster-trim/1", got {json.dumps(trim.get("format"))}')
    if not isinstance(trim.get('layers'), list):
        return errs + ['layers: a list']
    seen = set()
    for i, lay in enumerate(trim['layers']):
        if not isinstance(lay, dict):
            errs.append(f'layers[{i}]: an object')
            continue
        name = lay.get('name')
        w = name if isinstance(name, str) and name else f'layers[{i}]'
        if not (isinstance(name, str) and re.fullmatch(r'[A-Za-z0-9_-]+', name)):
            errs.append(f'{w}.name: letters, digits, - and _, got {json.dumps(name)}')
        elif name in seen:
            errs.append(f'{w}.name: two layers named {name!r}')
        if isinstance(name, str):
            seen.add(name)
        errs += [f'{w}: unknown key {k!r} (name, why, target, exclude, ops, tracing)' for k in lay
                 if k not in ('name', 'why', 'target', 'exclude', 'ops', TS.KEY)]
        if TS.KEY in lay:
            errs += TS.check(f'{w}.{TS.KEY}', lay[TS.KEY])
        if 'why' in lay and not isinstance(lay['why'], str):
            errs.append(f'{w}.why: text')
        for key in ('target', 'exclude', 'ops'):
            if key in lay and not isinstance(lay[key], list):
                errs.append(f'{w}.{key}: a list')
        if not isinstance(lay.get('target', []), list) or not lay.get('target'):
            errs.append(f'{w}.target: at least one selector')
        for key in ('target', 'exclude'):
            for j, sel in enumerate(lay.get(key, []) if isinstance(lay.get(key, []), list) else []):
                errs += check_selector(f'{w}.{key}[{j}]', sel)
        for j, op in enumerate(lay.get('ops', []) if isinstance(lay.get('ops', []), list) else []):
            errs += check_op(f'{w}.ops[{j}]', op)
    return errs


def trim_text(trim):
    return json.dumps(trim, indent=1, ensure_ascii=False) + '\n'


PATH = re.compile(r'([A-Za-z_][\w-]*)|\[(\d+)\]|\.')


def parse_path(path):
    """'L0.ops[2].above' -> ['L0', 'ops', 2, 'above']."""
    out, pos = [], 0
    for m in PATH.finditer(path):
        if m.start() != pos:
            break
        pos = m.end()
        if m.group(1):
            out.append(m.group(1))
        elif m.group(2):
            out.append(int(m.group(2)))
    if pos != len(path) or not out:
        raise SystemExit(f'bad path {path!r}: say <layer>.<key>[<i>].<key>, as L0.ops[2].above')
    return out


def walk(trim, parts, make=False):
    """(parent, key) for a path whose first part names a layer. make: a layer without tracing settings gets the object
    that holds them (`trim set L0.tracing.waist_yalm 0.6`)."""
    obj = X.layer_named(trim, parts[0])
    if make and parts[1:2] == [TS.KEY] and len(parts) == 3:
        obj.setdefault(TS.KEY, {})
    if len(parts) == 1:
        raise SystemExit('a path names something in a layer, as L0.why or L0.ops[1].h')
    for p in parts[1:-1]:
        try:
            obj = obj[p]
        except (KeyError, IndexError, TypeError):
            raise SystemExit(f'nothing at {p!r} in the path') from None
    return obj, parts[-1]


def value(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return text


def op_line(i, op):
    keys = {k: v for k, v in op.items() if k not in ('op', 'why')}
    ids = keys.pop('ids', None)
    s = ' '.join(f'{k} {json.dumps(v)}' for k, v in keys.items())
    if ids is not None:
        s += f' ids {len(ids)} [{", ".join(ids[:4])}{", ..." if len(ids) > 4 else ""}]'
    return f'  ops[{i}] {op.get("op")} {s} - {op.get("why", "(no why)")}'


def show(trim, layer=None):
    lines = []
    for lay in trim['layers']:
        if layer and lay['name'] != layer:
            continue
        lines.append(f'{lay["name"]}: {lay.get("why", "")}')
        for key in ('target', 'exclude'):
            for j, sel in enumerate(lay.get(key, [])):
                lines.append(f'  {key}[{j}] {json.dumps(sel)}')
        lines += [op_line(i, op) for i, op in enumerate(lay.get('ops', []))]
        if lay.get(TS.KEY):
            lines.append(f'  {TS.KEY} {TS.text(lay[TS.KEY])}')
    return '\n'.join(lines) or 'no layers'


def edit(trim, action, args):
    """The trim after one edit (a copy); SystemExit with the reason when the edit cannot apply."""
    t = copy.deepcopy(trim)
    if action == 'add-op':
        lay = X.layer_named(t, args[0])
        op = value(args[1])
        at = int(args[2]) if len(args) > 2 else None
        ops = lay.setdefault('ops', [])
        ops.insert(len(ops) if at is None else at, op)
    elif action == 'rm-op':
        lay = X.layer_named(t, args[0])
        i = int(args[1])
        if not 0 <= i < len(lay.get('ops', [])):
            raise SystemExit(f'{args[0]} has no ops[{i}] ({len(lay.get("ops", []))} ops)')
        del lay['ops'][i]
    elif action in ('add-sel', 'rm-sel'):
        lay = X.layer_named(t, args[0])
        key = args[1]
        if key not in ('target', 'exclude'):
            raise SystemExit('add-sel and rm-sel take target or exclude')
        if action == 'add-sel':
            lay.setdefault(key, []).append(value(args[2]))
        else:
            i = int(args[2])
            if not 0 <= i < len(lay.get(key, [])):
                raise SystemExit(f'{args[0]} has no {key}[{i}]')
            del lay[key][i]
    elif action in ('set', 'unset'):
        parent, key = walk(t, parse_path(args[0]), action == 'set')
        if action == 'set':
            if isinstance(key, int) and not (isinstance(parent, list) and -len(parent) <= key < len(parent)):
                raise SystemExit(f'no item [{key}] to set')
            if isinstance(key, str) and not isinstance(parent, dict):
                what = 'a list: give an index, as ops[0]' if isinstance(parent, list) else 'a plain value'
                raise SystemExit(f'cannot set {key!r} in {args[0]}: what holds it is {what}')
            parent[key] = value(args[1])
        else:
            try:
                del parent[key]
            except (KeyError, IndexError, TypeError):
                raise SystemExit(f'nothing at {args[0]} to unset') from None
            for lay in t['layers']:
                if lay.get(TS.KEY) == {}:
                    del lay[TS.KEY]
    elif action == 'layer':
        sub = args[0]
        if sub == 'add':
            lay = {'name': args[1], 'why': '', 'target': [], 'exclude': [], 'ops': []}
            if len(args) > 2:
                more = value(args[2])
                if not isinstance(more, dict):
                    raise SystemExit(f'layer add NAME JSON: want an object such as {{"target": [...], "ops": [...]}}, not '
                                     f'{args[2]}')
                lay.update(more)
            if any(x['name'] == lay['name'] for x in t['layers']):
                raise SystemExit(f'there is a layer {lay["name"]!r} already')
            t['layers'].append(lay)
        elif sub == 'rm':
            X.layer_named(t, args[1])
            t['layers'] = [x for x in t['layers'] if x['name'] != args[1]]
        else:
            raise SystemExit('layer add NAME [JSON] or layer rm NAME')
    else:
        raise SystemExit(f'unknown trim action {action}')
    return t


def diff_text(before, after, label='trim.json'):
    return ''.join(difflib.unified_diff(trim_text(before).splitlines(True), trim_text(after).splitlines(True),
                                        f'{label} (before)', f'{label} (after)', n=2)) or 'no change'


def edit_target(bundle, path=None):
    """The trim file the surveyor edits: --file, else out/trim.json in its sandbox (which may not exist yet: see
    edit_source). Writes nothing; zones/ itself is never edited here."""
    if path:
        return path
    from .sandbox import folder_of
    out = os.path.join(folder_of(bundle, 'surveyor'), 'out')
    if not os.path.isdir(out):
        raise SystemExit(f'no surveyor sandbox ({out}); give the trim to edit with --file')
    return os.path.join(out, X.TRIM)


def edit_source(bundle, target, path=None):
    """The file an edit starts from: the target, or zones' trim when the sandbox has none yet. Only an edit that
    passes the checks writes the target."""
    if path or os.path.exists(target):
        return target
    z = os.path.join(bundle.zone, X.TRIM)
    return z if os.path.exists(z) else target


def read_file(path):
    if not os.path.exists(path):
        return {'format': 'remapster-trim/1', 'layers': []}
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def write_file(path, trim):
    from .imgio import atomic_write
    atomic_write(path, trim_text(trim))


# ---- cover history -------------------------------------------------------------------------------------------------

def history_dir(bundle):
    """scratch/cover-history in the surveyor's sandbox, else the run's extract/cover-history."""
    from .sandbox import folder_of
    box = folder_of(bundle, 'surveyor')
    if os.path.isdir(os.path.join(box, 'scratch')):
        return os.path.join(box, 'scratch', HISTORY)
    return os.path.join(bundle.root, X.OUT_DIR, HISTORY)


def history(folder):
    """[(n, folder)] of the saved runs, oldest first."""
    out = []
    for d in glob.glob(os.path.join(glob.escape(folder), '[0-9]*')):
        b = os.path.basename(d)
        if b.isdigit() and os.path.exists(os.path.join(d, 'cover.json')):
            out.append((int(b), d))
    return sorted(out)


def save_history(folder, trim, report, trim_path=None):
    """Keeps this cover run (its trim and report) as the next number; a run of the same trim with the same result
    as the last one is not kept twice. Returns its number."""
    text = trim_text(trim)
    sha = hashlib.sha256(text.encode()).hexdigest()[:12]
    have = history(folder)
    if have:
        n, d = have[-1]
        with open(os.path.join(d, 'meta.json'), encoding='utf-8') as fh:
            meta = json.load(fh)
        with open(os.path.join(d, 'cover.json'), encoding='utf-8') as fh:
            old = json.load(fh)
        if meta.get('sha') == sha and _shares(old) == _shares(report):
            return n
    n = have[-1][0] + 1 if have else 1
    d = os.path.join(folder, f'{n:03d}')
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, X.TRIM), 'w', encoding='utf-8') as fh:
        fh.write(text)
    with open(os.path.join(d, 'cover.json'), 'w', encoding='utf-8') as fh:
        json.dump(report, fh, indent=1)
    with open(os.path.join(d, 'meta.json'), 'w', encoding='utf-8') as fh:
        json.dump({'n': n, 'sha': sha, 'trim': trim_path, 'time': time.strftime('%Y-%m-%dT%H:%M:%S'),
                   'passed': report.get('passed'), 'visible': report.get('overall', {}).get('visible_share')}, fh,
                  indent=1)
    return n


def _shares(report):
    return ([(s['layer'], s['visible_share'], s['hidden_share'], s['empty_share']) for s in report.get('layers', [])],
            report.get('overall', {}).get('visible_share'))


def load_history(folder, which, current=None):
    """(n, report, trim) of history entry `which`: a number, or 'prev' for the one before `current`."""
    have = dict(history(folder))
    if not have:
        raise SystemExit(f'no cover history in {folder} yet')
    if which == 'prev':
        older = [n for n in have if current is None or n < current]
        if not older:
            raise SystemExit('no earlier cover run to compare with')
        n = max(older)
    else:
        n = int(which) if str(which).isdigit() else None
        if n not in have:
            raise SystemExit(f'no cover run {which}; kept: {", ".join(map(str, sorted(have)))}')
    with open(os.path.join(have[n], 'cover.json'), encoding='utf-8') as fh:
        rep = json.load(fh)
    with open(os.path.join(have[n], X.TRIM), encoding='utf-8') as fh:
        trim = json.load(fh)
    return n, rep, trim


def history_text(folder):
    lines = [f'cover history in {folder}', 'n | time | trim sha | passed | all floor visible | per layer']
    for n, d in history(folder):
        with open(os.path.join(d, 'meta.json'), encoding='utf-8') as fh:
            m = json.load(fh)
        with open(os.path.join(d, 'cover.json'), encoding='utf-8') as fh:
            r = json.load(fh)
        per = ', '.join(f'{s["layer"]} {s["visible_share"]:.4f}' for s in r.get('layers', []))
        lines.append(f'{n} | {m.get("time")} | {m.get("sha")} | {m.get("passed")} | {m.get("visible")} | {per}')
    return '\n'.join(lines)


def cover_changes(new, old, n_old):
    """What changed from an earlier cover report (run n_old) to this one, now - then, as data: {against, layers:
    [{layer, change: new|removed|compared, ...}], overall, rooms: the rooms that moved, worst first}."""
    r4 = (lambda x: round(x, 4) + 0.0)
    layers = []
    olds = {s['layer']: s for s in old.get('layers', [])}
    for s in new.get('layers', []):
        o = olds.pop(s['layer'], None)
        if o is None:
            layers.append({'layer': s['layer'], 'change': 'new', 'visible_share': s['visible_share']})
            continue
        layers.append({'layer': s['layer'], 'change': 'compared',
                       **{k: r4(s[k] - o[k]) for k in ('visible_share', 'hidden_share', 'empty_share', 'target_u2')}})
    layers += [{'layer': name, 'change': 'removed'} for name in olds]
    on, oo = new.get('overall', {}), old.get('overall', {})
    tot = {k: r4(on[k] - oo[k]) for k in ('visible_share', 'untargeted_share')} if on and oo else None
    ro = {r['room']: r for r in old.get('rooms', [])}
    rooms = []
    for r in new.get('rooms', []):
        o = ro.get(r['room'])
        if o is None:
            continue
        d = r['visible_share'] - o['visible_share']
        per = {k: r4(v['visible'] - o.get('layers', {}).get(k, {}).get('visible', 0.0))
               for k, v in r.get('layers', {}).items()}
        if abs(d) >= 0.005 or any(abs(x) >= 0.02 for x in per.values()):
            rooms.append({'room': r['room'], 'then': o['visible_share'], 'now': r['visible_share'], 'change': r4(d),
                          'layers': per})
    rooms.sort(key=lambda r: (r['change'], r['room']))
    return {'against': n_old, 'layers': layers, 'overall': tot, 'rooms': rooms}


def cover_diff(new, old, n_old):
    """cover_changes as text."""
    ch = cover_changes(new, old, n_old)
    lines = [f'change since cover run {n_old} (now - then)', 'layer | visible | hidden | empty | target m.u.²']
    for c in ch['layers']:
        if c['change'] == 'new':
            lines.append(f'{c["layer"]} | new layer: visible {c["visible_share"]:.4f}')
        elif c['change'] == 'removed':
            lines.append(f'{c["layer"]} | layer removed')
        else:
            lines.append(f'{c["layer"]} | {c["visible_share"]:+.4f} | {c["hidden_share"]:+.4f} | '
                         f'{c["empty_share"]:+.4f} | {c["target_u2"]:+.1f}')
    if ch['overall']:
        lines.append(f'all floor | {ch["overall"]["visible_share"]:+.4f} | untargeted '
                     f'{ch["overall"]["untargeted_share"]:+.4f}')
    if not ch['rooms']:
        return '\n'.join(lines + ['no room changed by 0.5% or more'])
    lines.append('rooms that changed (visible in some layer, then -> now; per layer change of the share shown there)')
    for r in ch['rooms']:
        a, b = r['then'], r['now']
        flag = ' FLAG' if b < FLAG <= a else (' ok now' if a < FLAG <= b else '')
        lines.append(f'  {r["room"]}: {a:.3f} -> {b:.3f} ({r["change"]:+.3f}){flag}; ' +
                     ', '.join(f'{k} {x:+.3f}' for k, x in r['layers'].items() if abs(x) >= 0.005))
    return '\n'.join(lines)


# ---- rooms ---------------------------------------------------------------------------------------------------------

def storeys(h, gap=1.0, step=0.5, share=0.08):
    """The floors of a room: heights holding at least `share` of its floor in `step`-yalm bins, joined when at most
    `gap` apart (a step); stairs and ramps between floors hold too little to count. [{'h': [lo, hi], 'share': s}]
    low to high."""
    h = np.asarray(h, float)
    if not len(h):
        return []
    b = np.floor(h / step).astype(int)
    ks, cnt = np.unique(b, return_counts=True)
    big = ks[cnt >= share * len(h)]
    if not len(big):
        big = ks[[int(np.argmax(cnt))]]
    out, grp = [], [big[0]]
    for k in big[1:]:
        if (k - grp[-1]) * step > gap:
            out.append(grp)
            grp = [k]
        else:
            grp.append(k)
    out.append(grp)
    res = []
    for g in out:
        m = (b >= g[0]) & (b <= g[-1])
        res.append({'h': [round(float(h[m].min()), 2), round(float(h[m].max()), 2)],
                    'share': round(float(m.sum() / len(h)), 3)})
    return res


def scenery_subareas(trim, sc=None):
    """Sub-areas the trim marks as scenery by mesh id or name (an airship's cabin): {sub-area}. Names need the scene
    `sc`; without it only ids count."""
    out = set()
    if trim and sc is not None:
        trim = resolve_names(trim, sc)
    for lay in (trim or {}).get('layers', []):
        for op in lay.get('ops', []):
            if op['op'] == 'scenery':
                out |= {int(i.split(':')[0]) for i in op.get('ids', []) if not i.startswith('0:')}
    return out


def room_geometry(bundle, trim=None, sc=None):
    """The rooms of a map from its data alone (walkable.geojson interiors, features.geojson doors and markers, the
    trim's scenery): [{room, sub_area, pieces, geom, area_u2, h, level, doors, markers, stacked: {over, under},
    scenery}] in sub-area order. Stacked rooms: floors that overlap by STACK_SHARE of the smaller one with medians
    more than the agent height apart; the higher is upper. Scenery ops by `names` need the scene `sc`."""
    import shapely
    frame = bundle.frame()
    Y, gap = frame['s'], frame['params'].get('agent_height', 2.0)
    feats = bundle.read_features('geometry', 'walkable.geojson')
    ff = bundle.read_features('geometry', 'features.geojson') if bundle.exists('geometry', 'features.geojson') else []
    doors = [f for f in ff if f['properties']['kind'] == 'door']
    markers = [f for f in ff if f['properties']['kind'] == 'marker']
    by = {}
    for f in feats:
        p = f['properties']
        if p['kind'] == 'interior' and p.get('sub_area') is not None:
            by.setdefault(int(p['sub_area']), []).append(f)
    scen = scenery_subareas(trim, sc)
    rooms = []
    for sa in sorted(by):
        fs = by[sa]
        g = shapely.union_all([f['geometry'] for f in fs])
        hs = [f['properties']['h'] for f in fs]
        near = g.buffer(Y)
        inside = g.buffer(0.5 * Y)
        rooms.append({'room': f'sa{sa}', 'sub_area': sa, 'pieces': [f['id'] for f in fs], 'geom': g,
                      'area_u2': round(g.area, 1), 'h': [min(x[0] for x in hs), max(x[1] for x in hs)],
                      'level': min(f['properties'].get('level', 0) for f in fs),
                      'doors': sorted(d['properties']['rid'] for d in doors if d['geometry'].intersects(near)),
                      'markers': sorted(m['properties'].get('marker', '?') for m in markers
                                        if m['geometry'].within(inside)),
                      'stacked': {'over': [], 'under': []}, 'scenery': sa in scen, 'gap': gap})
    for i, a in enumerate(rooms):
        for b in rooms[i + 1:]:
            if not a['geom'].intersects(b['geom']):
                continue
            share = a['geom'].intersection(b['geom']).area / max(min(a['geom'].area, b['geom'].area), 1e-9)
            ma, mb = sum(a['h']) / 2, sum(b['h']) / 2
            if share < STACK_SHARE or abs(ma - mb) <= gap:
                continue
            up, down = (a, b) if ma > mb else (b, a)
            up['stacked']['over'].append(down['sub_area'])
            down['stacked']['under'].append(up['sub_area'])
    return rooms


STOREY_MIN = 50.0           # yalm² of a room's floor over its own lower floor (a yalm a cell) that make a storey,
STOREY_SHARE = 0.25         # and the share of the room's floor they must be: less is a counter, a shelf, a stair


def room_storeys(bundle, rooms):
    """{sub-area: [the heights of its storeys, lowest first]} for the rooms whose own bake holds floor over floor:
    reached floor spans of one sub-area more than the agent height apart at the same place, over at least STOREY_MIN
    yalm² and STOREY_SHARE of the room (236's warehouses: a ground floor and a loft; 231's cathedral, 2026-12-21). Needs the bakes in the map's cache; {} without."""
    from . import bake as B
    from . import reach as R
    frame = bundle.frame()
    Y, gap = frame['s'], frame['params'].get('agent_height', 2.0)
    try:
        rz = R.load(bundle)
    except (FileNotFoundError, OSError):
        return {}
    out = {}
    for rm in rooms:
        nm = rm['room']
        p = bundle.path('nav', f'{nm}.spans.npz')
        if not os.path.exists(p) or f'{nm}_reached' not in rz:
            continue
        s = B.load_spans(p)
        keep = rz[f'{nm}_reached'] & (s['area'] == B.AREA_FLOOR)
        x, n = R.centres(s)
        u, v = project(frame, x[keep], n[keep])
        h = R.floor_h(s)[keep]
        if not h.size:
            continue
        cell = np.round(np.stack([u, v], 1) / Y).astype(np.int64)     # a yalm a cell
        key = cell[:, 0] * 100003 + cell[:, 1]
        order = np.argsort(key, kind='stable')
        key, h = key[order], h[order]
        starts = np.flatnonzero(np.r_[True, key[1:] != key[:-1]])
        lo, hi = np.minimum.reduceat(h, starts), np.maximum.reduceat(h, starts)
        two = hi - lo > gap
        if two.sum() < STOREY_MIN or two.sum() < STOREY_SHARE * rm['area_u2'] / (Y * Y):
            continue
        out[rm['sub_area']] = [round(float(np.median(lo[two])), 1), round(float(np.median(hi[two])), 1)]
    return out


def brief_rooms(bundle, trim=None):
    """{sub-area: {layers, stacked, markers, scenery}} for the brief's Rooms table: the layers that show a room with
    the share of its floor visible in each (from the run's extract/cover.json, written by `extract build`; '' when
    there is none), which stacked room is upper, the markers on its floor, and whether the trim makes it scenery (by
    `names`: as cover.json says, which had the scene)."""
    cover = {}
    p = os.path.join(bundle.root, X.OUT_DIR, 'cover.json')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as fh:
            cover = {r['sub_area']: r for r in json.load(fh).get('rooms', [])}
    out = {}
    rooms = room_geometry(bundle, trim)
    storeys = room_storeys(bundle, rooms)
    for rm in rooms:
        sa = rm['sub_area']
        c = cover.get(sa, {})
        lay = sorted(((k, v['visible']) for k, v in c.get('layers', {}).items() if v['visible'] >= 0.05),
                     key=lambda t: -t[1])
        st = rm['stacked']
        own = storeys.get(sa)
        out[sa] = {'layers': ', '.join(f'`{k}` {round(100 * x)}%' for k, x in lay),
                   'stacked': '; '.join(([f'upper, over {", ".join(map(str, st["over"]))}'] if st['over'] else []) +
                                        ([f'lower, under {", ".join(map(str, st["under"]))}'] if st['under'] else []) +
                                        ([f'two storeys of its own, at {own[0]:g} and {own[1]:g}'] if own else [])),
                   'markers': rm['markers'], 'scenery': bool(rm['scenery'] or c.get('scenery'))}
    return out


def room_spans(sp, rm):
    """Reached spans of a room: its own bake's floor (source sa<id>)."""
    return sp['reached'] & (sp['source'] == rm['room'])


def room_report(bundle, sc, sp, per, trim, ceilings=False):
    """Per room (R5): the room's data (room_geometry) and, from the cover run `per` ({layer: (status, hider, vis,
    render)}): floor heights and storeys, the share of its floor each layer targets and shows, the share visible in
    some layer (flagged under FLAG), the mesh hiding most of it, and the vehicle share. With ceilings, also the
    lowest surface of the untrimmed scene over its floor (ceiling or lintel). Sorted by visible share, lowest first."""
    out = []
    whole, every = sp, per
    for rm in room_geometry(bundle, trim, sc):
        own = np.flatnonzero(whole['source'] == rm['room'])         # a room is one bake: a few of millions of spans
        sp = {k: v[own] if isinstance(v, np.ndarray) and len(v) == len(whole['u']) else v for k, v in whole.items()}
        per = {k: (st[own], hd[own], None, None) for k, (st, hd, _, _) in every.items()}
        m = room_spans(sp, rm)
        off = sp.get('notfloor', np.zeros(len(sp['u']), bool)) & (sp['source'] == rm['room'])
        allsp = (sp['source'] == rm['room']) & (sp['reached'] | sp['vehicle'])
        veh = float((allsp & sp['vehicle']).sum() / max(allsp.sum(), 1))
        n = int(m.sum())
        r = {k: rm[k] for k in ('room', 'sub_area', 'pieces', 'area_u2', 'level', 'doors', 'markers', 'stacked')}
        r['box'] = [round(x, 1) for x in rm['geom'].bounds]
        r['h'] = [round(float(sp['h'][m].min()), 2), round(float(sp['h'][m].max()), 2)] if n else rm['h']
        r['storeys'] = storeys(sp['h'][m])
        r['reached_u2'] = round(n * sp['cell_u2'], 1)
        r['vehicle_share'] = round(veh, 3)
        r['notfloor_share'] = round(float(off.sum() / max((m | off).sum(), 1)), 3)
        r['scenery'] = bool(rm['scenery'] or veh >= 0.5)
        vis_any = np.zeros(len(sp['u']), bool)
        bare = np.zeros(len(sp['u']), bool)
        layers, hid = {}, {}
        for name, (st, hider, _vis, _r) in per.items():
            tg = m & (st != '')
            if not tg.any():
                continue
            bare |= m & (st == 'bare')
            vis = m & (st == 'visible')
            vis_any |= vis
            layers[name] = {'targeted': round(float(tg.sum() / max(n, 1)), 3),
                            'visible': round(float(vis.sum() / max(n, 1)), 3)}
            for k_, c in zip(*np.unique(hider[m & (st == 'hidden')], return_counts=True)):
                hid[(name, int(k_))] = hid.get((name, int(k_)), 0) + int(c)
        base = max(int((m & ~bare).sum()), 1)
        r['layers'] = layers
        r['visible_share'] = round(float((vis_any & ~bare).sum() / base), 3) if n else 0.0
        r['flag'] = bool(n and r['visible_share'] < FLAG and not r['scenery'])
        if hid:
            (lname, k_), c = max(hid.items(), key=lambda t: (t[1], t[0]))
            r['top_hider'] = {'layer': lname, 'id': sc.ids[k_], 'mesh': sc.placed[k_].mesh,
                              'share': round(c / max(n, 1), 3)}
        if ceilings and n:
            r['over_floor'] = ceiling(sc, sp, m)
        out.append(r)
    out.sort(key=lambda r: (r['visible_share'], r['room']))
    return out


def ceiling(sc, sp, m, samples=48):
    """The lowest surface of the untrimmed scene over a room's floor (more than TOL over the span): its height over
    the floor (min and median over up to `samples` spans) and the mesh most often lowest."""
    idx = np.flatnonzero(m)
    pick = idx[np.linspace(0, len(idx) - 1, min(samples, len(idx))).astype(int)]
    u, v, h = sp['u'][pick], sp['v'][pick], sp['h'][pick]
    box = [float(u.min()), float(v.min()), float(u.max()), float(v.max())]
    rows = near_rows(sc, box, 0.5)
    s = soup(sc)
    over, who = [], []
    for (rr, hh), f in zip(heights_at(sc, np.stack([u, v], 1), rows), h):
        above = hh > f + X.TOL
        if above.any():
            j = np.flatnonzero(above)[-1]                        # highest first: the last above is the lowest
            over.append(float(hh[j] - f))
            who.append(sc.ids[int(s.k[rr[j]])])
    if not over:
        return {'min': None, 'median': None, 'mesh': None, 'open_share': 1.0}
    ids, cnt = np.unique(who, return_counts=True)
    k_ = ids[np.argmax(cnt)]
    mesh = sc.placed[sc.ids.index(k_)].mesh
    return {'min': round(min(over), 2), 'median': round(float(np.median(over)), 2), 'mesh': f'{k_} {mesh}',
            'open_share': round(1 - len(over) / len(pick), 3)}


def room_tag(r):
    """What a room's row says after its name."""
    return ' FLAG' if r['flag'] else ' scenery' if r['scenery'] else \
        ' not floor' if r.get('notfloor_share', 0) >= 0.5 else ''


def rooms_text(rooms, layer=None, flag_only=False):
    lines = [f'rooms, lowest visible share first ({FLAG:.0%} or less is FLAG; report only). Shares are of the room\'s '
             'reached floor; "layers" gives each layer\'s targeted / visible share.',
             'room | box u0 v0 u1 v1 | floor h | storeys | stacked | visible | layers | top hider | over floor | '
             'markers | doors']
    for r in rooms:
        if flag_only and not r['flag']:
            continue
        lay = {k: v for k, v in r['layers'].items() if layer in (None, k)}
        st = r['stacked']
        stack = '; '.join(([f'upper, over {", ".join(map(str, st["over"]))}'] if st['over'] else []) +
                          ([f'lower, under {", ".join(map(str, st["under"]))}'] if st['under'] else [])) or '-'
        th = r.get('top_hider')
        of = r.get('over_floor')
        tag = room_tag(r)
        lines.append(
            f'{r["room"]}{tag} | {r["box"]} | {r["h"][0]} to {r["h"][1]} | '
            f'{" / ".join(f"{x["h"][0]}-{x["h"][1]} ({x["share"]:.0%})" for x in r["storeys"]) or "-"} | {stack} | {r["visible_share"]:.3f} | '
            f'{", ".join(f"{k} {v["targeted"]:.2f}/{v["visible"]:.2f}" for k, v in lay.items()) or "-"} | '
            f'{f"{th["id"]} {th["mesh"]} in {th["layer"]} ({th["share"]:.1%})" if th else "-"} | '
            f'{f"min {of["min"]} median {of["median"]} ({of["mesh"]})" if of and of["min"] is not None else ("open" if of else "-")} | '
            f'{", ".join(r["markers"]) or "-"} | {", ".join(r["doors"]) or "-"}')
    return '\n'.join(lines)


def small_pieces(bundle, limit=SMALL_YALM2):
    """Walkable pieces above level 0 smaller than `limit` yalm²: carts, crates, canopy tops the bake reached
    (candidates for not-floor)."""
    s = bundle.frame()['s']
    out = []
    for f in bundle.read_features('geometry', 'walkable.geojson'):
        p = f['properties']
        if p['kind'] == 'walkable' and p['level'] > 0 and f['geometry'].area / (s * s) < limit:
            out.append(f)
    return out


def floors_text(bundle, level=None, box=None, feats=None):
    import shapely
    s = bundle.frame()['s']
    feats = feats if feats is not None else [f for f in bundle.read_features('geometry', 'walkable.geojson')
                                             if f['properties']['kind'] == 'walkable']
    lines = ['id | level | piece | h (yalm) | box u0 v0 u1 v1 | area (yalm²)']
    sel = shapely.box(*box) if box else None
    rows = []
    for f in feats:
        p = f['properties']
        if level is not None and p['level'] != level:
            continue
        if sel is not None and not f['geometry'].intersects(sel):
            continue
        rows.append((p['level'], -f['geometry'].area, f))
    for _, _, f in sorted(rows, key=lambda t: (t[0], t[1])):
        p = f['properties']
        lines.append(f'{f["id"]} | {p["level"]} | {p.get("piece", "-")} | {p["h"]} | '
                     f'{[round(x, 1) for x in f["geometry"].bounds]} | {round(f["geometry"].area / (s * s), 1)}')
    return '\n'.join(lines)


# ---- clusters ------------------------------------------------------------------------------------------------------

def clusters(sp, mask, g=2048):
    """Connected groups of the masked spans, per bake: [span index arrays], largest first."""
    from scipy import ndimage
    k = g / 512
    out = []
    for src in np.unique(sp['source'][mask]):
        sel = np.flatnonzero(mask & (sp['source'] == src))
        c = np.clip((sp['u'][sel] * k).astype(int), 0, g - 1)
        r = np.clip((sp['v'][sel] * k).astype(int), 0, g - 1)
        img = np.zeros((g, g), bool)
        img[r, c] = True
        lab, _ = ndimage.label(ndimage.binary_dilation(img, iterations=1), structure=np.ones((3, 3)))
        ids = lab[r, c]
        for i in np.unique(ids):
            out.append(sel[ids == i])
    out.sort(key=lambda a: -len(a))
    return out


def _box_of(sp, idx, pad=0.0):
    return [round(float(sp['u'][idx].min()) - pad, 1), round(float(sp['v'][idx].min()) - pad, 1),
            round(float(sp['u'][idx].max()) + pad, 1), round(float(sp['v'][idx].max()) + pad, 1)]


def hidden_blobs(sc, sp, status, hider, h_top, min_area=2.0, g=X.COVER_GRID):
    """Clusters of hidden and empty target floor: [{n, source, box, h, area_u2, hidden, empty, hiders: [(id, mesh,
    share, surface h)]}] with area at least min_area m.u.²."""
    k = g / 512
    out = []
    for idx in clusters(sp, (status == 'hidden') | (status == 'empty')):
        area = len(idx) * sp['cell_u2']
        if area < min_area:
            continue
        hid = idx[status[idx] == 'hidden']
        c = np.clip((sp['u'][hid] * k).astype(int), 0, g - 1)
        r = np.clip((sp['v'][hid] * k).astype(int), 0, g - 1)
        top = h_top[r, c]
        by = {}
        for k_ in np.unique(hider[hid]):
            by.setdefault(sc.ids[k_], []).append(k_)
        hs = []
        for mid, ks in by.items():
            m = np.isin(hider[hid], ks)
            hs.append((mid, sc.placed[ks[0]].mesh, round(int(m.sum()) / len(idx), 3),
                       [round(float(np.nanmin(top[m])), 1), round(float(np.nanmax(top[m])), 1)]))
        hs = sorted(hs, key=lambda t: (-t[2], t[0]))[:5]
        out.append({'n': len(out) + 1, 'source': str(sp['source'][idx[0]]), 'box': _box_of(sp, idx, 0.1),
                    'h': [round(float(sp['h'][idx].min()), 2), round(float(sp['h'][idx].max()), 2)],
                    'area_u2': round(area, 1), 'hidden': len(hid), 'empty': len(idx) - len(hid), 'hiders': hs})
    return out


def blob_selector(b):
    sel = {'box': b['box'], 'h': [round(b['h'][0] - 0.05, 2), round(b['h'][1] + 0.05, 2)]}
    if b['source'] != 'main':
        sel = {'source': b['source'], **sel}
    return sel


def hidden_text(layer, blobs, as_selectors=False):
    if as_selectors:
        lines = [f'# {layer}: paste a selector into target or exclude, or a drop into ops (check the h range first)']
        for b in blobs:
            lines.append(f'# blob {b["n"]}: {b["area_u2"]} m.u.², {b["source"]}')
            lines.append(json.dumps(blob_selector(b)))
            if b['hiders']:
                top = max(x[3][1] for x in b['hiders'])
                lines.append(json.dumps({'op': 'drop', 'ids': [x[0] for x in b['hiders']], 'box': b['box'],
                                         'h': [round(b['h'][0] + X.TOL, 1), round(top + 1.0, 1)],
                                         'why': f'what hides blob {b["n"]} of {layer} (fill in)'}))
        return '\n'.join(lines)
    lines = [f'{layer}: hidden (red) and empty (orange) target floor in clusters, largest first',
             'n | bake | box u0 v0 u1 v1 | floor h | m.u.² | hidden/empty spans | hiders (id mesh share surface h)']
    for b in blobs:
        lines.append(f'{b["n"]} | {b["source"]} | {b["box"]} | {b["h"][0]} to {b["h"][1]} | {b["area_u2"]} | '
                     f'{b["hidden"]}/{b["empty"]} | ' +
                     ('; '.join(f'{i} {m} {s:.0%} {h[0]}-{h[1]}' for i, m, s, h in b['hiders']) or '-'))
    return '\n'.join(lines) if blobs else f'{layer}: no hidden or empty floor clusters'


def bare_pieces(sc, sp, frame, ctx=None, g=X.COVER_GRID, min_area=1.0):
    """Reached floor with nothing drawn over it even untrimmed (collision with no visual mesh: an airship's deck, a
    gangway): [{n, source, box, h, area_u2, beside: [bakes within 2 m.u.], suggest: scenery op}]."""
    _, h_all, _ = X.render_layer(sc, None, sp, frame, g, ctx=ctx)
    k = g / 512
    c = np.clip(np.floor(sp['u'] * k).astype(int), 0, g - 1)
    r = np.clip(np.floor(sp['v'] * k).astype(int), 0, g - 1)
    d = max(int(round(sp['cell_u2'] ** 0.5 * k)), 1)            # as cover: one span off still counts as drawn
    bare = sp['reached'].copy()
    for dc, dr in ((0, 0), (d, 0), (-d, 0), (0, d), (0, -d)):
        bare &= np.isnan(h_all[np.clip(r + dr, 0, g - 1), np.clip(c + dc, 0, g - 1)])
    out = []
    for idx in clusters(sp, bare):
        area = len(idx) * sp['cell_u2']
        if area < min_area:
            continue
        box = _box_of(sp, idx, 0.1)
        h = [round(float(sp['h'][idx].min()), 2), round(float(sp['h'][idx].max()), 2)]
        near = sp['reached'] & ~bare & X.in_box(sp['u'], sp['v'], [box[0] - 2, box[1] - 2, box[2] + 2, box[3] + 2])
        out.append({'n': len(out) + 1, 'source': str(sp['source'][idx[0]]), 'box': box, 'h': h,
                    'area_u2': round(area, 1), 'beside': sorted({str(x) for x in sp['source'][near]}),
                    'suggest': {'op': 'scenery', 'box': box, 'h': [round(h[0] - 1, 1), round(h[1] + 1, 1)],
                                'why': 'collision-only floor with no visual mesh (a vehicle deck?): fill in'}})
    return out


# ---- probe ---------------------------------------------------------------------------------------------------------

def cut_ops_at(layer, sp, frame, u, v, g=2048, surf=None, tm=None):
    """[(op index, op, cut height here or None when the point is outside its box)] and the layer surface (raw: the
    highest target floor in this pixel, smoothed: as the cut uses it). `tm`, `surf`: extract.targets of the layer and
    their floor_surface on the g grid, when the caller has them."""
    tm = X.targets(layer, sp) if tm is None else tm
    k = g / 512
    c, r = min(int(u * k), g - 1), min(int(v * k), g - 1)
    in_px = tm & (np.clip((sp['u'] * k).astype(int), 0, g - 1) == c) & (np.clip((sp['v'] * k).astype(int), 0, g - 1) == r)
    raw = float(sp['h'][in_px].max()) if in_px.any() else None
    if surf is None and tm.any():
        surf = X.floor_surface(sp, tm, frame, g)
    smooth = float(surf[r, c]) if tm.any() else None
    out = []
    for i, op in enumerate(layer.get('ops', [])):
        if op['op'] != 'cut':
            continue
        if 'box' in op and not (op['box'][0] <= u <= op['box'][2] and op['box'][1] <= v <= op['box'][3]):
            out.append((i, op, None))
            continue
        out.append((i, op, (smooth if smooth is not None else 0.0) + op['above'] if 'above' in op else op['h']))
    return out, raw, smooth


class Probed:
    """What every probe of a layer reads, loaded once: the scene, the floor spans, the layer and its cut."""

    def __init__(self, bundle, layer_name, client=None, trim_path=None):
        self.frame = bundle.frame()
        self.sc = X.scene(bundle, client)
        trim = X.read_trim(bundle, trim_path)
        self.sp = X.floor_spans(bundle, trim)
        self.layer = X.layer_named(trim, layer_name)
        self.targets = X.targets(self.layer, self.sp)
        self.surf = X.floor_surface(self.sp, self.targets, self.frame, 2048) if self.targets.any() else None
        self.cut = X.cut_raster(self.layer, self.sp, self.frame, surf=self.surf)


def probes(bundle, layer_name, points, r=1.0, client=None, trim_path=None):
    """Many points of a layer in one run: ([a line per point: the floor there and whether the picture shows it, what is
    on top, the cut], [the whole probe text of each])."""
    from .texture import context
    d, ctx = Probed(bundle, layer_name, client, trim_path), context()
    rows, texts = [], []
    try:
        for u, v in points:
            said = {}
            texts.append(probe(bundle, layer_name, u, v, r, ctx=ctx, data=d, said=said))
            by = {}
            for src, h, st in said['floors']:
                by.setdefault((src, st), []).append(h)
            floors = ', '.join(f'{st} {min(hs)}{f" to {max(hs)}" if min(hs) < max(hs) else ""}'
                               f'{"" if src == "main" else f" ({src})"}' for (src, st), hs in by.items())
            cut = '-' if said['cut'] is None else f'{said["cut"]:.1f} (ops[{said["cut_by"]}])'
            rows.append(f'{u:g} {v:g} | {floors or "none"} | {said["top"]} | {cut}')
    finally:
        ctx.release()
    return ['point | floors within ' + f'{r:g} m.u.: h and status | top surface | cut here'] + rows, texts


def probe(bundle, layer_name, u, v, r=1.0, client=None, trim_path=None, ctx=None, data=None, said=None):
    """Text: what sets the picture at one point of a layer. `data`: a Probed the caller has; `said`: a dict that gets
    the floors [(bake, h, status)], the top surface and the cut."""
    from .texture import context
    d = data or Probed(bundle, layer_name, client, trim_path)
    frame, sc, sp, layer, tm = d.frame, d.sc, d.sp, d.layer, d.targets
    lines = [f'probe {bundle.map} layer {layer_name} at ({u:g}, {v:g}), spans within {r:g} m.u.']
    # the picture here, as cover renders it
    own = ctx is None
    ctx = ctx or context()
    try:
        side = max(2 * r, 1.0)
        view = (u - side / 2, v - side / 2, side)
        px = max(int(round(side * X.COVER_GRID / 512)), 8)
        _, h, top = X.render_layer(sc, layer, sp, frame, px, view, ctx, d.cut)
        _, h_all, _ = X.render_layer(sc, None, sp, frame, px, view, ctx)
    finally:
        if own:
            ctx.release()
    kk = px / side

    def at(img, uu, vv):
        return img[min(max(int((vv - view[1]) * kk), 0), px - 1), min(max(int((uu - view[0]) * kk), 0), px - 1)]

    near = (np.abs(sp['u'] - u) <= r) & (np.abs(sp['v'] - v) <= r)
    groups = {}
    for i in np.flatnonzero(near):
        top_h = at(h, sp['u'][i], sp['v'][i])
        st = ('vehicle' if sp['vehicle'][i] else 'not floor' if sp['notfloor'][i] else 'unreached' if not sp['reached'][i] else
              'untargeted' if not tm[i] else 'bare' if np.isnan(at(h_all, sp['u'][i], sp['v'][i])) else
              'empty' if np.isnan(top_h) else 'hidden' if top_h > sp['h'][i] + X.TOL else 'visible')
        key = (str(sp['source'][i]), int(sp['level'][i]), round(float(sp['h'][i]), 1), st)
        groups[key] = groups.get(key, 0) + 1
    lines.append('floor spans: bake | level | h | status | spans')
    lines += [f'  {s} | {lv} | {hh} | {st} | {n}' for (s, lv, hh, st), n in
              sorted(groups.items(), key=lambda t: (-t[0][2], t[0][0]))] or ['  none (no floor here)']
    cuts, raw, smooth = cut_ops_at(layer, sp, frame, u, v, surf=d.surf, tm=tm)
    lines.append(f'layer floor surface here: raw {"-" if raw is None else f"{raw:.2f}"} (highest target floor in this '
                 f'0.25 m.u. pixel), smoothed {"-" if smooth is None else f"{smooth:.2f}"} (filled from the nearest '
                 f'floor and averaged over {X.SMOOTH_YALM:g} yalm: `above` cuts sit on this)')
    live = [(i, op, c) for i, op, c in cuts if c is not None]
    if live:
        i, op, c = min(live, key=lambda t: t[2])
        how = f'above {op["above"]:g} over the smoothed surface' if 'above' in op else f'fixed h {op["h"]:g}'
        lines.append(f'cut here: {c:.2f}, set by ops[{i}] ({how}); the other cuts: ' +
                     (', '.join(f'ops[{j}] {"-" if cc is None else f"{cc:.2f}"}' for j, _, cc in cuts if j != i)
                      or 'none'))
        cut_h = c
    else:
        lines.append('cut here: none' + (f' (cuts outside their box: {", ".join(f"ops[{j}]" for j, _, _ in cuts)})'
                                         if cuts else ''))
        cut_h = None
    th, tk = at(h, u, v), int(at(top, u, v))
    lines.append('top surface (as rendered): ' + ('nothing drawn' if np.isnan(th) or tk < 0 else
                                                  f'h {th:.2f}, {sc.ids[tk]} {sc.placed[tk].mesh}'))
    if said is not None:
        order = sorted(groups.items(), key=lambda t: (-t[0][2], t[0][0]))
        said.update(floors=list(dict.fromkeys((src, hh, st) for (src, _, hh, st), _ in order)), cut=cut_h,
                    cut_by=min(live, key=lambda t: t[2])[0] if live else None,
                    top=lines[-1].partition(': ')[2])
    # every surface over the point and what the layer does to it
    s = soup(sc, frame)
    rows = near_rows(sc, [u, v, u, v])
    (rr, hh), = heights_at(sc, [[u, v]], rows)
    ops = layer.get('ops', [])
    lines.append('surfaces over the point, highest first, down to 3 under the top: h | mesh | fate in this layer')
    found, under = False, 0
    for row, hv in zip(rr, hh):
        if found:
            under += 1
            if under > 3:
                break
        k_, t = int(s.k[row]), int(s.t[row])
        p = sc.placed[k_]
        dropped = [i for i, op in enumerate(ops) if op['op'] == 'drop' and _hit(op, sc, k_, t)]
        kept = [i for i, op in enumerate(ops) if op['op'] == 'keep' and _hit(op, sc, k_, t)]
        scen = [i for i, op in enumerate(ops) if op['op'] == 'scenery' and _hit(op, sc, k_, t)]
        fate = []
        if kept:
            fate.append(f'kept by ops[{",".join(map(str, kept))}]')
        elif dropped:
            fate.append(f'dropped by ops[{",".join(map(str, dropped))}]')
        elif cut_h is not None and hv > cut_h:
            fate.append('above the cut')
        if p.blend:
            fate.append('blended (not a top surface)')
        if scen:
            fate.append(f'scenery (ops[{",".join(map(str, scen))}])')
        alive = not fate or fate[0].startswith('kept') or fate[0].startswith('scenery')
        if alive and not p.blend and not found:
            fate.insert(0, 'TOP')
            found = True
        lines.append(f'  {hv:.2f} | {sc.ids[k_]} {p.mesh} | {", ".join(fate) or "shows"}')
    if not len(rr):
        lines.append('  none')
    return '\n'.join(lines)


def _hit(op, sc, k, t):
    m = X.tri_match(op, sc, k)
    return m is not None and bool(m[t])


# ---- pictures ------------------------------------------------------------------------------------------------------

def ruled_box(img, box, margin=34):
    """A picture of box (u0, v0, u1, v1) with a map-unit ruler on all four sides."""
    from PIL import Image, ImageDraw
    w, h = img.size
    span = max(box[2] - box[0], box[3] - box[1])
    step = next(s for s in (1, 2, 4, 8, 16, 32, 64, 128) if span / s <= 12)
    out = Image.new('RGB', (w + 2 * margin, h + 2 * margin), (255, 255, 255))
    out.paste(img, (margin, margin))
    d = ImageDraw.Draw(out, 'RGBA')
    f = X.font(13)
    for axis, (a0, a1, size) in enumerate(((box[0], box[2], w), (box[1], box[3], h))):
        for t in np.arange(np.ceil(a0 / step) * step, a1 + 1e-6, step):
            x = margin + (t - a0) / (a1 - a0) * size
            if axis == 0:
                d.line([(x, margin), (x, margin + h)], fill=(0, 0, 0, 40))
                d.text((x, margin / 2), f'{t:g}', fill=(0, 0, 0), font=f, anchor='mm')
                d.text((x, margin * 1.5 + h), f'{t:g}', fill=(0, 0, 0), font=f, anchor='mm')
            else:
                d.line([(margin, x), (margin + w, x)], fill=(0, 0, 0, 40))
                d.text((margin / 2, x), f'{t:g}', fill=(0, 0, 0), font=f, anchor='mm')
                d.text((margin * 1.5 + w, x), f'{t:g}', fill=(0, 0, 0), font=f, anchor='mm')
    return out


def box_px(box, px):
    """(width, height) in pixels of a box whose longer side is px."""
    w, h = box[2] - box[0], box[3] - box[1]
    s = px / max(w, h)
    return max(int(round(w * s)), 1), max(int(round(h * s)), 1)


def render_box(sc, layer, sp, frame, box, px, ctx, filt=None, cut=None):
    """The texture of a layer (None: untrimmed) over a box of any aspect, its longer side px, with `filt` on it."""
    from PIL import Image
    v = X.parse_view(box)
    rgb, _, _ = X.render_layer(sc, layer, sp, frame, px, v, ctx, cut)
    rgb = X.filtered_layer(filt, rgb, v, sc, layer, sp, frame, ctx, cut)
    k = px / v[2]
    x0, y0 = int(round((box[0] - v[0]) * k)), int(round((box[1] - v[1]) * k))
    w, h = box_px(box, px)
    return Image.fromarray(rgb).crop((x0, y0, x0 + w, y0 + h))


def gamemap_box(bundle, box, px, filt=None):
    """The game map over a box, moved by its measured shift, with `filt` on it; None without one."""
    from PIL import Image
    from . import imgio
    p = os.path.join(bundle.cache, 'gamemap.webp')
    if not os.path.exists(p):
        return None, 'no game map for this map'
    side = imgio.sidecar(bundle.cache, 'gamemap') or {}
    sh = (side.get('shift') or {}).get('map_units', [0.0, 0.0])
    img = Image.open(p).convert('RGB')
    k = img.width / 512
    crop = [(box[0] + sh[0]) * k, (box[1] + sh[1]) * k, (box[2] + sh[0]) * k, (box[3] + sh[1]) * k]
    crop = tuple(int(round(c)) for c in crop)
    out = img.crop(crop).resize(box_px(box, px), Image.LANCZOS)
    if filt:
        at = [X.tiles_at(crop[i] / k, (crop[i + 2] - crop[i]) / k, n) for i, n in ((1, out.height), (0, out.width))]
        whole = lambda: np.asarray(img.resize((X.XI.SIZE, X.XI.SIZE), Image.BICUBIC))
        out = Image.fromarray(X.filtered(filt, np.asarray(out), at, whole, paper=False))
    return out, \
        f'game map moved by ({0 - sh[0] + 0:g}, {0 - sh[1] + 0:g}) m.u. to fit the data'


def compare_view(bundle, layer_name, kind, box=None, px=600, client=None, trim_path=None, views=None,
                 filt=None):
    """kind gamemap: the game map over the box; compare: game map | untrimmed | trimmed (the layer) side by side,
    the same ruler on each. The box keeps its aspect. `filt`: the ximap.Filter on every picture.
    Returns (path, text)."""
    from .texture import context
    box = list(box or [0.0, 0.0, 512.0, 512.0])
    frame = bundle.frame()
    gm, note = gamemap_box(bundle, box, px, filt)
    tiles = []
    if gm is not None:
        tiles.append(X.captioned(ruled_box(X.filter_line(gm, filt), box), 'game map'))
    if kind == 'compare':
        sc = X.scene(bundle, client)
        trim = X.read_trim(bundle, trim_path)
        layer = X.layer_named(trim, layer_name or (trim['layers'][0]['name'] if trim['layers'] else 'none'))
        cut = X.kept_cut(bundle, trim, layer)
        ctx = context()
        try:
            for lay, said in ((None, 'untrimmed'), (layer, f'trimmed: {layer["name"]}')):
                img = X.filter_line(render_box(sc, lay, None, frame, box, px, ctx, filt, cut if lay else None), filt)
                tiles.append(X.captioned(ruled_box(img, box), said))
        finally:
            ctx.release()
    if not tiles:
        raise SystemExit(note)
    img = X.row(tiles)
    tag = '-'.join(f'{x:g}' for x in box)
    name = f'{layer_name or "none"}-{kind}-{tag}{"-" + filt.tag if filt else ""}.png'
    path = os.path.join(views, name) if views else bundle.path(X.OUT_DIR, 'views', name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path, compress_level=1)
    return path, note


# ---- walls ---------------------------------------------------------------------------------------------------------

def near_box(lay, frame, box, pad=8.0):
    """The layer with only the geometry and the floor within pad map units of a box (512 frame)."""
    from .geolines import detect as D
    uv = D.to_px(frame, lay.tri.reshape(-1, 3), 512).reshape(-1, 3, 2)
    keep = ((uv[:, :, 0].max(1) >= box[0] - pad) & (uv[:, :, 0].min(1) <= box[2] + pad) &
            (uv[:, :, 1].max(1) >= box[1] - pad) & (uv[:, :, 1].min(1) <= box[3] + pad))
    x0, y0, x1, y1 = (int(round(v * 4)) for v in (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad))

    def cut(a):                                   # floor well inside the kept triangles' own reach only
        if a is None:
            return None
        out = np.full_like(a, np.nan)
        w = (slice(max(y0, 0), max(y1, 0)), slice(max(x0, 0), max(x1, 0)))
        out[w] = a[w]
        return out
    return dataclasses.replace(lay, tri=lay.tri[keep], alpha=lay.alpha[keep], scenery=lay.scenery[keep],
                               walk=cut(lay.walk), floor=cut(lay.floor), water=cut(lay.water))


def tracing_diff(name, before, after, changed, ppy):
    """What a layer's settings did to its lines against the defaults, as text."""
    from .geolines import measure as M
    q = [M.quality([ln.pts[:, :2] for ln in ls], [ln.closed for ln in ls], [ln.height() for ln in ls])
         for ls in (before, after)]
    short = [sum(ln.length() < TS.Tracing.shortest_line_yalm * ppy for ln in ls) for ls in (before, after)]
    rows = [('lines', *(len(ls) for ls in (before, after))), ('length px', *(round(x['length_px']) for x in q)),
            ('loose ends', *(x['free_ends'] for x in q)),
            (f'pieces under {TS.Tracing.shortest_line_yalm:g} yalm', *short)]
    return f'{name}: {TS.text(changed)}, against the defaults: ' + ', '.join(
        f'{what} {a} -> {b} ({b - a:+d})' for what, a, b in rows)


def walls_preview(bundle, trim, layer_name=None, box=None, views=None, client=None, px=1200, tries=None):
    """Traces the wall lines of the trim (one layer, or all) into views/: walls-<tag>.svg and a PNG of the lines over
    the layer's texture; what it traced stays in the cache's geometry/traces/, for agent-out and the next preview. With a
    box, only geometry near it is traced (lines at the box's edge may be cut short). tries: tracing settings ({name: value})
    over the trim's, for this preview only. Where a layer's settings are not the defaults the text says what they
    changed. Returns (text, svg path, png paths)."""
    from PIL import ImageDraw
    from . import watersurface as WS
    from .geolines import detect as D, walls as W
    from .texture import context
    frame = bundle.frame()
    sc = X.scene(bundle, client)
    sp = X.floor_spans(bundle, trim)
    t = resolve_names(trim, sc)
    if layer_name:
        X.layer_named(t, layer_name)                              # says which layers there are
    if tries:
        t = {**t, 'layers': [{**lay, TS.KEY: {**lay.get(TS.KEY, {}), **tries}} for lay in t['layers']]}
    groups, lines = [], []
    layers = D.load_layers(sc, sp, t, frame, layer_name, WS.raster(WS.surfaces(bundle, client), frame))
    t = {**t, 'layers': [lay for lay in t['layers'] if not layer_name or lay['name'] == layer_name]}
    if box is not None:
        layers = [near_box(lay, frame, box) for lay in layers]
    plain = [dataclasses.replace(lay, tracing=TS.Tracing()) for lay in layers if lay.tracing.changed()]
    cache = bundle.path(*X.TRACES)                                # agent-out's replay finds them
    if box is not None:
        cache = os.path.join(cache, 'box')                        # apart: a round of tries near boxes drops none of those
    got = W.trace(layers + plain, frame, cache=cache)
    base = {lay.name: g for lay, g in zip(plain, got[len(layers):])}
    for lay, (ln, st) in zip(layers, got):
        changed = lay.tracing.changed()
        was = base[lay.name][0] if changed else None
        if box is not None:
            b = [x * 4 for x in box]
            ln, was = ([x for x in ls or [] if (x.pts[:, 0].max() >= b[0]) and (x.pts[:, 0].min() <= b[2]) and
                        (x.pts[:, 1].max() >= b[1]) and (x.pts[:, 1].min() <= b[3])] for ls in (ln, was))
        groups.append((lay.name, ln))
        ck = st.get('check', {})
        lines.append(f'{lay.name}: {len(ln)} lines, {sum(x.length() for x in ln):.0f} px, '
                     f'{st.get("clean_rounds")} clean-up rounds, check {ck}, tidy {st.get("tidy")}, '
                     f'{st.get("seconds")} s')
        if changed:
            lines.append(tracing_diff(lay.name, was, ln, changed, frame['s'] * 4))
    if len(layers) > 1:
        was = sum(len(ls) for _, ls in groups)
        groups = W.once(groups, layers, frame)
        lines.append(f'{was - sum(len(ls) for _, ls in groups)} lines another layer has too are there once (data-also)')
    if tries:
        lines.append(f'--try saves nothing: mg trim set <layer>.{TS.KEY}.<name> <value> does')
    tag = '-'.join([layer_name or 'all'] + ([f'{x:g}' for x in box] if box else []))
    folder = views or bundle.path(X.OUT_DIR, 'views')
    os.makedirs(folder, exist_ok=True)
    svg_path = os.path.join(folder, f'walls-{tag}.svg')
    from .imgio import atomic_write
    atomic_write(svg_path, W.svg(groups))
    pngs = []
    vbox = list(box) if box else [0.0, 0.0, 512.0, 512.0]
    ctx = context()
    try:
        for name, ln in groups:
            img = render_box(sc, X.layer_named(t, name), sp, frame, vbox, px, ctx)
            img = img.point(lambda c: int(c * 0.55 + 255 * 0.45))
            d = ImageDraw.Draw(img)
            k = img.width / (vbox[2] - vbox[0])
            for x in ln:
                pts = [((p[0] / 4 - vbox[0]) * k, (p[1] / 4 - vbox[1]) * k) for p in x.ring()[:, :2]]
                d.line(pts, fill=(224, 32, 192), width=2)
            p = os.path.join(folder, f'walls-{tag}-{name}.png')
            ruled_box(img, vbox).save(p)
            pngs.append(p)
    finally:
        ctx.release()
    if box:
        lines.append('traced near the box only: a line crossing its edge may stop short of where the full trace ends it')
    return '\n'.join(lines), svg_path, pngs


def svg_lines(path):
    """{layer: [(id, LineString)]} of a walls.svg (groups walls-<layer>, paths with M/L/Z)."""
    import xml.etree.ElementTree as ET
    import shapely
    ns = '{http://www.w3.org/2000/svg}'
    out = {}
    root = ET.parse(path).getroot()
    for g in root.iter(f'{ns}g'):
        gid = g.get('id', '')
        name = gid[len('walls-'):] if gid.startswith('walls-') else gid
        for p in g.iter(f'{ns}path'):
            d = p.get('d', '')
            nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?(?:e-?\d+)?', d)]
            pts = list(zip(nums[0::2], nums[1::2]))
            if 'Z' in d.upper() and pts:
                pts.append(pts[0])
            if len(pts) >= 2:
                out.setdefault(name, []).append((p.get('id'), shapely.LineString(pts)))
    return out


def walls_diff(old_path, new_path, tol=1.5):
    """Lines kept (within tol px), moved (overlapping but further), removed and added, per layer, from one walls.svg
    to another, matched by geometry (ids may differ). Returns (text, dict)."""
    import shapely
    old, new = svg_lines(old_path), svg_lines(new_path)
    res, lines = {}, [f'walls diff {old_path} -> {new_path} (geometry match, {tol:g} px)']
    for name in sorted(set(old) | set(new)):
        a, b = old.get(name, []), new.get(name, [])
        tree = shapely.STRtree([g for _, g in b]) if b else None
        used, same, moved, gone = set(), [], [], []
        for ida, ga in a:
            best = None
            if tree is not None:
                for j in tree.query(ga.buffer(tol * 4)):
                    j = int(j)
                    gb = b[j][1]
                    hd = ga.hausdorff_distance(gb)
                    cover = ga.buffer(tol * 2).intersection(gb).length / max(gb.length, 1e-9)
                    back = gb.buffer(tol * 2).intersection(ga).length / max(ga.length, 1e-9)
                    score = (hd <= tol, max(cover, back), -hd)
                    if (hd <= tol or max(cover, back) >= 0.5) and (best is None or score > best[0]):
                        best = (score, j, hd)
            if best is None:
                gone.append(ida)
            elif best[2] <= tol and best[1] not in used:
                same.append((ida, b[best[1]][0]))
                used.add(best[1])
            else:
                moved.append((ida, b[best[1]][0], round(best[2], 1)))
                used.add(best[1])
        added = [b[j][0] for j in range(len(b)) if j not in used]
        res[name] = {'same': same, 'moved': moved, 'removed': gone, 'added': added}
        lines.append(f'{name}: {len(same)} same, {len(moved)} moved or reshaped, {len(gone)} removed, {len(added)} '
                     f'added ({len(a)} -> {len(b)} lines)')
        if moved:
            lines.append('  moved (old -> new, furthest px): ' + ', '.join(f'{x} -> {y} ({d})' for x, y, d in moved[:40]))
        if gone:
            lines.append('  removed: ' + ', '.join(gone[:60]) + (' ...' if len(gone) > 60 else ''))
        if added:
            lines.append('  added: ' + ', '.join(added[:60]) + (' ...' if len(added) > 60 else ''))
        renamed = [(x, y) for x, y in same if x != y]
        if renamed:
            lines.append(f'  same line, new id: {len(renamed)} (' + ', '.join(f'{x} -> {y}' for x, y in renamed[:20]) +
                         (' ...' if len(renamed) > 20 else '') + ')')
    return '\n'.join(lines), res


# ---- command line --------------------------------------------------------------------------------------------------

def trim_main(argv=None):
    """`mg trim <map> <action> ...` (also `mg extract trim`): schema-checked edits of the surveyor's trim."""
    p = argparse.ArgumentParser(prog='mg trim', description=trim_main.__doc__, epilog=TS.help_text(),
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('map')
    p.add_argument('action', choices=['show', 'validate', 'add-op', 'rm-op', 'set', 'unset', 'add-sel', 'rm-sel',
                                      'layer', 'restore', 'history'])
    p.add_argument('args', nargs='*', help='add-op L JSON [AT] | rm-op L I | set PATH JSON | unset PATH | '
                   'add-sel L target|exclude JSON | rm-sel L target|exclude I | layer add NAME [JSON] | layer rm NAME '
                   '| restore N | show [L]. A PATH names a layer first: L0.why, L0.ops[2].above, L0.target[0].h, L0.tracing.waist_yalm')
    p.add_argument('--file', help='the trim to edit (default out/trim.json in the surveyor\'s sandbox)')
    p.add_argument('--dry-run', action='store_true', help='print the diff, write nothing')
    p.add_argument('--cover', action='store_true', help='run cover on the result (and keep it in the history)')
    a = p.parse_args(argv)
    from . import zonefile
    from .bundle import Bundle
    b = Bundle(zonefile.told(a.map))
    if a.action == 'history':
        print(history_text(history_dir(b)))
        return 0
    if a.action in ('show', 'validate') and not a.file:
        path = source = X.working_trim(b)
    else:
        path = edit_target(b, a.file)
        source = edit_source(b, path, a.file)
    trim = read_file(source)
    if a.action == 'show':
        print(f'trim: {path}')
        print(show(trim, a.args[0] if a.args else None))
        return 0
    if a.action == 'validate':
        errs = check_trim(trim)
        print(f'trim: {path}')
        print('\n'.join(errs) if errs else 'valid')
        return 1 if errs else 0
    if a.action == 'restore':
        if len(a.args) != 1:
            raise SystemExit('restore N: a cover run number (see `mg trim <map> history`)')
        n, _, new = load_history(history_dir(b), a.args[0])
    else:
        try:
            new = edit(trim, a.action, a.args)
        except (IndexError, ValueError) as e:
            raise SystemExit(f'{a.action}: missing or bad arguments ({e}); see --help') from None
    errs = check_trim(new)
    print(f'trim: {path}' + ('' if source == path else f' (not there yet: starting from {source})'))
    print(diff_text(trim, new))
    if errs:
        print('not written, the result does not check:\n' + '\n'.join(f'  {e}' for e in errs))
        return 1
    if a.dry_run:
        print('dry run: not written')
        return 0
    write_file(path, new)
    print('written')
    if a.cover:
        text, report, _ = X.cover_all(b, trim=new)
        n = save_history(history_dir(b), new, report, path)
        print(text)
        print(f'cover run {n} kept in {history_dir(b)}')
    return 0
