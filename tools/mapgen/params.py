"""Default parameters, per-zone kinds and art styles. zones/<zone>/<id>/settings.json overrides any of them per map."""
import copy
import json
import os

import numpy as np

from . import zonefile
from .bundle import zone_dir

SETTINGS = 'settings.json'          # in the map's folder of zones/

DEFAULTS = {
    # Floor rule (POC): a triangle is floor if its normal is within this of up and its wall bit is clear. Tried in the game: people
    # climb 44.8 degrees and never 45, at which many ramps are modelled (SPEC 55).
    'floor_slope_deg': 44.9,
    # Outline cleanup, in map units (512 space), as in the POC (SPEC Q9: keep map units for attempt 1).
    'weld': 0.05,          # per-triangle growth before the union, so placement seams merge
    'close': 0.6,          # morphological closing radius: fills pillar notches, keeps convex corners
    'simplify': 0.2,       # Douglas-Peucker tolerance
    'min_area': 0.5,       # islands and holes smaller than this (m.u.^2) are dropped
    'frame_margin': 0.0,   # floor whose projected centroid is off the 512 frame by more than this is dropped
    'bounds_margin_yalm': 16.0,
    'grid': 2048,
    'reach': None,         # on | off; None = off for zones with three or more map records (Q10), else on
    # Recast bake (SPEC-v1 6.3), in yalms
    'cell_size': 0.25,
    'cell_height': 0.1,
    'agent_height': 2.0,
    'climb': 0.5,          # how high people step up, tried in the game (SPEC 55). What only has to lie near: NEAR
    'wade': None,          # water spans passable; None = from zone.json (zonefile.wade_of)
    'max_drop': 0.0,       # one-way drops up to this height; 0 = off
    'min_piece': 4.0,      # m.u.^2: smaller level regions take their neighbour's level
    'min_unreached': 25.0,  # m.u.^2: smallest unreached floor component listed
    'min_wall': 0.5,       # m.u.^2: smallest wall-between-floors component cut from the fill
    'min_inner_edge': 1.0,  # map units: shorter inner-edge lines are dropped
    'cut_above': 3.0,      # yalms above the cut surface that the level renders keep
    'theme_kind': None,    # town | field | dungeon; set from the map's type in zone.json (zonefile.LOOKS)
    'art_style': None,     # line | field | dark; None = from ART_STYLE
    'client_style': 'auto',  # mask style for the game map; auto = dark if the map's border is dark, else line
    'water_terrain': 9,
}

# How steep and how high people climb, and what every map drawn before 2026-12-29 was made with: it keeps that (frame.limits).
LIMITS = ('floor_slope_deg', 'climb')
FORMER = {'floor_slope_deg': 50.0, 'climb': 1.0}
NEAR = 1.0                  # yalm: how far the floor of a door's box, of a shop's shell or at a shore may lie from the floor it belongs to

# Art styles for the compare (POC compare.py): 'line' parchment line drawings, 'field' filled regions, 'dark'.
ART_STYLE = {100: 'field', 101: 'field', 102: 'field', 103: 'field', 104: 'field', 114: 'dark', 132: 'field',
             81: 'field', 265: 'field', 4: 'field'}


def floor_cos(params):
    return float(np.cos(np.radians(params['floor_slope_deg'])))


def over(params):
    """The height difference of two floors in the bake from which on it is more than a step. The bake has whole cells of height, so a step
    of just `climb` comes out a rounding error higher or lower: half a cell more."""
    return params['climb'] + params['cell_height'] / 2


def settings_path(map_key, repo='.'):
    return os.path.join(zone_dir(map_key, repo), SETTINGS)


def load_settings(map_key, repo='.'):
    p = settings_path(map_key, repo)
    if not os.path.exists(p):
        return {}
    with open(p, encoding='utf-8') as fh:
        return json.load(fh)


def effective(map_key, zone, n_records, repo='.', drawn=None, limits=None):
    """DEFAULTS with the values the zone gives filled in and the map's settings file merged on top. `drawn`: the frame.json
    of a map that has a drawing, which keeps the look and the wading it was drawn with. `limits`: the LIMITS it keeps (frame.limits)."""
    params = {**copy.deepcopy(DEFAULTS), **(limits or {})}
    params['art_style'] = ART_STYLE.get(zone, 'line')
    params.update(load_settings(map_key, repo).get('params', {}))
    look = zonefile.style_of(map_key, repo)[1]
    params['theme_kind'] = drawn['params']['theme_kind'] if drawn else zonefile.LOOKS[look]
    if params['reach'] is None:
        params['reach'] = 'off' if n_records >= 3 else 'on'
    if params['wade'] is None:
        wade = drawn['params']['wade'] if drawn else zonefile.wade_of(map_key, repo)
        params['wade'] = zonefile.wades(look, n_records) if wade is None else wade
    return params


def cell_u2(params, s):
    """Area of one bake cell in m.u.^2 at map scale s (map units per yalm)."""
    return (params['cell_size'] * s) ** 2
