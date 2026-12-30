"""Setup's word to the coordinator on how much of a map's floor is gone (SPEC 55). It only informs: nothing waits for it.

The walkable floor is compared with the one on origin/master, and that of a map which is not there with what the limits before 2026-12-29
(params.FORMER) would give. Most of what the new limits take away is rock that nobody gets on, but a closed gate or a single high step can
take away ground that people do get to. The simulated walker of reachable.geojson says which of the two it is."""
import copy
import json
import shutil
import tempfile
import time

import numpy as np
import shapely

from . import bake, notes, reach
from .layout import PX
from .params import FORMER, LIMITS, load_settings

SHARE = .25                 # of the floor: less is not worth a word
PLACE, MOST = 150.0, 4      # yalm²: a part worth its place; as many are named


def area(doc):
    """Map units² of floor in a walkable.geojson."""
    return sum(shapely.geometry.shape(f['geometry']).area for f in doc['features'] if f['properties']['kind'] == 'walkable')


def spans(bundle):
    """(the spans of the bake, the mask of those that are reached floor inside the map)."""
    frame, rec = bundle.frame(), bundle.frame()['record']
    s = bake.load_spans(bundle.path('nav', 'main.spans.npz'))
    x, n = reach.centres(s)
    u, v = frame['s'] * x - rec['off_x'], -frame['s'] * n - rec['off_y']
    return s, reach.load(bundle, ('reached',))['main_reached'] & reach.passable(s, frame['params']) & (u >= 0) & (u < 512) & (v >= 0) & (v < 512)


def former(bundle, client):
    """`spans` with the former limits, baked in a folder of its own."""
    with tempfile.TemporaryDirectory(dir=bundle.cache) as tmp:          # not in the system's: that may be memory
        old, frame = copy.copy(bundle), bundle.frame()
        old.zone = old.cache = old.root = tmp
        old.write_json({**frame, 'params': {**frame['params'], **FORMER}}, 'frame.json')
        shutil.copy(bundle.path('collision.npz'), old.path('collision.npz'))
        bake.build(old)
        reach.build(old, client, load_settings(bundle.map, bundle.repo))
        return spans(old)


def walked(bundle, client, s, on):
    """Those of the spans that the simulated walker gets to or is in doubt about, as past a block; None when it cannot say."""
    try:
        from . import reachable as RB, stops         # they need numba
        frame, fl = bundle.frame(), RB.Flood(stops.take_ground(bundle, client))
        boxes, markers = RB.arrivals(bundle, client)
        known = RB.flood(fl, boxes, markers, 4 / frame['s'], RB.stops_of(client, frame['zone']))
        return np.isin(RB.of_spans(s, on, fl) % 8, (RB.FOOT, RB.DROP, RB.DOUBT)) if known else None
    except (Exception, SystemExit) as e:             # as in barriers.advice
        bundle.log('loss-walker-failed', time.time(), error=f'{type(e).__name__}:{e}'.replace(' ', '_')[:200])
        return None


def places(bundle, s, sel, start=False):
    """'900 yalm² at (812, 40) px' of each of the largest pieces of the spans, with the `seeds` entry that starts the flood there."""
    frame, rec, (piece, size) = bundle.frame(), bundle.frame()['record'], reach.components(s, sel)
    x, n, h, out = *reach.centres(s), reach.floor_h(s), []
    for k in np.argsort(-size)[:MOST]:
        if size[k] * s['cs'] ** 2 >= PLACE:
            at = np.flatnonzero(piece == k)
            q = at[np.hypot(x[at] - x[at].mean(), n[at] - n[at].mean()).argmin()]
            seed = json.dumps({'x': round(float(x[q]), 1), 'n': round(float(n[q]), 1), 'h': round(float(h[q]), 1)})
            out.append(f'{size[k] * s["cs"] ** 2:,.0f} yalm² at ({(frame["s"] * x[q] - rec["off_x"]) * PX:.0f}, {(-frame["s"] * n[q] - rec["off_y"]) * PX:.0f}) px'
                       + (f', seed {seed}' if start else ''))
    return '; '.join(out)


def _on_main(bundle, name):
    blob = notes.on_main(bundle).get(name)
    return json.loads(notes._git(bundle, 'cat-file', 'blob', blob)) if blob else None


def _told(limits):
    return f'{limits["floor_slope_deg"]:g} degrees and {limits["climb"]:g} yalm'


def lines(bundle, client):
    """[lines] for the coordinator: other limits than the map has on origin/master, and a loss of more than SHARE of its floor."""
    t0, out = time.time(), []
    try:
        frame, had, floor = bundle.frame(), _on_main(bundle, 'frame.json'), _on_main(bundle, 'walkable.geojson')
        mine = {k: frame['params'][k] for k in LIMITS}
        if had and any(had['params'][k] != mine[k] for k in LIMITS):
            out.append(f'{bundle.map}: its floor is now made with other limits, {_told(mine)} (it was {_told(had["params"])})')
        elif mine == FORMER:
            out.append(f'{bundle.map}: it keeps the limits it was drawn with, {_told(mine)}, until a full-regeneration run of it, or of its original')
        old = None
        if floor:
            than, was, now = 'on origin/master', area(floor) / frame['s'] ** 2, area(bundle.read_json('geometry', 'walkable.geojson')) / frame['s'] ** 2
        elif mine != FORMER:
            old, (s, on) = former(bundle, client), spans(bundle)
            than, was, now = f'with {_told(FORMER)}', old[1].sum() * s['cs'] ** 2, on.sum() * s['cs'] ** 2
        else:
            return out
        share = 1 - now / was if was else 0
        if share > SHARE:
            limits = mine != FORMER and not (had and all(had['params'][k] == mine[k] for k in LIMITS))
            why = _where(bundle, client, old) if limits else 'The limits for slopes and steps are the same, so something else took it, such as an `exclude` remark or the cut.'
            out.append(f'{bundle.map}: warning: {share:.0%} of the walkable floor is gone: {now:,.0f} yalm², {was:,.0f} {than}. {why} It stops nothing.')
        bundle.log('loss', t0, share=f'{share:.3f}')
    except (Exception, SystemExit) as e:             # it only informs
        bundle.log('loss-failed', t0, error=f'{type(e).__name__}:{e}'.replace(' ', '_')[:200])
    return out


def _where(bundle, client, old):
    """Where the floor of the former limits is gone, and how much of that people get to."""
    (s, was), (new, on) = old or former(bundle, client), spans(bundle)
    place = lambda t: (t['j'].astype(np.int64) * t['width'] + t['i']) * 2 ** 20 + t['y']          # y in cells: both bakes have one grid
    still, mine = np.unique(place(new)[on]), place(s)
    gone = was & ~np.any([np.isin(mine + d, still) for d in range(-2, 3)], 0)
    text = f'The largest parts: {places(bundle, s, gone) or "none of a size"}. '
    get, starts = walked(bundle, client, s, gone), bundle.frame()['params'].get('reach') != 'off'      # off: all floor counts, and a start does nothing
    if get is None:
        return text + ('Look at them: where people do get there, the map needs a start (`seeds` in its settings.json) and setup again.' if starts else 'Look at them.')
    named = places(bundle, s, get, start=starts)
    if not named:
        return text + 'The simulated walker gets to none of them.'
    return text + (f'By the simulated walker people get, or may get, to {get.sum() * s["cs"] ** 2:,.0f} yalm² of it: {named}. Look there' +
                   (': where people do get to it, give the map that start (`seeds` in its settings.json, with a `why`) and run setup again.' if starts else '.'))
