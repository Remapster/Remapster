"""`python -m tools.mapgen stylecheck <map>` (SPEC.md 8.4): checks the agent's style file against the bundle.

In order: the JSON Schema (agent/style.schema.json); orphans (every id the file refers to is looked up in the current
candidates; decisions about ids that no longer exist move to `orphans` with their old decision, and the file is
written back); classes allowed for the candidate's kind; stencil names in the tokens; `bridge` only on candidates
that cross the walkable area; the floor-safe rule for stencil footprints; labels through docs/ornaments/validate.py
and clear of thick lines; candidates with no class are warnings.

Writes agent/stylecheck.json ({errors, warnings, orphans}). Errors stop `assemble`; warnings and orphans go in the
report. Needs jsonschema (add it to `uv run --with`).
"""
import copy
import functools
import importlib.util
import json
import math
import os
import sys
import time

import shapely
import shapely.affinity
from shapely.geometry import Polygon, box

from . import candidates as C
from .bundle import union
from .params import load_settings

SCHEMA = os.path.join(os.path.dirname(__file__), 'agent', 'style.schema.json')
TOKENS = 'docs/style/tokens.json'
VALIDATE = 'docs/ornaments/validate.py'
GLYPH_EM = 0.5            # average glyph width, in font sizes
LABEL_FONT = {'exit': 'exit', 'place': 'area', 'region': 'region', 'door': 'door', 'building': 'building',
              'water_name': 'water', 'relief_name': 'region', 'callout': 'building', 'note': 'region',
              'floor_link': 'exit'}
THICK = ('wall', 'wall_built', 'cliff')


def style_path(map_key, repo='.'):
    return os.path.join(repo, 'metadata', 'mapgen', f'{map_key}.style.json')


def load_style(map_key, repo='.'):
    p = style_path(map_key, repo)
    if not os.path.exists(p):
        return None
    with open(p) as fh:
        return json.load(fh)


def load_tokens(repo='.'):
    with open(os.path.join(repo, TOKENS)) as fh:
        return json.load(fh)


# ---- checks ---------------------------------------------------------------------------------------------------------

def schema_errors(style):
    import jsonschema
    with open(SCHEMA) as fh:
        schema = json.load(fh)
    v = jsonschema.Draft202012Validator(schema)
    return [f'schema: {"/".join(str(p) for p in e.absolute_path) or "<root>"}: {e.message}'
            for e in sorted(v.iter_errors(style), key=lambda e: list(e.absolute_path))]


def move_orphans(style, ids):
    """Decisions about ids not in `ids` move to style['orphans']. Returns the new orphan entries."""
    new = []
    for cid in list(style.get('classes', {})):
        if cid not in ids:
            new.append({'id': cid, 'where': 'classes', 'decision': style['classes'].pop(cid)})
    for sid in list(style.get('segments', {})):
        if sid not in ids:
            new.append({'id': sid, 'where': 'segments', 'decision': style['segments'].pop(sid)})
    kept = []
    for st in style.get('stencils', []):
        if st.get('for') and st['for'] not in ids:
            new.append({'id': st['for'], 'where': 'stencils', 'decision': st})
        else:
            kept.append(st)
    if 'stencils' in style:
        style['stencils'] = kept
    if new:
        style['orphans'] = style.get('orphans', []) + new
    return new


def stencil_footprint(st, tokens):
    """The stencil's drawn rectangle in map units: size and anchor from the tokens, scaled and rotated about `at`."""
    t = tokens['stencils'][st['stencil']]
    sc = st.get('scale', 1.0) / tokens['units']['px_per_map_unit']
    w, h = t['size_px'][0] * sc, t['size_px'][1] * sc
    ax, ay = t['anchor_px'][0] * sc, t['anchor_px'][1] * sc
    x, y = st['at']
    rect = box(x - ax, y - ay, x - ax + w, y - ay + h)
    return shapely.affinity.rotate(rect, st.get('rotate', 0.0), origin=(x, y))


def label_text(text, names):
    if isinstance(text, str):
        return text
    if isinstance(text, dict) and 'en' in text:
        return text['en']
    if isinstance(text, dict) and text.get('key') == 'zone.name':
        return names(text.get('args', {}).get('zone')) or 'Zone name'
    return 'Label text'


def label_box(lab, frame, tokens, names):
    """Approximate text box (map units) of a label: font size from the tokens, average glyph width."""
    from .frame import project
    a = lab.get('anchor', {})
    if 'world' in a:
        x, y = project(frame, a['world']['x'], a['world']['y'])
    elif 'map' in a:
        x, y = a['map']
    else:
        return None
    lb = lab.get('label') or {}
    tok = tokens['labels'].get(LABEL_FONT.get(lab['type'], 'area'), tokens['labels']['area'])
    size = tok['size_px'] / tokens['units']['px_per_map_unit']
    text = label_text(lb.get('text', ''), names)
    w = min(len(text) * GLYPH_EM * size, lb.get('wrap', 1e9))
    lines = max(1, math.ceil(len(text) * GLYPH_EM * size / w)) if w > 0 else 1
    h = size * 1.2 * lines
    dx, dy = lb.get('offset', [0, 0])
    cx, cy = x + dx, y + dy
    x0 = {'left': cx, 'right': cx - w}.get(lb.get('align'), cx - w / 2)
    y0 = {'top': cy, 'bottom': cy - h}.get(lb.get('valign'), cy - h / 2)
    r = box(x0, y0, x0 + w, y0 + h)
    if lb.get('rotate'):
        r = shapely.affinity.rotate(r, lb['rotate'], origin=(cx, cy))
    return r


@functools.lru_cache(maxsize=None)
def ornament_validator(path):
    spec = importlib.util.spec_from_file_location('ornament_validate', path)
    mod = importlib.util.module_from_spec(spec)
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True      # docs/ornaments/__pycache__ is committed
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = keep
    return mod.sub_validator('ornament')


def validate_labels(style, repo='.'):
    """Run docs/ornaments/validate.py on the labels as they would be written (with their generated source)."""
    v = ornament_validator(os.path.realpath(os.path.join(repo, VALIDATE)))
    errs = []
    for lab in style.get('labels', []):
        o = agent_ornament(lab)
        for e in v.iter_errors(o):
            errs.append(f'label {lab.get("id")}: {e.message}')
    return errs


def agent_ornament(lab):
    """A style-file label as the ornament the assemble stage writes into `generated` (SPEC 8.2)."""
    o = copy.deepcopy(lab)
    o['id'] = lab['id'] if ':' in lab['id'] else f'agent:{lab["id"]}'
    o['source'] = {'kind': 'generated', 'rule': 'mapgen.agent', 'key': lab['id'], 'confidence': 'medium'}  # the schema has no 'agent'
    return o


def run(bundle, repo='.', write=True):
    """Check the map's style file. Returns {errors, warnings, orphans, classed, candidates}; None without a file."""
    style = load_style(bundle.map, repo)
    if style is None:
        return None
    t0 = time.time()
    errors = schema_errors(style)
    if errors:
        result = {'errors': errors, 'warnings': [], 'orphans': style.get('orphans', [])}
        bundle.write_json(result, 'agent', 'stylecheck.json')
        return result
    cands = {c['id']: c for c in bundle.read_features('agent', 'candidates.geojson')}
    new_orphans = move_orphans(style, set(cands))
    if new_orphans and write:
        with open(style_path(bundle.map, repo), 'w') as fh:
            json.dump(style, fh, indent=2, ensure_ascii=False)
            fh.write('\n')
    warnings = [f'orphan: {o["where"]} {o["id"]} no longer exists' for o in new_orphans]
    classes = C.load_classes()
    tokens = load_tokens(repo)
    feats = bundle.read_features('geometry', 'walkable.geojson')
    walk = union(feats, {'walkable'})
    for cid, d in style.get('classes', {}).items():
        c = cands[cid]
        kind = c['properties']['kind']
        if kind == 'edge':
            errors.append(f'classes: {cid} is an edge segment; set its line class under `segments`')
            continue
        if d['class'] not in classes['classes'] or kind not in classes['classes'][d['class']]['for']:
            errors.append(f'classes: {cid} ({kind}) cannot be `{d["class"]}`; allowed: '
                          f'{", ".join(c["properties"].get("allowed", []))}')
        if d['class'] == 'bridge' and not crosses(c):
            errors.append(f'classes: {cid} is classed bridge but does not cross the walkable area')
    for sid, cls in style.get('segments', {}).items():
        if cands[sid]['properties']['kind'] != 'edge':
            errors.append(f'segments: {sid} is not an edge segment')
    seen_ids = set()
    for st in style.get('stencils', []):
        if st['id'] in seen_ids:
            errors.append(f'stencils: duplicate id {st["id"]}')
        seen_ids.add(st['id'])
        if st['stencil'] not in tokens['stencils'] or st['stencil'] == 'note':
            errors.append(f'stencils: {st["id"]} names unknown stencil `{st["stencil"]}`')
            continue
        if st['stencil'] == 'bridge' and not (st.get('for') and crosses(cands[st['for']])):
            errors.append(f'stencils: {st["id"]} bridge must be `for` a candidate that crosses the walkable area')
        fp = stencil_footprint(st, tokens)
        share = C.area_share(fp, walk)
        if share > classes['max_stencil_floor_share'] and st['stencil'] not in classes['floor_safe_stencils']:
            errors.append(f'stencils: {st["id"]} `{st["stencil"]}` covers {share:.0%} walkable '
                          f'(more than {classes["max_stencil_floor_share"]:.0%}; not a floor-safe stencil)')
    errors += validate_labels(style, repo)
    edges = bundle.read_features('geometry', 'edges.geojson')
    seg_class = style.get('segments', {})
    thick = shapely.union_all([e['geometry'] for e in edges
                               if seg_class.get(e['id'], e['properties']['line_class']) in THICK] or [Polygon()])
    names = zone_namer(repo)
    for lab in style.get('labels', []):
        r = label_box(lab, bundle.frame(), tokens, names)
        if r is not None and r.intersects(thick):
            errors.append(f'labels: {lab["id"]} crosses a thick line')
    classed = set(style.get('classes', {}))
    unclassed = [cid for cid, c in cands.items() if c['properties']['kind'] not in ('edge', 'flight')
                 and cid not in classed and not c['properties'].get('default_class')]
    warnings += [f'unclassed: {cid} ({cands[cid]["properties"]["label"]})' for cid in unclassed]
    result = {'errors': errors, 'warnings': warnings, 'orphans': style.get('orphans', []),
              'classed': len(classed), 'candidates': sum(1 for c in cands.values() if c['properties']['kind'] != 'edge')}
    bundle.write_json(result, 'agent', 'stylecheck.json')
    bundle.log('stylecheck', t0, errors=len(errors), warnings=len(warnings), orphans=len(result['orphans']))
    return result


def crosses(cand):
    return cand['properties'].get('over_street') == 'crossing'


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


def hidden_ids(map_key, repo='.'):
    """SPEC 9.4 hide hook: ids of generated elements written with display="none" and rm:hidden="1". Today it reads
    `hidden: []` from metadata/mapgen/<map>.json; if the owner and Spalose pick "the generator notices a deleted .gen
    element" instead, only this function changes."""
    return set(load_settings(map_key, repo).get('hidden', []))

