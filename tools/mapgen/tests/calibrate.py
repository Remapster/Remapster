"""drawcheck calibration on a built map (build step 2): python -m tools.mapgen.tests.calibrate 245 [drawing.svg ...]

Runs drawcheck on scripted drawings (tests/scripted.py) that should pass (simplified at several tolerances) and on
broken ones that should fail, measures attempt 1's edges with the same simplicity code, and writes
calib/report.md and report.json in the map's run folder (<work root>/runs/<zone>/map<N>/) plus a preview per drawing. Never touches zones/.

Real drawings named after the map key (agents' attempts that passed or failed) are measured too (SPEC 22): their
errors at the current tolerances, the share of the reference outline within 1.5 to 3 yalm of a wall, and every spill
piece over 2 yalm², so a tolerance can be set between the drawings that should pass and those that should not.
"""
import json
import os
import subprocess
import sys

from tools.mapgen import drawcheck as DC
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests import scripted

# (name, build kwargs, expected: 'pass' or the check that must fail or warn)
CASES = [
    ('dp0.25', {'tol': 0.25}, 'pass'),
    ('dp0.5', {'tol': 0.5}, 'pass'),
    ('dp1.0', {'tol': 1.0}, 'pass'),
    ('dp1.5', {'tol': 1.5}, 'pass'),
    ('dp2.0', {'tol': 2.0}, 'walls on the edge'),
    ('dp3.0', {'tol': 3.0}, 'walls on the edge'),
    ('dp0.5-nosnap', {'tol': 0.5, 'axis_snap': False}, 'pass'),
    ('trace', {'variant': 'trace'}, 'over-detail'),
    ('shift1', {'tol': 0.5, 'variant': 'shift1'}, 'walls on the edge'),
    ('shift2', {'tol': 0.5, 'variant': 'shift2'}, 'walls on the edge'),
    ('shift3', {'tol': 0.5, 'variant': 'shift3'}, 'walls on the edge'),
    ('drop_L1', {'tol': 0.5, 'variant': 'drop_L1'}, 'coverage'),
    ('roof', {'tol': 0.5, 'variant': 'roof'}, 'no roofs'),
    ('wall_exit', {'tol': 0.5, 'variant': 'wall_exit'}, 'exits'),
    ('unhidden', {'tol': 0.5, 'variant': 'unhidden'}, 'pass'),
    ('no_rooms', {'tol': 0.5, 'variant': 'no_rooms'}, 'rooms'),   # 245 has 1.1 yalm of L0 edge under L1: see the unit test
]
# With extracted layer maps a wall on a ledge counts as on the edge (SPEC 18). On 245 a 2-yalm simplification then stays
# within the walls limit (p95 0.95 yalm), and a 1-yalm shift is caught by coverage and the exits instead.
WITH_LEDGES = {'dp2.0': 'pass', 'shift1': 'coverage'}


def preview(folder, data):
    """drawing over the walkable area, the whole frame at 2048 px, for looking at."""
    with open(os.path.join(folder, 'out', 'drawing.svg')) as fh:
        svg = fh.read()
    walk = ''.join(f'<path d="{scripted.d_poly(g)}" fill="#ddd" fill-rule="evenodd"/>' for g in data.walk.values())
    style = ('<style>.rm-f-floor_built{fill:#3a6fd8;fill-opacity:.35}.rm-m-wall_built{fill:none;stroke:#c22;'
             'stroke-width:.4}#walls-hidden .rm-m-wall_built{stroke:#e90;stroke-dasharray:1}'
             '.rm-m-step{fill:none;stroke:#222;stroke-width:.25}</style>')
    svg = svg.replace('viewBox="0 0 512 512">', f'viewBox="0 0 512 512">{style}{walk}', 1)
    src = os.path.join(folder, 'preview.svg')
    with open(src, 'w') as fh:
        fh.write(svg)
    subprocess.run(['rsvg-convert', '-w', '2048', '-h', '2048', src, '-o', os.path.join(folder, 'preview.png')],
                   check=True)


def real(data, path, repo='.'):
    """A real drawing's errors at the current tolerances, the share of the reference outline within each of
    DC.EDGE_AT of a wall, and its spill pieces over 2 yalm² (no roofs)."""
    d = DC.read_drawing(path, repo)
    r = DC.check(d, data, None, repo)
    low = DC.check(d, _with(data, roof_max=2.0), None, repo)
    e = r['measures'].get('edge_covered', {})
    return {'drawing': os.path.basename(path), 'errors': sorted({c for c, _, _ in r['errors']}),
            'edge_p95': e.get('p95'), 'edge_within': e.get('within', {}),
            'roofs_over_2': sorted((p['area_yalm2'] for k, v in low['measures'].items() if isinstance(v, dict)
                                    for p in v.get('roofs', [])), reverse=True)}


def _with(data, **tol):
    """The same Data with other tolerances for the checks that read them at check time."""
    import copy
    other = copy.copy(data)
    other.tol = {**data.tol, **tol}
    return other


def main(map_key='245', *drawings):
    b = Bundle(map_key)
    data = DC.Data(b)
    base = os.path.join(b.root, 'calib')
    rows = []
    for name, kw, want in CASES:
        if data.ledge is not None:
            want = WITH_LEDGES.get(name, want)
        folder = os.path.join(base, name)
        os.makedirs(os.path.join(folder, 'out'), exist_ok=True)
        with open(os.path.join(folder, 'out', 'drawing.svg'), 'w') as fh:
            fh.write(scripted.build(data, **kw))
        r = DC.run(b, folder, crops=False, count=False)
        if name in ('dp0.5', 'dp1.5', 'shift2'):
            preview(folder, data)
        failed = sorted({f['check'] for f in r['errors']})
        warned = sorted({f['check'] for f in r['warnings']})
        ok = (not failed) if want == 'pass' else (want in failed or want in warned)
        rows.append({'case': name, 'want': want, 'as_expected': ok, 'errors': failed, 'warnings': warned,
                     'measures': r['measures']})
    attempt1 = DC.simplicity([e['geometry'] for e in b.read_features('geometry', 'edges.geojson')], data.Y, data.axes)
    out = {'map': map_key, 'tolerances': data.tol, 'main_axis_deg': round(data.axes, 2), 'cases': rows,
           'attempt1_edges': attempt1, 'real': [real(data, p) for p in drawings]}
    with open(os.path.join(base, 'report.json'), 'w') as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    with open(os.path.join(base, 'report.md'), 'w') as fh:
        fh.write(report(out))
    print(report(out))
    return all(r['as_expected'] for r in rows)


def report(out):
    L = [f'# drawcheck calibration, map {out["map"]}', '', f'Main axis {out["main_axis_deg"]}°.', '',
         '| case | want | ok | L0 cov | L1 cov | spill L0 | roof yalm² | wall p95 | wall max | edge p95 | vpm | short '
         '| axis | errors | warnings |', '|' + '---|' * 15]
    for r in out['cases']:
        m = r['measures']
        g = lambda *k: _get(m, *k)
        L.append(f'| {r["case"]} | {r["want"]} | {"yes" if r["as_expected"] else "**NO**"} | {g("L0", "coverage")} | '
                 f'{g("L1", "coverage")} | {g("L0", "spill_share")} | '
                 f'{max(_num(g("L0", "largest_spill_yalm2")), _num(g("L1", "largest_spill_yalm2")))} | '
                 f'{g("walls_on_edge", "p95")} | {g("walls_on_edge", "max")} | {g("edge_covered", "p95")} | '
                 f'{g("simplicity", "vertices_per_100_yalm")} | {g("simplicity", "short_share")} | '
                 f'{g("simplicity", "axis_share")} | {", ".join(r["errors"])} | {", ".join(r["warnings"])} |')
    a = out['attempt1_edges']
    L += ['', f'Attempt 1 edges, same code: {a["vertices_per_100_yalm"]} vertices per 100 yalm, '
          f'{a["short_share"]:.0%} of segments under 1 yalm, {a.get("axis_share", 0):.0%} of length within 2° of the '
          'main axes.', '']
    if out.get('real'):
        L += ['## Real drawings', '', '| drawing | errors | edge p95 | ' + ' | '.join(f'within {a}' for a in DC.EDGE_AT)
              + ' | spill pieces over 2 yalm² |', '|' + '---|' * (4 + len(DC.EDGE_AT))]
        for r in out['real']:
            L.append(f'| {r["drawing"]} | {", ".join(r["errors"])} | {r["edge_p95"]} | '
                     + ' | '.join(f'{r["edge_within"].get(str(a), "")}' for a in DC.EDGE_AT)
                     + f' | {", ".join(map(str, r["roofs_over_2"]))} |')
        L.append('')
    return '\n'.join(L)


def _get(m, *keys):
    for k in keys:
        if not isinstance(m, dict) or k not in m:
            return ''
        m = m[k]
    return m


def _num(v):
    return v if isinstance(v, (int, float)) else 0


if __name__ == '__main__':
    from tools.mapgen import bundle, tests
    bundle.work_root = tests.real_work_root     # run as a tool: the real work root, not the suite's temporary one
    sys.exit(0 if main(*sys.argv[1:]) else 1)
