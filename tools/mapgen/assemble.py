"""The `assemble` stage (SPEC.md 8, 9): the full layer contract with the geometry, the agent's style file, the
ornaments, hand work carried through and the hide hook.

Writes build/mapgen/<map>/out/<map>.svg and its 2048 PNG:

- every layer and `.gen` group of 9.2; layers the tokens mark `both` get an empty `.art` sublayer
- terrain: level fills, faint context, washes for candidates classed cliff, mountain, rock or vegetation; the edge
  glow in fields
- water: water features and candidates classed water (`drop` and `context` follow the class)
- walls: edges per level with their line class (straight in towns and dungeons, wobbled on natural edges, cliff
  ticks on the downhill side), the level-0 edges under level-1+ pieces and candidates classed bridge moved to
  walls.gen.hidden (dashed), interiors as faint outlines
- steps: stair regions with a line per tread (dense treads thinned); buildings: blocks, bridges, doors; decorations: stencils
- grid lines; labels and their arrows from the ornament file (generated with overrides, then manual), with the
  agent's labels written into its `generated` section first

Then, from the previous SVG (img/svg/<map>.svg, the committed map): every `<layer>.art` subtree, any top-level layer
the contract does not know (at its old position), `<defs>` children whose id does not start with `rm-`, and
Inkscape's `sodipodi:namedview` are copied through. Elements whose id is in the hide hook's set get
display="none" and rm:hidden="1". The style file must pass stylecheck first; its errors stop the stage.
"""
import copy
import json
import math
import os
import shutil
import subprocess
import time
from xml.sax.saxutils import escape, quoteattr

import shapely
from lxml import etree
from shapely.geometry import LineString

from . import draw as D
from . import stylecheck as SC
from .bundle import file_hash, union

TOKENS = 'docs/style/tokens.json'
TOKENS_CSS = 'docs/style/tokens.css'
SVG_DIR = 'img/svg'
NS = {'svg': 'http://www.w3.org/2000/svg', 'inkscape': 'http://www.inkscape.org/namespaces/inkscape',
      'sodipodi': 'http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd', 'rm': 'urn:remapster',
      'xlink': 'http://www.w3.org/1999/xlink'}
INK = '{%s}' % NS['inkscape']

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
LINE_WIDTH = {'wall': 'wall', 'cliff': 'wall', 'wall_built': 'wall_built', 'water_edge': 'water_edge'}
CONTEXT_FILL = {'cliff': 'rm-f-mountain_wash', 'mountain': 'rm-f-mountain_wash', 'rock': 'rm-f-rock',
                'vegetation': 'rm-f-vegetation'}
STENCIL_GROUP = {'stairs': 'steps.gen.stairs', 'ladder': 'steps.gen.stairs', 'door': 'buildings.gen.doors',
                 'bridge': 'buildings.gen.bridges', 'building': 'buildings.gen.blocks', 'tower': 'buildings.gen.blocks',
                 'hut': 'buildings.gen.blocks'}
MIN_TREAD_U = 1.0     # map units between drawn treads of a flight; closer treads stay in the SVG, hidden
HIDDEN_DASH = ' stroke-dasharray="1 0.75" stroke-opacity="0.8"'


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


def load_tokens(repo='.'):
    with open(os.path.join(repo, TOKENS)) as fh:
        return json.load(fh)


def merge_patch(target, patch):
    """RFC 7386, as docs/ornaments/validate.py."""
    if not isinstance(patch, dict):
        return copy.deepcopy(patch)
    out = copy.deepcopy(target) if isinstance(target, dict) else {}
    for k, v in patch.items():
        if v is None:
            out.pop(k, None)
        else:
            out[k] = merge_patch(out.get(k), v)
    return out


def lines(geom):
    """The LineStrings of a line geometry, merged where they touch."""
    if geom.is_empty:
        return []
    if geom.geom_type in ('LineString', 'LinearRing'):
        return [LineString(geom.coords)]
    parts = [g for g in getattr(geom, 'geoms', []) if g.geom_type in ('LineString', 'LinearRing')]
    if not parts:
        return []
    merged = shapely.line_merge(shapely.union_all(parts))
    return [merged] if merged.geom_type == 'LineString' else list(getattr(merged, 'geoms', []))


# ---- what to draw ---------------------------------------------------------------------------------------------------

class Content:
    def __init__(self):
        self.groups = {}
        self.symbols = set()
        self.defs = []

    def add(self, group, item):
        self.groups.setdefault(group, []).append(item)


def candidate_classes(bundle, style):
    """{candidate id: (class, candidate feature)} for every candidate: the style file's class, else the default."""
    if not bundle.exists('agent', 'candidates.geojson'):
        return {}
    chosen = (style or {}).get('classes', {})
    out = {}
    for c in bundle.read_features('agent', 'candidates.geojson'):
        p = c['properties']
        if p['kind'] in ('edge', 'flight'):
            continue
        out[c['id']] = (chosen.get(c['id'], {}).get('class') or p.get('default_class'), c)
    return out


def draw_fills(content, feats, classes, frame):
    """Walkable pieces per level (unless their candidate is classed drop, unknown or context) and water features.
    Returns the (level, piece) pairs not drawn as floor, whose outlines are left out too."""
    town = frame['params']['theme_kind'] in ('town', 'dungeon')
    floor_cls = 'rm-f-floor_built' if town else 'rm-f-floor_field'
    dropped = set()
    for f in feats:
        p, g = f['properties'], f['geometry']
        cls = classes.get(f['id'], (None, None))[0]
        if p['kind'] == 'walkable':
            if cls in ('drop', 'unknown', 'context'):
                dropped.add((p['level'], p.get('piece')))
                if cls == 'context':
                    content.add('terrain.gen.context', D.path(f['id'], floor_cls + ' rm-m-detail', D.poly_d(g),
                                                              ' fill-opacity="0.45" stroke-opacity="0.5"'))
                continue
            content.add(f'terrain.gen.walkable-L{p["level"]}', D.path(f['id'], floor_cls, D.poly_d(g)))
        elif p['kind'] == 'water':
            if cls in ('drop', 'unknown'):
                continue
            if cls == 'context':
                content.add('terrain.gen.context', D.path(f['id'], 'rm-f-water_city', D.poly_d(g), ' fill-opacity="0.5"'))
                continue
            content.add('water.gen.fill', D.path(f['id'], 'rm-f-water_city' if town else 'rm-f-water', D.poly_d(g)))
            content.add('water.gen.edge', D.path(f['id'] + '.edge', 'rm-m-water_edge', D.poly_d(g)))
    return dropped


def draw_candidates(content, classes, town):
    """Classed holes, unreached components and interiors (pieces and water features are drawn with the fills)."""
    for cid, (cls, c) in sorted(classes.items()):
        kind, g = c['properties']['kind'], c['geometry']
        d = D.poly_d(g)
        if not d or kind in ('piece', 'water') or cls in (None, 'drop', 'unknown'):
            continue
        if cls == 'building':
            content.add('buildings.gen.blocks', D.path(cid, 'rm-m-building rm-f-building', d))
        elif cls == 'bridge':
            content.add('buildings.gen.bridges', D.path(cid, 'rm-m-building rm-f-floor_built', d))
        elif cls == 'walkway':
            content.add(f'terrain.gen.walkable-L{c["properties"].get("level", 0)}',
                        D.path(cid, 'rm-f-floor_built' if town else 'rm-f-floor_field', d))
        elif cls == 'interior':
            if kind != 'interior':
                content.add('walls.gen.interiors', D.path(cid, 'rm-m-detail', d, ' stroke-opacity="0.5"'))
        elif cls == 'context':
            content.add('terrain.gen.context', D.path(cid, 'rm-f-floor_built rm-m-detail', d,
                                                      ' fill-opacity="0.45" stroke-opacity="0.5"'))
        elif cls == 'water':
            content.add('water.gen.fill', D.path(cid, 'rm-f-water_city' if town else 'rm-f-water', d))
            content.add('water.gen.edge', D.path(cid + '.edge', 'rm-m-water_edge', d))
        elif cls in CONTEXT_FILL:
            content.add('terrain.gen.context', D.path(cid, CONTEXT_FILL[cls] + (' rm-m-wall' if cls == 'cliff' else ''), d))


def draw_edges(content, edges, frame, tokens, seg_class, upper, walk, dropped):
    """Edges per level with their line class; level-0 stretches under `upper` go to walls.gen.hidden, dashed."""
    theme = frame['params']['theme_kind']
    for e in edges:
        p = e['properties']
        if p.get('piece') is not None and (p['level'], p['piece']) in dropped:
            continue
        cls = seg_class.get(e['id'], p['line_class'])
        g = e['geometry']
        if cls == 'exit':                       # drawn open; the passage stub is an ornament
            continue
        if cls == 'door':
            content.add('buildings.gen.doors', D.path(e['id'], 'rm-m-step', D.line_d(g)))
            continue
        if p['level'] == 0 and upper is not None and g.intersects(upper):
            for k, part in enumerate(lines(g.intersection(upper))):
                content.add('walls.gen.hidden', D.path(f'{e["id"]}.hidden' + (f'{k}' if k else ''), 'rm-m-detail',
                                                       D.line_d(part), HIDDEN_DASH))
            g = g.difference(upper)
        for k, part in enumerate(lines(g)):
            fid = e['id'] if k == 0 else f'{e["id"]}.{k}'
            group = f'walls.gen.L{p["level"]}'
            if D.wobbles(cls, theme):
                width = tokens['strokes'][LINE_WIDTH[cls]]['width_px'] / tokens['strokes']['wall']['width_px']
                d = D.wobble_d(part.coords, tokens, D.wobble_seed(frame, fid), width_scale=width)
                content.add(group, D.path(fid, 'rm-f-ink', d, ' fill-opacity="0.6"' if cls == 'water_edge' else ''))
            else:
                content.add(group, D.path(fid, LINE_CSS.get(cls, 'rm-m-wall'), D.line_d(part)))
            if cls == 'cliff':
                content.symbols.add('cliff-edge')
                content.add(group, f'<g id={quoteattr(fid + ".ticks")}>' + ''.join(
                    D.cliff_ticks(fid, part, walk, tokens)) + '</g>')


def draw_steps(content, stairs):
    """Each stair region as a group of its box (hidden) and one line per tread, dense treads hidden."""
    from .stairs import tread_lines
    for f in stairs:
        p = f['properties']
        treads = [{'id': f'{f["id"]}.t{k}', 'geometry': g}
                  for k, g in enumerate(tread_lines(f['geometry'], p['direction'], p['treads']))]
        shown = shown_treads(treads, p['up'] if p['up'] is not None else p['direction'])
        up = '' if p['up'] is None else f' rm:up="{p["up"]}"'
        content.add('steps.gen.stairs', f'<g id={quoteattr(f["id"])} rm:count="{p["treads"]}"{up}>'
                    + D.path(f['id'] + '.box', 'rm-m-detail', D.poly_d(f['geometry']), ' display="none"')
                    + ''.join(D.path(g['id'], 'rm-m-step', D.line_d(g['geometry']),
                                     '' if g['id'] in shown else ' display="none"') for g in treads)
                    + '</g>')


def draw_stencils(content, style, tokens):
    for st in (style or {}).get('stencils', []):
        content.symbols.add(st['stencil'])
        content.add(STENCIL_GROUP.get(st['stencil'], 'decorations.gen.stencils'),
                    D.use(f'stencil.{st["id"]}', st['stencil'], st['at'][0], st['at'][1], tokens,
                          rotate=st.get('rotate', 0.0), scale=st.get('scale', 1.0)))


def ornaments_with_agent_labels(bundle, frame, style, repo):
    """The ornament file after the agent's labels are written into `generated` (SPEC 8.2)."""
    from . import features
    if not bundle.exists('ornaments.json'):
        return None
    doc = bundle.read_json('ornaments.json')
    gen = [o for o in doc['generated'] if o.get('source', {}).get('rule') != 'mapgen.agent']
    gen += [SC.agent_ornament(lab) for lab in (style or {}).get('labels', [])]
    # The labels go into the bundle copy only: the committed file keeps no mapgen.agent labels (SPEC v2 9.1, Q15).
    return features.save_ornaments(bundle, frame, gen, doc.get('generator', {}).get('client'), repo, write_repo=False)


def draw_labels(content, doc, frame, tokens, repo):
    if not doc:
        return
    name = SC.zone_namer(repo)
    merged = [merge_patch(o, doc.get('overrides', {}).get(o['id'], {})) for o in doc['generated']] + doc['manual']
    for o in merged:
        if o.get('hidden') or o['type'] not in D.TYPE_CLASS:
            continue
        content.add('labels.gen', D.label_svg(o, frame, tokens, name))


# ---- the document ---------------------------------------------------------------------------------------------------

def svg_text(bundle, frame, content, levels, tokens, repo):
    with open(os.path.join(repo, TOKENS_CSS)) as fh:
        css = fh.read()
    meta = {'map': frame['map'], 'zone': frame['zone'], 'map_id': frame['map_id'], **frame['record'],
            'tool': 'tools/mapgen step-4', 'tiers': ' '.join(frame['tiers']),
            'geometry': file_hash(bundle.path('geometry', 'walkable.geojson')),
            'tokens': file_hash(os.path.join(repo, TOKENS))}
    for name, parts in (('style', ('metadata', 'mapgen', f'{bundle.map}.style.json')),
                        ('ornaments', ('metadata', 'ornaments', f'{bundle.map}.json'))):
        p = os.path.join(repo, *parts)
        if os.path.exists(p):
            meta[name] = file_hash(p)
    symbols = ''.join(D.symbol(s, repo) for s in sorted(content.symbols))
    sd = tokens['edge_glow']['width_px'] / tokens['units']['px_per_map_unit'] / 2
    glow = f'<filter id="rm-glow" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{sd:.2f}"/></filter>'
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           f'<svg xmlns="{NS["svg"]}" xmlns:inkscape="{NS["inkscape"]}" xmlns:sodipodi="{NS["sodipodi"]}" '
           f'xmlns:xlink="{NS["xlink"]}" xmlns:rm="{NS["rm"]}" width="2048" height="2048" viewBox="0 0 512 512">',
           '<metadata><rm:mapgen ' + ' '.join(f'{k}={quoteattr(str(v))}' for k, v in meta.items()) + '/></metadata>',
           f'<defs><style id="rm-tokens">{escape(css)}</style>{glow}{"".join(content.defs)}{symbols}</defs>']
    for lid, owner in layer_ids(repo):
        out.append(f'<g id="{lid}" inkscape:groupmode="layer" inkscape:label="{lid}">')
        out.append(f'<g id="{lid}.gen">')
        if not GEN_GROUPS[lid]:
            out.append(''.join(content.groups.get(f'{lid}.gen', [])))
        for g in GEN_GROUPS[lid]:
            for name in ([g.format(level=l) for l in levels] if '{level}' in g else [g]):
                gid = f'{lid}.gen.{name}'
                attrs = ' display="none"' if gid == 'shading.gen.render' else ''
                out.append(f'<g id="{gid}"{attrs}>' + ''.join(content.groups.get(gid, [])) + '</g>')
        out.append('</g>')
        if owner == 'both':
            out.append(f'<g id="{lid}.art" inkscape:groupmode="layer" inkscape:label="{lid}.art"/>')
        out.append('</g>')
    out.append('</svg>')
    return '\n'.join(out) + '\n'


def is_layer(el):
    return el.tag == '{%s}g' % NS['svg'] and el.get(INK + 'groupmode') == 'layer'


def carry_over(new_root, old_root, known):
    """SPEC 9.4: copy `.art` subtrees, unknown top-level layers (at their old position), non-rm defs and the
    sodipodi:namedview from the previous SVG. Returns what was copied."""
    copied = {'art': [], 'layers': [], 'defs': [], 'namedview': False}
    new_layers = {el.get('id'): el for el in new_root if is_layer(el)}
    prev_known = None
    for el in old_root:
        if not is_layer(el):
            continue
        lid = el.get('id')
        if lid in known:
            prev_known = lid
            art = el.find(f'svg:g[@id="{lid}.art"]', NS)
            mine = new_layers.get(lid)
            if art is None or mine is None:
                continue
            slot = mine.find(f'svg:g[@id="{lid}.art"]', NS)
            twin = copy.deepcopy(art)
            if slot is not None:
                mine.replace(slot, twin)
            else:
                mine.append(twin)
            copied['art'].append(lid)
        else:
            twin = copy.deepcopy(el)
            if prev_known is not None and prev_known in new_layers:
                new_layers[prev_known].addnext(twin)
            else:
                first = next((c for c in new_root if is_layer(c)), None)
                if first is not None:
                    first.addprevious(twin)
                else:
                    new_root.append(twin)
            new_layers[lid] = twin
            prev_known = lid
            copied['layers'].append(lid)
    old_defs, new_defs = old_root.find('svg:defs', NS), new_root.find('svg:defs', NS)
    if old_defs is not None and new_defs is not None:
        for d in old_defs:
            did = d.get('id') if isinstance(d.tag, str) else None
            if did and not did.startswith('rm-'):
                new_defs.append(copy.deepcopy(d))
                copied['defs'].append(did)
    nv = old_root.find('sodipodi:namedview', NS)
    if nv is not None:
        new_root.insert(1, copy.deepcopy(nv))
        copied['namedview'] = True
    return copied


def apply_hidden(root, hidden):
    """The hide hook: generated elements (inside a `.gen` group) whose id is listed get display="none" and
    rm:hidden="1". Returns the listed ids that point at nothing generated."""
    found = set()
    for el in root.iter():
        eid = el.get('id') if isinstance(el.tag, str) else None
        if eid in hidden and any(a.get('id', '').endswith('.gen') for a in el.iterancestors()):
            el.set('display', 'none')
            el.set('{%s}hidden' % NS['rm'], '1')
            found.add(eid)
    return sorted(hidden - found)


def previous_svg(bundle, repo='.'):
    p = os.path.join(repo, SVG_DIR, f'{bundle.map}.svg')
    return p if os.path.exists(p) else None


def build(bundle, repo='.', previous=None, write_repo=True):
    t0 = time.time()
    frame = bundle.frame()
    tokens = load_tokens(repo)
    style = SC.load_style(bundle.map, repo)
    if style is not None:
        res = SC.run(bundle, repo, write=write_repo)
        if res['errors']:
            raise SystemExit(f'{bundle.map}: stylecheck failed, assemble stopped:\n  ' + '\n  '.join(res['errors']))
        if write_repo:
            style = SC.load_style(bundle.map, repo)        # orphans moved out
    feats = bundle.read_features('geometry', 'walkable.geojson')
    edges = bundle.read_features('geometry', 'edges.geojson')
    stairs = bundle.read_features('geometry', 'stairs.geojson') if bundle.exists('geometry', 'stairs.geojson') else []
    levels = sorted({f['properties'].get('level', 0) for f in feats if f['properties']['kind'] == 'walkable'}) or [0]
    theme = frame['params']['theme_kind']
    town = theme in ('town', 'dungeon')
    classes = candidate_classes(bundle, style)
    content = Content()

    content.add('paper.gen.fill', '<rect id="paper.fill" class="rm-f-paper" x="0" y="0" width="512" height="512"/>')
    dropped = draw_fills(content, feats, classes, frame)
    draw_candidates(content, classes, town)
    walk = union(feats, {'walkable'})
    if not town and not walk.is_empty:                   # edge glow inside field edges (tokens edge_glow)
        k = tokens['units']['px_per_map_unit']
        content.defs.append(f'<clipPath id="rm-clip-walk"><path d="{D.poly_d(walk)}"/></clipPath>')
        content.add('terrain.gen.walkable-L0', f'<path id="glow.0" class="rm-c-edge_glow" fill="none" '
                    f'stroke-width="{tokens["edge_glow"]["width_px"] / k:.2f}" stroke-opacity="0.8" '
                    f'clip-path="url(#rm-clip-walk)" filter="url(#rm-glow)" d="{D.poly_d(walk)}"/>')
    upper_parts = [f['geometry'] for f in feats if f['properties']['kind'] == 'walkable'
                   and f['properties']['level'] > 0
                   and (f['properties']['level'], f['properties'].get('piece')) not in dropped]
    upper_parts += [c['geometry'] for cls, c in classes.values() if cls == 'bridge']
    upper = shapely.union_all(upper_parts).buffer(0.05) if upper_parts else None
    draw_edges(content, edges, frame, tokens, (style or {}).get('segments', {}), upper, walk, dropped)
    for f in feats:
        p = f['properties']
        if p['kind'] == 'interior' and classes.get(f'interior.{p["sub_area"]}', ('interior',))[0] == 'interior':
            content.add('walls.gen.interiors', D.path(f['id'], 'rm-m-detail', D.poly_d(f['geometry']),
                                                      ' stroke-opacity="0.5"'))
    draw_steps(content, stairs)
    draw_stencils(content, style, tokens)
    content.add('grid.gen', D.path('grid.lines', 'rm-m-grid', D.grid_lines()))
    doc = ornaments_with_agent_labels(bundle, frame, style, repo)
    draw_labels(content, doc, frame, tokens, repo)
    out_dir = os.path.dirname(bundle.path('out', 'x'))
    if bundle.exists('render', 'R0_L0.png'):           # linked, never embedded (Q6)
        content.add('shading.gen.render', '<image id="render.R0_L0" href="../render/R0_L0.png" x="0" y="0" '
                    'width="512" height="512"/>')
    if theme == 'field' and bundle.exists('heights', 'hillshade.png'):
        shutil.copyfile(bundle.path('heights', 'hillshade.png'), os.path.join(out_dir, 'hillshade.png'))
        hs = tokens['shading']['hillshade']
        clip = ' clip-path="url(#rm-clip-walk)"' if not walk.is_empty else ''   # outside the floor it is fill
        content.add('shading.gen.hillshade', f'<image id="hillshade" href="hillshade.png" x="0" y="0" width="512" '
                    f'height="512" opacity="{hs["opacity"]}" style="mix-blend-mode:{hs["blend"]}"{clip}/>')

    text = svg_text(bundle, frame, content, levels, tokens, repo)
    root = etree.fromstring(text.encode('utf-8'), etree.XMLParser(huge_tree=True))
    prev = previous if previous is not None else previous_svg(bundle, repo)
    copied = {'art': [], 'layers': [], 'defs': [], 'namedview': False}
    if prev:
        copied = carry_over(root, etree.parse(prev, etree.XMLParser(huge_tree=True)).getroot(),
                            {lid for lid, _ in layer_ids(repo)})
    missing = apply_hidden(root, SC.hidden_ids(bundle.map, repo))
    svg_path = bundle.path('out', f'{bundle.map}.svg')
    etree.ElementTree(root).write(svg_path, xml_declaration=True, encoding='UTF-8')
    png_path = bundle.path('out', f'{bundle.map}.png')
    subprocess.run(['rsvg-convert', '-w', str(frame['grid']), '-h', str(frame['grid']), svg_path, '-o', png_path],
                   check=True)
    info = {'previous': prev, 'copied': copied, 'hidden_missing': missing,
            'classed': len((style or {}).get('classes', {})), 'stencils': len((style or {}).get('stencils', [])),
            'labels': len(doc['generated']) + len(doc['manual']) if doc else 0}
    bundle.write_json(info, 'out', 'assemble.json')
    bundle.log('assemble', t0, bytes=os.path.getsize(svg_path), levels=len(levels), art=len(copied['art']),
               layers_kept=len(copied['layers']), hidden_missing=len(missing), labels=info['labels'])
    return svg_path
