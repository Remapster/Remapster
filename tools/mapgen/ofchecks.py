"""What the checks of a drawing say of the approved original of an alternate (SPEC 46). Our own code.

A role on an alternate starts from a copy of the original, so svgq's `reach`, `lint`, `doors`, `leaders` and `decor-check` and
measure.py's `drops` report everything they report on the original too. `place` runs them once on the original, with the
original's own data, and puts the answers in the sandbox as original.json, in px. The tools there mark what stands in it, and count
only the rest. An answer belongs to the original's own data: a wall that cuts floor only this zone has is no fault of the original.

Kept in the cache folder until a file of the original or a tool changes. When it cannot be made, the log says so and the tools
report as on any map.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

from . import alternate
from . import layout as LY
from .imgio import atomic_write, json_text

FILE = 'original.json'
OURS = ('drawing.svg', 'decor.svg', 'labels.json', 'map.svg', 'features.geojson', 'walkable.geojson', 'frame.json')
SVGQ = {'reach': ('reach',), 'lint': ('lint',), 'doors': ('doors',), 'leaders': ('leaders',), 'decor-check': ('decor-check',)}
DROPS = ('drops', '0', '0', '2048', '2048', '--trim', 'all', '--drawing', 'drawing.svg', '--places')


def _heights(of):
    """The original's height maps: of its trims, else those of its levels in git."""
    for d in (of.extract, of.zone):
        names = [n for n in sorted(os.listdir(d)) if n.startswith('heightmap.')] if os.path.isdir(d) else []
        if names:
            return [os.path.join(d, n) for n in names]
    return []


def _tools(repo):
    d = os.path.join(repo, 'tools', 'mapgen', 'agent')
    return [os.path.join(d, n) for n in sorted(os.listdir(d)) if n.endswith('.py')]


def _key(of, repo, passages):
    h = hashlib.sha256(''.join(passages).encode())
    for p in [os.path.join(of.zone, n) for n in OURS] + _heights(of) + _tools(repo) + [__file__]:
        h.update(os.path.basename(p).encode())
        if os.path.exists(p):
            with open(p, 'rb') as fh:
                h.update(fh.read())
    return h.hexdigest()[:16]


def _fill(of, repo, folder, passages):
    """The original as a sandbox of a role in px has it, as far as the checks read it."""
    from . import sandbox as SB
    read = lambda n: SB._read(os.path.join(of.zone, n))
    put = lambda n, text: atomic_write(os.path.join(folder, n), text)
    with open(os.path.join(repo, SB.TOKENS_CSS), encoding='utf-8') as fh:
        css = LY.px_css(fh.read())
    for n in ('drawing.svg', 'decor.svg', 'labels.json'):
        put(n, SB._px_text(n, read(n), css, repo))
    put('map.svg', SB.without_hand_work(os.path.join(of.zone, 'map.svg'))[0])
    put('frame.json', json_text(SB._px_frame(of.frame())))
    put('features.geojson', json_text(LY.px_geojson(json.loads(read('features.geojson')))))
    floor = json.loads(read('walkable.geojson'))
    put(SB.WALKABLE, json_text(SB.walkable_doc(floor)))
    put(SB.ROOMS, json_text(SB.rooms_doc(floor)))
    put('exits.json', json_text(SB._px_exits(SB.exits_doc(of, repo), of.frame(), repo)))
    put('brief.md', '\n'.join(passages) + '\n')
    for p in _heights(of) + _tools(repo):
        shutil.copyfile(p, os.path.join(folder, os.path.basename(p)))


def answers(of, repo='.', passages=None):
    """{check: its answer as JSON} of a finished map, each tool run on its own."""
    if passages is None:
        from . import brief
        passages = brief.other_maps(of, repo)
    with tempfile.TemporaryDirectory() as folder:
        _fill(of, repo, folder, passages)

        def run(args):
            tool = 'measure.py' if args == DROPS else 'svgq.py'
            r = subprocess.run([sys.executable, tool, *args, '--json'], cwd=folder, capture_output=True, text=True,
                               encoding='utf-8', errors='replace', stdin=subprocess.DEVNULL)
            if r.returncode:
                raise RuntimeError(f'{args[0]}: {(r.stderr.strip().splitlines() or ["?"])[-1]}')
            return json.loads(r.stdout)
        with ThreadPoolExecutor(3) as pool:
            out = dict(zip([*SVGQ, 'drops'], pool.map(run, [*SVGQ.values(), *([DROPS] if _heights(of) else [])])))
    out['drops'] = [{k: x[k] for k in ('drop', 'places')} for x in out.get('drops', {'drops': []})['drops']]
    out['reach'] = {k: out['reach'].get(k) or [] for k in ('exits', 'islands', 'splits', 'shut', 'ways')}
    return out


def place(bundle, folder, repo='.'):
    """original.json in an alternate's sandbox. Returns the names it put there; it stops nothing."""
    if not alternate.is_one(bundle):
        return []
    t0 = time.time()
    try:
        from . import brief
        of = type(bundle)(alternate.original(bundle), bundle.repo)
        passages = brief.other_maps(of, repo)
        key, kept = _key(of, repo, passages), os.path.join(bundle.cache, FILE)
        try:
            with open(kept, encoding='utf-8') as fh:
                doc = json.load(fh)
        except (OSError, ValueError):
            doc = {}
        if doc.get('key') != key:
            doc = {'key': key, 'original': of.map, **answers(of, repo, passages)}
            atomic_write(kept, json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + '\n')
            bundle.log('original-checks', t0, of=of.map)
        shutil.copyfile(kept, os.path.join(folder, FILE))
    except (Exception, SystemExit) as e:          # the tools then report as on any map
        bundle.log('original-checks-failed', t0, error=f'{type(e).__name__}:{e}'.replace(' ', '_')[:200])
        return []
    return [FILE]
