"""The `assemble` stage, build steps 1-3: the full layer contract of SPEC.md 9.2 with the geometry so far.

Writes build/mapgen/<map>/out/<map>.svg and its 2048 PNG. Every layer and every `.gen` group of 9.2 is present;
groups with no content yet stay empty. Level pieces go to terrain.gen.walkable-L<k>, outline and inner edges to
walls.gen.L<k>, hidden edges (level-0 edges under level-1 pieces) to walls.gen.hidden. Door cuts are thin lines in
buildings.gen.doors and exit cuts are left open (the passage stub is an ornament). Step lines go to steps.gen.steps;
each flight is a group in steps.gen.stairs holding its step lines (treads closer than MIN_TREAD_U hidden) and its
rectangle (hidden), for the stairs stencil. Unreached components are not
drawn (they become candidates in step 4). Copying `.art` layers from an existing img/svg map and the hide hook
arrive with build step 4; step 1 never writes outside the bundle.
"""
import json
import math
import os
import subprocess
import time
from xml.sax.saxutils import escape, quoteattr

from .bundle import file_hash

TOKENS = 'docs/style/tokens.json'
TOKENS_CSS = 'docs/style/tokens.css'

# Fixed .gen groups per layer (SPEC 9.2). Level-numbered groups are added per level.
GEN_GROUPS = {
    'paper': ['fill', 'edge'],
    'shading': ['hillshade', 'render'],
    'terrain': ['walkable-L{level}', 'context'],
    'water': ['fill', 'edge'],
    'walls': ['L{level}', 'hidden', 'interiors'],
    'steps': ['steps', 'stairs'],
    'buildings': ['blocks', 'bridges', 'doors'],
    'decorations': ['stencils'],
    'grid': [],
    'labels': [],
    'ornaments': [],
}
LINE_CSS = {'wall': 'rm-m-wall', 'wall_built': 'rm-m-wall_built', 'cliff': 'rm-m-wall', 'water_edge': 'rm-m-water_edge'}


def ring_d(coords):
    pts = list(coords)[:-1]
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z'


def poly_d(poly):
    return ' '.join(ring_d(r.coords) for r in [poly.exterior, *poly.interiors])


def line_d(line):
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in line.coords)


def path(fid, cls, d, extra=''):
    return f'<path id={quoteattr(fid)} class="{cls}" fill-rule="evenodd" d="{d}"{extra}/>'


MIN_TREAD_U = 1.0     # map units between drawn treads of a flight; closer treads stay in the SVG, hidden


def shown_treads(treads, up):
    """Ids of the treads drawn: FFXI stairs often have treads 0.3 yalm apart, which a 0.5-unit stroke fills
    solid, so going up the flight a tread is drawn only MIN_TREAD_U past the last drawn one."""
    a = math.radians(up)
    key = sorted(treads, key=lambda g: g['geometry'].centroid.x * math.cos(a) + g['geometry'].centroid.y * math.sin(a))
    out, last = set(), None
    for g in key:
        c = g['geometry'].centroid.x * math.cos(a) + g['geometry'].centroid.y * math.sin(a)
        if last is None or c - last >= MIN_TREAD_U:
            out.add(g['id'])
            last = c
    return out


def layer_ids(repo='.'):
    with open(os.path.join(repo, TOKENS)) as fh:
        layers = json.load(fh)['layers']
    return [(l['id'], l['owner']) for l in layers]


def build(bundle, repo='.'):
    t0 = time.time()
    frame = bundle.frame()
    params = frame['params']
    feats = bundle.read_features('geometry', 'walkable.geojson')
    edges = bundle.read_features('geometry', 'edges.geojson')
    levels = sorted({f['properties'].get('level', 0) for f in feats if f['properties']['kind'] == 'walkable'}) or [0]
    town = params['theme_kind'] == 'town'
    content = {}

    def add(group, item):
        content.setdefault(group, []).append(item)

    add('paper.gen.fill', '<rect class="rm-f-paper" x="0" y="0" width="512" height="512"/>')
    floor_cls = 'rm-f-floor_built' if town or params['theme_kind'] == 'dungeon' else 'rm-f-floor_field'
    for f in feats:
        p, g = f['properties'], f['geometry']
        if p['kind'] == 'walkable':
            add(f'terrain.gen.walkable-L{p["level"]}', path(f['id'], floor_cls, poly_d(g)))
        elif p['kind'] == 'water':
            add('water.gen.fill', path(f['id'], 'rm-f-water_city' if town else 'rm-f-water', poly_d(g)))
            add('water.gen.edge', path(f['id'] + '.edge', 'rm-m-water_edge', poly_d(g)))
        elif p['kind'] == 'interior':
            add('walls.gen.interiors', path(f['id'], 'rm-m-detail', poly_d(g), ' stroke-opacity="0.5"'))
        elif p['kind'] == 'hidden_edge':
            add('walls.gen.hidden', path(f['id'], 'rm-m-detail', line_d(g),
                                         ' fill="none" stroke-dasharray="1 0.75" stroke-opacity="0.6"'))
    for e in edges:
        p = e['properties']
        if p['line_class'] == 'exit':           # drawn open; the passage stub is an ornament
            continue
        if p['line_class'] == 'door':
            add('buildings.gen.doors', path(e['id'], 'rm-m-step', line_d(e['geometry'])))
            continue
        add(f'walls.gen.L{p["level"]}', path(e['id'], LINE_CSS.get(p['line_class'], 'rm-m-wall'), line_d(e['geometry'])))
    steps = bundle.read_features('geometry', 'steps.geojson') if bundle.exists('geometry', 'steps.geojson') else []
    for f in steps:
        p = f['properties']
        if p['kind'] == 'flight':
            treads = [g for g in steps if g['properties']['kind'] == 'step' and g['properties'].get('flight') == f['id']]
            add('steps.gen.stairs', f'<g id={quoteattr(f["id"])} rm:count="{p["count"]}" rm:up="{p["up"]}">'
                + path(f['id'] + '.box', 'rm-m-detail', poly_d(f['geometry']), ' display="none"')
                + ''.join(path(g['id'], 'rm-m-step', line_d(g['geometry']), '' if g['id'] in shown_treads(treads, p['up'])
                               else ' display="none"') for g in treads)
                + '</g>')
        elif not p.get('flight'):
            add('steps.gen.steps', path(f['id'], 'rm-m-step', line_d(f['geometry'])))

    with open(os.path.join(repo, TOKENS_CSS)) as fh:
        css = fh.read()
    meta = {'map': frame['map'], 'zone': frame['zone'], 'map_id': frame['map_id'], **frame['record'],
            'tool': 'tools/mapgen step-3', 'tiers': ' '.join(frame['tiers']),
            'geometry': file_hash(bundle.path('geometry', 'walkable.geojson')),
            'tokens': file_hash(os.path.join(repo, TOKENS))}
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
           'xmlns:rm="urn:remapster" width="2048" height="2048" viewBox="0 0 512 512">',
           '<metadata><rm:mapgen ' + ' '.join(f'{k}={quoteattr(str(v))}' for k, v in meta.items()) + '/></metadata>',
           f'<defs><style>{escape(css)}</style></defs>']
    for lid, owner in layer_ids(repo):
        out.append(f'<g id="{lid}" inkscape:groupmode="layer" inkscape:label="{lid}">')
        out.append(f'<g id="{lid}.gen">')
        for g in GEN_GROUPS[lid]:
            for name in ([g.format(level=l) for l in levels] if '{level}' in g else [g]):
                gid = f'{lid}.gen.{name}'
                hidden = ' display="none"' if gid == 'shading.gen.render' else ''
                out.append(f'<g id="{gid}"{hidden}>' + ''.join(content.get(gid, [])) + '</g>')
        out.append('</g>')
        if owner == 'both':
            out.append(f'<g id="{lid}.art" inkscape:groupmode="layer" inkscape:label="{lid}.art"/>')
        out.append('</g>')
    out.append('</svg>')
    svg_path = bundle.path('out', f'{bundle.map}.svg')
    with open(svg_path, 'w') as fh:
        fh.write('\n'.join(out) + '\n')
    png_path = bundle.path('out', f'{bundle.map}.png')
    subprocess.run(['rsvg-convert', '-w', str(frame['grid']), '-h', str(frame['grid']), svg_path, '-o', png_path],
                   check=True)
    bundle.log('assemble', t0, bytes=os.path.getsize(svg_path), levels=len(levels))
    return svg_path
