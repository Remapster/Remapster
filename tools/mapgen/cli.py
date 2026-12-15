"""python -m tools.mapgen <stage> <map> [...]   (run from the repo root; see docs/mapgen/SPEC.md)

Stages: frame, collision, walkable, refs, assemble, check, all (every stage in order), and regress (all + check on
the regression set, one table against the POC and survey numbers). Writes only under build/mapgen/.
"""
import argparse
import json
import logging
import os
import sys
import time

from tools.gatherers.dat import DEFAULT_ROOT, Client

from . import assemble, check, frame, refs, walkable
from .bundle import BUILD_DIR, Bundle

log = logging.getLogger('mapgen')

REGRESS = ['151_1', '230', '235', '245']
BASELINES = os.path.join(os.path.dirname(__file__), 'baselines.json')
STAGES = ['frame', 'collision', 'walkable', 'refs', 'assemble', 'check']


def baselines():
    with open(BASELINES) as fh:
        return json.load(fh)


def run_stage(stage, bundle, client):
    if stage == 'frame':
        return frame.build(bundle, client)
    if stage == 'collision':
        return walkable.decode(bundle, client)
    if stage == 'walkable':
        return walkable.build(bundle)
    if stage == 'refs':
        return refs.build(bundle, client)
    if stage == 'assemble':
        return assemble.build(bundle)
    if stage == 'check':
        return check.build(bundle, client, baselines=baselines())
    raise ValueError(stage)


def run_all(map_key, client):
    bundle = Bundle(map_key)
    result = None
    for stage in STAGES:
        result = run_stage(stage, bundle, client)
    return result


def regress(maps, client):
    rows = []
    for m in maps:
        t0 = time.time()
        r = run_all(m, client)
        rows.append((m, r, time.time() - t0))
    keys = ('share_within_4px', 'edge_p90', 'share_beyond_24px', 'iou', 'best_edge_shift')
    lines = ['# Regression, build step 1', '',
             '| map | row | within 4 px | p90 | beyond 24 | IoU | best edge shift |', '|---|---|---|---|---|---|---|']
    for m, r, dt in rows:
        b = r.get('baseline', {})
        for name, src in (('walkable vs art', r.get('art', {})), ('all floor vs art', r.get('art_all_floor', {})),
                          ('client map', r['client']), (b.get('source', 'baseline'), b)):
            lines.append(f'| {m} | {name} | ' + ' | '.join(str(src.get(k, '')) for k in keys) + ' |')
        lines.append(f'| {m} | passed {r["passed"]}, {dt:.0f} s | | | | | |')
    text = '\n'.join(lines) + '\n'
    path = os.path.join(BUILD_DIR, 'regress.md')
    os.makedirs(BUILD_DIR, exist_ok=True)
    with open(path, 'w') as fh:
        fh.write(text)
    print(text)
    return all(r['passed'] for _, r, _ in rows)


def main(argv=None):
    p = argparse.ArgumentParser(prog='python -m tools.mapgen', description=__doc__.split('\n\n')[0])
    p.add_argument('stage', choices=STAGES + ['all', 'regress'])
    p.add_argument('maps', nargs='*', help='map keys: <zone> or <zone>_<n>, as the image in img/maps (regress: '
                   f'default {",".join(REGRESS)})')
    p.add_argument('--client', default=DEFAULT_ROOT, help='FFXI install folder (read-only)')
    p.add_argument('-v', action='store_true', help='log each stage to stderr')
    a = p.parse_args(argv)
    logging.basicConfig(level=logging.INFO if a.v else logging.WARNING, format='%(message)s')
    client = Client(a.client)
    if a.stage == 'regress':
        return 0 if regress(a.maps or REGRESS, client) else 1
    if not a.maps:
        p.error('give at least one map key')
    ok = True
    for m in a.maps:
        if a.stage == 'all':
            r = run_all(m, client)
        else:
            r = run_stage(a.stage, Bundle(m), client)
        if a.stage in ('all', 'check'):
            ok &= r['passed']
            print(f'{m}: passed {r["passed"]}; report {os.path.join(BUILD_DIR, m, "check", "report.md")}')
    return 0 if ok else 1
