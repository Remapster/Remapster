"""The `collision` and `walkable` stages (SPEC.md 6.2, 6.4), build step 1: the POC method behind the new formats.

Step 1 has no Recast bake, so every floor triangle of the map's map_id inside the frame counts as reached
(`reach: off`) and everything is level 0. Each walkable polygon is a piece. Zone-DAT floor becomes `walkable`,
sub-area floor becomes `interior` (one feature set per sub-area), terrain-9 floor becomes `water`. Edges are the
pieces' outlines, one segment per ring, with the default line class of the zone kind (6.4 step 5).
"""
import time

import numpy as np
import shapely
from shapely.geometry import LineString, MultiPolygon, Polygon

from . import collision
from .bundle import feature, polygons, stable_id
from .frame import project
from .params import floor_cos


def decode(bundle, client):
    """`collision` stage: decode the zone DAT and the sub-area DATs its RID `m` records name."""
    t0 = time.time()
    frame = bundle.frame()
    subs = sorted({b.param for b in client.rid_boxes(frame['zone']) if b.id[:1] == 'm' and b.param > 0})
    tris, loaded = collision.load_zone(client, frame['zone'], subs)
    collision.save(bundle.path('collision.npz'), tris)
    frame['client']['sub_area_dats'] = {str(k): v for k, v in loaded.items()}
    bundle.write_json(frame, 'frame.json')
    bundle.log('collision', t0, triangles=len(tris['a']), placements=tris['pairs'], sub_areas=len(loaded),
               map_ids=','.join(map(str, sorted(set(tris['map_id'].tolist())))))
    return tris


def floor_mask(tris, params):
    return (tris['normal'][:, 2] >= floor_cos(params)) & ~tris['wall']


def projected(tris, frame, sel):
    """(N, 3, 2) map-unit triangles of the selected triangles."""
    out = []
    for k in ('a', 'b', 'c'):
        u, v = project(frame, tris[k][sel, 0], tris[k][sel, 1])
        out.append(np.stack([u, v], axis=1))
    return np.stack(out, axis=1)


def in_frame(tri2d, margin=0.0):
    """Triangles whose projected centroid lies on the 512 map image (drops distant scenery)."""
    c = tri2d.mean(axis=1)
    return (c[:, 0] >= -margin) & (c[:, 0] <= 512 + margin) & (c[:, 1] >= -margin) & (c[:, 1] <= 512 + margin)


def union_polygon(tri2d, params):
    """POC walkable_polygon: weld, union, closing, simplify, drop specks. Returns a MultiPolygon, largest first."""
    if not len(tri2d):
        return MultiPolygon()
    weld, close = params['weld'], params['close']
    polys = shapely.polygons(tri2d)
    polys = polys[shapely.area(polys) > 1e-9]                    # degenerate (vertical) triangles
    merged = shapely.union_all(shapely.buffer(polys, weld, quad_segs=2))
    merged = merged.buffer(close - weld, quad_segs=4).buffer(-close, quad_segs=4)  # closing; keeps convex corners
    merged = merged.simplify(params['simplify'], preserve_topology=True)
    clean = []
    for p in polygons(merged):
        if p.area < params['min_area']:
            continue
        holes = [h for h in p.interiors if Polygon(h).area >= params['min_area']]
        clean.append(Polygon(p.exterior, holes))
    return MultiPolygon(sorted(clean, key=lambda p: -p.area))


def map_floor(tris, frame):
    """(indices, projected triangles) of the map's floor triangles inside the frame: the POC selection."""
    params = frame['params']
    on_map = (tris['map_id'] == frame['map_id']) & floor_mask(tris, params)
    tri2d = projected(tris, frame, on_map)
    keep = in_frame(tri2d, params['frame_margin'])
    return np.flatnonzero(on_map)[keep], tri2d[keep], int((~keep).sum())


def poc_polygon(tris, frame):
    """All floor of the map (walkable, interiors and water) in one union: the POC's unfiltered geometry. Used by the
    check's POC-comparable row; separate unions per kind leave seams that a single union does not have."""
    _, tri2d, _ = map_floor(tris, frame)
    return union_polygon(tri2d, frame['params'])


def default_line_class(theme_kind, side='void'):
    """SPEC 6.4 step 5: towns use wall_built for every side but water; elsewhere wall (cliff for field drops)."""
    if side == 'water':
        return 'water_edge'
    if theme_kind == 'town':
        return 'wall_built'
    if side == 'drop' and theme_kind == 'field':
        return 'cliff'
    return 'wall'


def build(bundle):
    t0 = time.time()
    frame = bundle.frame()
    params = frame['params']
    tris = collision.load(bundle.path('collision.npz'))
    idx, tri2d, off_frame = map_floor(tris, frame)
    source, terrain = tris['source'][idx], tris['terrain'][idx]
    water = terrain == params['water_terrain']
    counts = {'floor_triangles': len(idx) + off_frame, 'off_frame': off_frame}

    groups = [('walkable', (source == 0) & ~water, {}), ('water', (source == 0) & water, {})]
    groups += [('interior', source == sa, {'sub_area': int(sa)}) for sa in sorted(set(source[source > 0].tolist()))]
    feats, edges = [], []
    piece = 0
    for kind, sel, props in groups:
        h = np.concatenate([tris[k][idx[sel], 2] for k in ('a', 'b', 'c')]) if sel.any() else np.zeros(0)
        for poly in union_polygon(tri2d[sel], params).geoms:
            extra = {'level': 0, **props}
            if kind == 'walkable':
                extra['piece'] = piece
                piece += 1
            if len(h):
                extra['h'] = [round(float(h.min()), 2), round(float(h.max()), 2)]
            fid = stable_id(kind, 0, poly)
            feats.append(feature(fid, kind, poly, **extra))
            if kind != 'walkable':
                continue
            for ring in [poly.exterior, *poly.interiors]:
                line = LineString(ring.coords)
                edges.append(feature(stable_id('edge', 0, line), 'outline', line, level=0, piece=extra['piece'],
                                     side='void', line_class=default_line_class(params['theme_kind'])))
        counts[f'{kind}_triangles'] = counts.get(f'{kind}_triangles', 0) + int(sel.sum())
    bundle.write_features(feats, 'geometry', 'walkable.geojson')
    bundle.write_features(edges, 'geometry', 'edges.geojson')
    walk = [f for f in feats if f['properties']['kind'] == 'walkable']
    hs = [f['properties']['h'] for f in walk if 'h' in f['properties']]
    frame['levels'] = [{'level': 0, 'h': [min(a for a, _ in hs), max(b for _, b in hs)] if hs else None,
                        'area_u2': round(sum(f['geometry'].area for f in walk), 2)}]
    bundle.write_json(frame, 'frame.json')
    counts.update(pieces=piece, interiors=len({f['properties'].get('sub_area') for f in feats
                                               if f['properties']['kind'] == 'interior'}),
                  water=sum(f['properties']['kind'] == 'water' for f in feats), edges=len(edges))
    bundle.log('walkable', t0, **counts)
    return feats, edges
