"""Synthetic collision soups for the bake, flood and walkable tests (SPEC-v1.md 6.3, 6.4).

World axes (x east, n north, h up). The test frame maps 1 yalm to 1 map unit: u = x, v = 512 - n.
"""
import os
from types import SimpleNamespace

import numpy as np

from tools.mapgen import bake, collision, osys, reach
from tools.mapgen.bundle import Bundle
from tools.mapgen.params import DEFAULTS


class Soup:
    def __init__(self):
        self.tris, self.terrain, self.source = [], [], []

    def _add(self, tri, terrain=0, source=0):
        self.tris.append(tri)
        self.terrain.append(terrain)
        self.source.append(source)

    def floor(self, x0, n0, x1, n1, h, terrain=0, source=0, h1=None):
        """A rectangle facing up; with h1 it ramps along x from h (at x0) to h1 (at x1)."""
        h1 = h if h1 is None else h1
        a, b, c, d = (x0, n0, h), (x1, n0, h1), (x1, n1, h1), (x0, n1, h)
        self._add((a, b, c), terrain, source)
        self._add((a, c, d), terrain, source)
        return self

    def wall(self, x0, n0, x1, n1, h0, h1, source=0):
        """A vertical rectangle from (x0, n0) to (x1, n1), h0 to h1."""
        a, b, c, d = (x0, n0, h0), (x1, n1, h0), (x1, n1, h1), (x0, n0, h1)
        self._add((a, b, c), 0, source)
        self._add((a, c, d), 0, source)
        return self

    def block(self, x0, n0, x1, n1, h0, h1, source=0):
        """A closed box: four walls, a top floor and a bottom facing down."""
        self.wall(x0, n0, x1, n0, h0, h1, source).wall(x1, n0, x1, n1, h0, h1, source)
        self.wall(x1, n1, x0, n1, h0, h1, source).wall(x0, n1, x0, n0, h0, h1, source)
        self.floor(x0, n0, x1, n1, h1, source=source)
        a, b, c, d = (x0, n0, h0), (x1, n0, h0), (x1, n1, h0), (x0, n1, h0)
        self._add((a, c, b), 0, source)
        self._add((a, d, c), 0, source)
        return self

    def stairs(self, x0, n0, x1, n1, h0, h1, steps):
        """Steps along x from h0 to h1: risers of (h1 - h0) / steps."""
        w = (x1 - x0) / steps
        for k in range(steps):
            hk = h0 + (h1 - h0) * (k + 1) / steps
            self.floor(x0 + k * w, n0, x0 + (k + 1) * w, n1, hk)
            self.wall(x0 + k * w, n0, x0 + k * w, n1, h0 + (h1 - h0) * k / steps, hk)
        return self

    def arrays(self):
        t = np.asarray(self.tris, float)
        nrm = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        ln = np.linalg.norm(nrm, axis=1, keepdims=True)
        nrm = nrm / np.maximum(ln, 1e-12)
        n = len(t)
        return {'a': t[:, 0], 'b': t[:, 1], 'c': t[:, 2], 'normal': nrm, 'wall': np.zeros(n, bool),
                'terrain': np.asarray(self.terrain, np.int64), 'map_id': np.zeros(n, np.int64),
                'roofed': np.zeros(n, bool), 'source': np.asarray(self.source, np.int64), 'pairs': n}


def frame(extent=40.0, **params):
    p = {**DEFAULTS, 'theme_kind': 'town', 'art_style': 'line', 'reach': 'on', 'wade': False, **params}
    return {'format': 'remapster-mapframe/1', 'map': '900', 'zone': 1, 'map_id': 0, 'remapster_map': 1, 's': 1.0,
            'grid': 512, 'record': {'scale': 5, 'off_x': 0, 'off_y': -512, 'file_id': 0},
            'bounds': {'x': [-2.0, extent], 'n': [-2.0, extent], 'margin_yalm': 0}, 'client': {},
            'params': p, 'levels': [], 'tiers': ['own']}


def box(kind, x, n, h, sx=2.0, sh=3.0, sn=2.0, rot=0.0, param=0, bid=None, link='', zone=1):
    """A RidBox-like record (client axes: height negative-up), centre h given up-positive."""
    return SimpleNamespace(zone=zone, id=bid or f'{kind}0', link=link, x=x, height=-h, north=n, rot_y=rot,
                           size=(sx, sh, sn), param=param)


class FakeClient:
    """rid_boxes of the test zone (1); boxes with another `zone` belong to that zone (zone-line destinations)."""
    tables_date = 'test'

    def __init__(self, boxes):
        self.boxes = boxes

    def rid_boxes(self, zone):
        return [b for b in self.boxes if getattr(b, 'zone', 1) == zone]

    def map_records(self):
        return {}

    def path(self, file_id):
        return None


def make_bundle(root, soup, boxes=(), **params):
    b = Bundle('900', repo=root)
    fr = frame(**params)
    tris = soup.arrays()
    subs = sorted(set(tris['source'][tris['source'] > 0].tolist()))
    fr['client']['sub_area_dats'] = {str(s): f'sa{s}' for s in subs}
    b.write_json(fr, 'frame.json')
    collision.save(b.path('collision.npz'), tris)
    return b, FakeClient(list(boxes))


def run(root, soup, boxes=(), stages=('bake', 'reach', 'walkable'), **params):
    """Bake, flood and the later stages named in `stages` (features, walkable, heights) on a synthetic
    soup. Returns the bundle."""
    from tools.mapgen import features, heights, walkable
    b, client = make_bundle(root, soup, boxes, **params)
    if 'bake' in stages:
        bake.build(b)
    if 'reach' in stages:
        reach.build(b, client, {})
    if 'features' in stages:
        features.build(b, client, write_repo=False)
    if 'walkable' in stages:
        walkable.build(b)
    if 'heights' in stages:
        heights.build(b)
    return b


def spans_at(b, x, n, name='main'):
    """(floor heights, reached flags, levels, pieces) of the spans in the column at world (x, n)."""
    s = bake.load_spans(b.path('nav', f'{name}.spans.npz'))
    r = reach.load(b)
    i = int(np.floor((x - s['bmin'][0]) / s['cs']))
    j = int(np.floor((n - s['bmin'][2]) / s['cs']))
    q = np.flatnonzero((s['i'] == i) & (s['j'] == j))
    fh = reach.floor_h(s)[q]
    return (np.round(fh, 2).tolist(), r[f'{name}_reached'][q].tolist(), r[f'{name}_level'][q].tolist(),
            r[f'{name}_piece'][q].tolist())


HAVE_RECAST = os.path.isdir(os.path.join(bake.RECAST_DIR, 'Recast')) and \
    (osys.WINDOWS or __import__('shutil').which('g++') is not None)      # Windows has no g++: there zig always builds it
