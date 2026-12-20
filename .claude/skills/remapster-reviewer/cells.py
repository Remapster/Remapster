"""The reviewer's pictures: one folder per map cell with something drawn in it, cut with ximap (SPEC 26, 27, 29).

    <sandbox>/mgpy <sandbox>/skill/cells.py [--cells H-9 I-9] [--workers N] [--cache DIR] [--ids all|none|...]

`agent-in --role reviewer` runs it, so the folders are there when the reviewer starts; run it again only to recut
some cells. It reads only the sandbox (review-in/), through the sandbox's own ximap.py, and writes views/cells/<cell>/,
each picture showing the cell and its 8 neighbours at zoom 4 (1536 px), with the grid: map, roles, height.<layer>,
texture.<layer>, original, and sheet (all of them side by side, smaller), as WebP. map and roles carry the element ids
(ximap --ids: drawing, decor and traced lines, by status colour; --ids none leaves them off); the cached types do not.
Each picture has its ximap sidecar <picture>.json, so `xi px views/cells/H-9/map.webp IX IY` gives map px, on the
sheet too. A cell counts as drawn when the
floorplan has anything in it. It replaces a cell's earlier folder.

The cells are cut in parallel, by up to --workers processes (default: the CPUs, at most 6). With --cache (agent-in
gives the run folder's cells-cache/), the height, texture and original pictures are kept there under a key made of the
contents of the files they are drawn from, ximap.py and this file: only the map and roles change between reviews, so
the next review copies those three instead of drawing them again.

Picking and logging (the reviewer's; they report, never refuse):

    <sandbox>/mgpy <sandbox>/skill/cells.py next [--changed | --findings]   the next cell not opened in this review:
                                                                            logs it as opened, prints its pictures
    <sandbox>/mgpy <sandbox>/skill/cells.py open CELL [CELL ...]            log cells you opened yourself
    <sandbox>/mgpy <sandbox>/skill/cells.py status [--json]                 drawn, opened, changed, findings, and
                                                                            which of them are not opened yet
    <sandbox>/mgpy <sandbox>/skill/cells.py findings [--id F012] [--zoom Z] [--maps TYPES]
                                                                            each open finding's box with its ids
                                                                            (ximap --finding), cropped into
                                                                            views/findings/<id>/ (logged)

The log is views/cells/coverage.log, one line a cell opened: time, review (loop.review from round.json), cell, how.
The cut writes views/cells/index.json (the drawn cells). Changed cells are those `svgq diff --cells` names between
previous/ (what the last review saw) and the placed drawing.svg, decor.svg and labels.json. Findings are read from
out/findings.json, else findings.json: a list, or {"findings": [...]}, each open one (no status, or "open") with a
`box` in px or a `cell` (H-6 or H-6/b3), and optionally `evidence`, the picture types to crop.
"""
import argparse
import hashlib
import json
import re
import math
import os
import shutil
import sys
import time
from concurrent.futures import ProcessPoolExecutor

sys.dont_write_bytecode = True      # nothing written beside the sandbox's ximap.py
BOX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # the sandbox: skill/ is in it
sys.path.insert(0, BOX)
import ximap as X                   # noqa: E402  the sandbox's own copy
import numpy as np                  # noqa: E402
from PIL import Image, ImageDraw    # noqa: E402

ZOOM = 4
TYPES = 'map,roles,height:all,texture:all,original'
KEPT = {'height': 'heightmap.', 'texture': 'texturemap.', 'original': 'gamemap.'}   # cached type: its files' prefix
MAX_WORKERS = 6                     # each process may hold decoded 8192 px pictures (ximap.WORKERS threads each)
LOSSLESS = ('map', 'roles')
MARKED = ('map', 'roles')           # the types the ids are drawn on (ximap --ids); the cached ones stay plain


class Place(X.Sandbox):
    """The sandbox, with sources named without agent-in's time, so a cached picture says the same as a new one."""

    def stamp(self, path):
        rel = X.rel_in(path, self.base) or path
        return 'placed by agent-in' if rel in self.placed() else super().stamp(path)


def drawn_cells(place):
    """[(column 0-14, row 0-14)] of the cells the floorplan draws in."""
    v = X.View(place, (0, 0, X.SIZE, X.SIZE), 1)
    plan = np.asarray(X.draw_floorplan(v, None).img).astype(int)
    ink = np.abs(plan - np.array(X.paper(v))).sum(-1) > 12
    out = []
    for r in range(X.CELLS):
        for c in range(X.CELLS):
            y, x = X.ORIGIN + r * X.CELL, X.ORIGIN + c * X.CELL
            if ink[y:y + X.CELL, x:x + X.CELL].any():
                out.append((c, r))
    return out


def name(c, r):
    return f'{chr(65 + c)}-{r + 1}'


def labels(place):
    """The labels of TYPES as ximap names them: [(label, type key)]."""
    return [(label, t.key) for label, t, _ in X.wanted(place, TYPES)]


def file_sha(path, memo={}):
    if path not in memo:
        h = hashlib.sha256()
        with open(path, 'rb') as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b''):
                h.update(chunk)
        memo[path] = h.hexdigest()
    return memo[path]


def key_of(label, kind, cell):
    """The cache key of a cached type's picture of a cell: its inputs' contents, the code, the cell and the zoom."""
    h = hashlib.sha256(f'{label}|{cell}|{ZOOM}|{TYPES}'.encode())
    names = sorted(n for n in os.listdir(BOX) if n.startswith(KEPT[kind]) or n == 'frame.json')
    for n in names + ['ximap.py', os.path.join('skill', 'cells.py')]:
        h.update(n.encode() + file_sha(os.path.join(BOX, n)).encode())
    return h.hexdigest()[:32]


def save(img, path, label):
    lossless = label.split(':')[0] in LOSSLESS
    tmp = path + '.tmp.webp'
    img.save(tmp, lossless=lossless, quality=88, method=1 if lossless else 4)
    os.replace(tmp, path)


def sidecar_of(path):
    return os.path.splitext(path)[0] + '.json'


def sheet(folder, order, box=None):
    """All the cell's pictures side by side, smaller, each with its name over it; its sidecar places each panel."""
    imgs = [(label, Image.open(os.path.join(folder, f'{label.replace(":", ".")}.webp'))) for label in order
            if os.path.exists(os.path.join(folder, f'{label.replace(":", ".")}.webp'))]
    if not imgs:
        return
    cols = math.ceil(math.sqrt(len(imgs)))
    rows = math.ceil(len(imgs) / cols)
    side = min(768, 3072 // cols)
    head = 24
    out = Image.new('RGB', (cols * side, rows * (side + head)), X.WHITE)
    d = ImageDraw.Draw(out)
    panels, side_doc = [], None
    for i, (label, img) in enumerate(imgs):
        x, y = i % cols * side, i // cols * (side + head)
        d.text((x + 6, y + 4), label, fill=(0, 0, 0), font=X.font(16))
        f = side / img.width
        out.paste(img.convert('RGB').resize((side, side), Image.LANCZOS), (x, y + head))
        img.close()
        try:
            with open(sidecar_of(os.path.join(folder, f'{label.replace(":", ".")}.webp')), encoding='utf-8') as fh:
                meta = json.load(fh)
        except (OSError, ValueError):
            continue
        side_doc = side_doc or meta
        for pn in meta.get('panels', []):
            (ox, oy), (w, h) = pn['origin'], pn['size']
            panels.append({'type': label, 'origin': [x + ox * f, y + head + oy * f], 'scale': pn['scale'] * f,
                           'size': [w * f, h * f]})
    save(out, os.path.join(folder, 'sheet.webp'), 'sheet')
    if side_doc:
        with open(os.path.join(folder, 'sheet.json'), 'w', encoding='utf-8') as fh:
            json.dump({**side_doc, 'type': 'sheet', 'panels': panels}, fh, indent=1)


_place = None


def _init():
    global _place
    X.safe_output()
    _place = Place(BOX)


def cut(job):
    """Cut one cell: the cached types from the cache where their key is there, the others with ximap. Returns
    (cell, [missing lines], [cache keys used], cached pictures copied)."""
    c, r, root, cache, ids = job
    place = _place
    cell = name(c, r)
    folder = os.path.join(root, cell)
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)
    order = labels(place)
    keys, todo, copied = {}, [], 0
    for label, kind in order:
        k = key_of(label, kind, cell) if cache and kind in KEPT else None
        dst = os.path.join(folder, f'{label.replace(":", ".")}.webp')
        if k and os.path.exists(os.path.join(cache, f'{k}.webp')) and os.path.exists(os.path.join(cache, f'{k}.json')):
            shutil.copyfile(os.path.join(cache, f'{k}.webp'), dst)
            shutil.copyfile(os.path.join(cache, f'{k}.json'), sidecar_of(dst))
            copied += 1
        else:
            todo.append(label)
        if k:
            keys[label] = k
    missing = []
    x, y = X.ORIGIN + (c - 1) * X.CELL, X.ORIGIN + (r - 1) * X.CELL
    box = (x, y, x + 3 * X.CELL, y + 3 * X.CELL)
    marked = [label for label in todo if label.split(':')[0] in MARKED] if ids else []
    plain = [label for label in todo if label not in marked]
    for group, with_ids in ((marked, ids), (plain, ())):
        if not group:
            continue
        tmp = os.path.join(folder, 'png')
        _, written, miss, _ = X.crop(place, box, ZOOM, ','.join(group), grid=True, out=tmp, sheet_too=False,
                                     ids=with_ids)
        for path, _, label in written:            # stable names, and WebP: a tenth of the PNG's bytes
            with Image.open(path) as img:
                img.load()
                dst = os.path.join(folder, f'{label.replace(":", ".")}.webp')
                save(img, dst, label)
            if os.path.exists(sidecar_of(path)):  # ximap's sidecar: `xi px` on the WebP
                shutil.copyfile(sidecar_of(path), sidecar_of(dst))
            if label in keys:
                for ext, src in (('.json', sidecar_of(dst)), ('.webp', dst)):
                    if os.path.exists(src):
                        tmp_c = os.path.join(cache, f'{keys[label]}.{os.getpid()}.tmp')
                        shutil.copyfile(src, tmp_c)
                        os.replace(tmp_c, os.path.join(cache, f'{keys[label]}{ext}'))
        shutil.rmtree(tmp, ignore_errors=True)
        missing += [f'{label}: {why}' for label, why in miss]
    sheet(folder, [label for label, _ in order], box)
    return cell, missing, list(keys.values()), copied


def workers_for(n, asked=None):
    return max(1, min(n, asked or min(os.cpu_count() or 1, MAX_WORKERS)))


# ---- picking and logging -------------------------------------------------------------------------------------------------

LOG = 'coverage.log'
INDEX = 'index.json'
COMPARED = ('drawing.svg', 'decor.svg', 'labels.json')
CELL_RE = re.compile(r'^([A-O])-(\d{1,2})(?:/([a-d])([1-4]))?$')


def cells_root():
    return os.path.join(BOX, 'views', 'cells')


def review_key():
    """'loop.review' of round.json, or '-' when the sandbox has none."""
    try:
        with open(os.path.join(BOX, 'round.json'), encoding='utf-8') as fh:
            rd = json.load(fh)
        return f'{rd.get("loop", 1)}.{rd["review"]}'
    except (OSError, ValueError, KeyError):
        return '-'


def order(c):
    m = CELL_RE.match(c)
    return (int(m.group(2)), m.group(1)) if m else (99, c)


def parse_cell(text):
    """(column, row, px box) of 'H-6' or 'H-6/b3' (the sub-cell's box)."""
    main_, _, sub = (text or '').strip().partition('/')
    m = CELL_RE.match(main_.upper() + ('/' + sub.lower() if sub else ''))
    if not m:
        return None
    c, r = ord(m.group(1)) - 65, int(m.group(2)) - 1
    if not (0 <= r < X.CELLS):
        return None
    x, y = X.ORIGIN + c * X.CELL, X.ORIGIN + r * X.CELL
    if m.group(3):
        sub = X.CELL // 4
        x, y = x + 'abcd'.index(m.group(3)) * sub, y + (int(m.group(4)) - 1) * sub
        return c, r, (x, y, x + sub, y + sub)
    return c, r, (x, y, x + X.CELL, y + X.CELL)


def box_cells(b):
    """The cells a px box touches, in reading order."""
    out = []
    for r in range(X.CELLS):
        for c in range(X.CELLS):
            x, y = X.ORIGIN + c * X.CELL, X.ORIGIN + r * X.CELL
            if b[0] < x + X.CELL and b[2] > x and b[1] < y + X.CELL and b[3] > y:
                out.append(name(c, r))
    if not out and b[0] == b[2] and b[1] == b[3]:
        c, r = int((b[0] - X.ORIGIN) // X.CELL), int((b[1] - X.ORIGIN) // X.CELL)
        if 0 <= c < X.CELLS and 0 <= r < X.CELLS:
            out.append(name(c, r))
    return out


def drawn():
    """The drawn cells: index.json of the last cut, else the cell folders there."""
    root = cells_root()
    try:
        with open(os.path.join(root, INDEX), encoding='utf-8') as fh:
            return sorted(json.load(fh)['drawn'], key=order)
    except (OSError, ValueError, KeyError):
        pass
    if not os.path.isdir(root):
        return []
    return sorted((n for n in os.listdir(root) if CELL_RE.match(n) and os.path.isdir(os.path.join(root, n))), key=order)


def read_log():
    """[(time, review, cell, how)] of coverage.log."""
    p = os.path.join(cells_root(), LOG)
    if not os.path.exists(p):
        return []
    out = []
    with open(p, encoding='utf-8') as fh:
        for line in fh:
            parts = line.rstrip('\n').split('\t')
            if len(parts) >= 4:
                out.append(tuple(parts[:4]))
    return out


def log(cells, how):
    root = cells_root()
    os.makedirs(root, exist_ok=True)
    key, now = review_key(), time.strftime('%Y-%m-%dT%H:%M:%S')
    with open(os.path.join(root, LOG), 'a', encoding='utf-8') as fh:
        for c in cells:
            fh.write(f'{now}\t{key}\t{c}\t{how}\n')


def opened(key=None):
    key = key or review_key()
    seen = []
    for _, k, c, _ in read_log():
        if k == key and c not in seen:
            seen.append(c)
    return seen


def svgq():
    """The sandbox's svgq.py, with svgreach.py beside it (diff --cells)."""
    import svgq as S              # noqa: the sandbox's own copy, beside ximap.py
    return S, S.extension('svgreach')


class Unknown(Exception):
    """The changed cells cannot be worked out here (no svgq.py or svgreach.py beside ximap.py)."""


def changed():
    """The cells `svgq diff --cells` names between previous/ and the placed files, kept in views/cells/changed.json
    while those files stay the same. Unknown when the sandbox has no svgq.py or svgreach.py."""
    pairs = [(os.path.join(BOX, 'previous', n), os.path.join(BOX, n)) for n in COMPARED]
    pairs = [(o, n) for o, n in pairs if os.path.exists(o) and os.path.exists(n)]
    if not pairs:
        return []
    key = hashlib.sha256('|'.join(file_sha(p) for pair in pairs for p in pair).encode()).hexdigest()[:32]
    memo = os.path.join(cells_root(), 'changed.json')
    try:
        with open(memo, encoding='utf-8') as fh:
            got = json.load(fh)
        if got.get('key') == key:
            return got['cells']
    except (OSError, ValueError):
        pass
    try:
        S, R = svgq()
    except ImportError as e:
        raise Unknown(f'no svgq.py beside ximap.py ({e})')
    except Exception as e:                        # svgq.Wrong: svgreach.py is not beside svgq.py
        if type(e).__name__ != 'Wrong':
            raise
        raise Unknown(str(e))
    maps = []
    for o, n in pairs:
        if n.endswith('.json'):
            lo, ln = S.read_labels(o), S.read_labels(n)
            maps.append(R.label_cells(lo, ln, S.label_diff(lo, ln)))
        else:
            do, dn = S.Doc(o), S.Doc(n)
            maps.append(R.by_cells(do, dn, S.diff(do, dn)))
    cells = [c for c in R.merge_cells(*maps) if c != '-']
    os.makedirs(cells_root(), exist_ok=True)
    with open(memo, 'w', encoding='utf-8') as fh:
        json.dump({'key': key, 'cells': cells}, fh)
    return cells


def read_findings():
    """[{id, box, cells, evidence, text}] of the open findings in out/findings.json, else findings.json."""
    for p in (os.path.join(BOX, 'out', 'findings.json'), os.path.join(BOX, 'findings.json')):
        if os.path.exists(p):
            with open(p, encoding='utf-8') as fh:
                doc = json.load(fh)
            break
    else:
        return []
    items = doc.get('findings', []) if isinstance(doc, dict) else doc
    out = []
    for i, f in enumerate(items if isinstance(items, list) else [], 1):
        if not isinstance(f, dict) or f.get('status', 'open') != 'open':
            continue
        b = f.get('box') or (f.get('applies_to') or {}).get('box')
        if not b and f.get('cell'):
            got = parse_cell(str(f['cell']).split()[0])
            b = got[2] if got else None
        if not b or len(b) != 4:
            continue
        ev = f.get('evidence')
        out.append({'id': str(f.get('id') or f'#{i}'), 'box': [float(v) for v in b], 'cells': box_cells(b),
                    'ids': [str(v) for v in f.get('ids') or []],
                    'evidence': ','.join(ev) if isinstance(ev, list) else ev,
                    'text': f.get('title') or f.get('text') or f.get('description') or ''})
    return out


def pictures(cell):
    folder = os.path.join(cells_root(), cell)
    if not os.path.isdir(folder):
        return folder, []
    return folder, sorted(os.path.join(folder, n) for n in os.listdir(folder) if n.endswith('.webp'))


def cmd_next(a):
    if a.changed:
        try:
            pool, how = changed(), 'changed'
        except Unknown as e:
            print(f'changed: unknown ({e}); open the cells by `next` or `next --findings` instead')
            return 0
    elif a.findings:
        pool, how = [], 'finding'
        for f in read_findings():
            pool += [c for c in f['cells'] if c not in pool]
    else:
        pool, how = drawn(), 'drawn'
    seen = set(opened())
    left = [c for c in pool if c not in seen]
    if not left:
        print(f'no {how} cell left to open in review {review_key()} ({len(pool)} {how}, all opened)')
        return 0
    cell = left[0]
    log([cell], how)
    folder, pics = pictures(cell)
    print(f'{cell} ({how}; {len(pool) - len(left) + 1} of {len(pool)} opened in review {review_key()}, '
          f'{len(left) - 1} left)')
    if pics:
        for p in pics:
            print(f'  {os.path.relpath(p, BOX)}')
    else:
        print(f'  no pictures: nothing is drawn there now, or it was not cut (skill/cells.py --cells {cell})')
    return 0


def cmd_open(a):
    cells = []
    for c in a.cells:
        got = parse_cell(c)
        if got is None:
            print(f'cells open: {c} is not a cell (A-1 to O-15)', file=sys.stderr)
            return 2
        cells.append(name(got[0], got[1]))
    log(cells, 'by hand')
    print(f'logged as opened in review {review_key()}: {" ".join(cells)}')
    return 0


def coverage():
    """{review, drawn, opened, changed, findings, and the drawn, changed and finding cells not opened}."""
    d, seen = drawn(), opened()
    try:
        ch, why = changed(), None
    except Unknown as e:
        ch, why = None, str(e)
    fc = []
    for f in read_findings():
        fc += [c for c in f['cells'] if c not in fc]
    s = set(seen)
    out = {'review': review_key(), 'drawn': d, 'opened': seen, 'changed': ch, 'findings': fc,
           'drawn_not_opened': [c for c in d if c not in s],
           'changed_not_opened': None if ch is None else [c for c in ch if c not in s],
           'findings_not_opened': [c for c in fc if c not in s]}
    if why:
        out['changed_unknown'] = why                # changed and changed_not_opened are null
    return out


def cmd_status(a):
    cov = coverage()
    if a.json:
        print(json.dumps(cov, indent=1))
        return 0
    n_changed = 'unknown' if cov['changed'] is None else len(cov['changed'])
    print(f'review {cov["review"]}: {len(cov["opened"])} cells opened, {len(cov["drawn"])} drawn, '
          f'{n_changed} changed since the last review, {len(cov["findings"])} under open findings')
    for k, what in (('drawn_not_opened', 'drawn, not opened'), ('changed_not_opened', 'changed, not opened'),
                    ('findings_not_opened', 'under a finding, not opened')):
        if cov[k] is None:
            print(f'  {what}: unknown ({cov["changed_unknown"]})')
        else:
            print(f'  {what}: {" ".join(cov[k]) or "none"}')
    return 0


def cmd_findings(a):
    fs = read_findings()
    if a.id:
        want = set(a.id)
        fs = [f for f in fs if f['id'] in want]
    if not fs:
        print('no open finding with a box or cell')
        return 0
    place = Place(BOX)
    for f in fs:
        finding = {'id': f['id'], 'box': f['box'], 'ids': f['ids'], '_box': tuple(f['box'])}
        bx, zoom = X.finding_crop(finding, a.zoom)
        out = os.path.join(BOX, 'views', 'findings', re.sub(r'[^A-Za-z0-9_.-]', '_', f['id']))
        if os.path.isdir(out):
            shutil.rmtree(out)
        _, written, miss, _ = X.crop(place, bx, zoom, a.maps or f['evidence'] or TYPES, grid=True, out=out,
                                     finding=finding)
        log(f['cells'], f'finding {f["id"]}')
        print(f'{f["id"]} box {" ".join(str(round(v)) for v in f["box"])} ({" ".join(f["cells"])}), zoom {zoom}: '
              f'{(f["text"] or "")[:80]}')
        for path, _, label in written:
            print(f'  {os.path.relpath(path, BOX)}')
        for label, why in miss:
            print(f'  {label}: not available: {why}')
    return 0


def picker(argv):
    p = argparse.ArgumentParser(prog='cells.py', description='pick and log the cells of a review')
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('next', help='the next cell not opened in this review; logs it')
    g = s.add_mutually_exclusive_group()
    g.add_argument('--changed', action='store_true', help='among the cells changed since the last review')
    g.add_argument('--findings', action='store_true', help='among the cells under open findings')
    s = sub.add_parser('open', help='log cells opened by hand')
    s.add_argument('cells', nargs='+')
    s = sub.add_parser('status', help='drawn, opened, changed, and what is not opened yet')
    s.add_argument('--json', action='store_true')
    s = sub.add_parser('findings', help='crop each open finding\'s box into views/findings/<id>/')
    s.add_argument('--id', action='append', help='only this finding (repeatable)')
    s.add_argument('--zoom', type=int, help='zoom (default: ximap --finding\'s, at most 8)')
    s.add_argument('--maps', help=f'picture types (default the finding\'s evidence, else {TYPES})')
    a = p.parse_args(argv)
    X.safe_output()
    return {'next': cmd_next, 'open': cmd_open, 'status': cmd_status, 'findings': cmd_findings}[a.cmd](a)


PICKING = ('next', 'open', 'status', 'findings')


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] in PICKING:
        return picker(argv)
    if argv and argv[0] == 'cut':
        argv = argv[1:]
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    p.add_argument('--cells', nargs='*', help='only these cells (H-9)')
    p.add_argument('--workers', type=int, help=f'processes cutting cells at once (default: the CPUs, at most '
                   f'{MAX_WORKERS})')
    p.add_argument('--cache', help='a folder outside the sandbox that keeps the height, texture and original pictures '
                   'between reviews')
    p.add_argument('--ids', default='all', help='the ids drawn on map and roles: traced, drawing, decor, all (default) '
                   'or none')
    a = p.parse_args(argv)
    try:
        ids = () if a.ids == 'none' else X.id_sets(a.ids)
    except X.Wrong as e:
        p.error(f'{e} (or none)')
    X.safe_output()
    place = Place(BOX)
    cells = drawn_cells(place)
    if a.cells:
        want = {s.upper() for s in a.cells}
        cells = [(c, r) for c, r in cells if name(c, r) in want]
    root = os.path.join(BOX, 'views', 'cells')
    os.makedirs(root, exist_ok=True)
    if a.cache:
        os.makedirs(a.cache, exist_ok=True)
    t0 = time.time()
    n = workers_for(len(cells), a.workers)
    jobs = [(c, r, root, a.cache, ids) for c, r in cells]
    if n == 1:
        _init()
        results = [cut(j) for j in jobs]
    else:
        with ProcessPoolExecutor(n, initializer=_init) as pool:
            results = list(pool.map(cut, jobs))
    used, copied = set(), 0
    for cell, missing, keys, k in results:
        used.update(keys)
        copied += k
        for line in missing:
            print(f'{cell}: not available: {line}', file=sys.stderr)
    if a.cache and not a.cells:                   # keep only what this review used
        for f in os.listdir(a.cache):
            if f.endswith(('.webp', '.json')) and os.path.splitext(f)[0] not in used:
                os.remove(os.path.join(a.cache, f))
    if not a.cells:                               # what `next` and `status` count as drawn
        with open(os.path.join(root, INDEX), 'w', encoding='utf-8') as fh:
            json.dump({'drawn': [name(c, r) for c, r in cells], 'review': review_key(),
                       'at': time.strftime('%Y-%m-%dT%H:%M:%S')}, fh)
    print(f'{len(cells)} cells in {root} ({time.time() - t0:.0f} s, {n} workers'
          + (f', {copied} pictures from the cache' if a.cache else '') + f'): '
          + ', '.join(name(c, r) for c, r in cells))
    return 0


if __name__ == '__main__':
    sys.exit(main())
