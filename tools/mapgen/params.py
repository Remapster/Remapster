"""Default parameters, per-zone kinds and art styles. metadata/mapgen/<map>.json overrides any of them per map."""
import copy
import json
import os

import numpy as np

SETTINGS_DIR = 'metadata/mapgen'

DEFAULTS = {
    # Floor rule (POC): a triangle is floor if its normal is within 50 degrees of up and its wall bit is clear.
    'floor_slope_deg': 50.0,
    # Outline cleanup, in map units (512 space), as in the POC (SPEC Q9: keep map units for attempt 1).
    'weld': 0.05,          # per-triangle growth before the union, so placement seams merge
    'close': 0.6,          # morphological closing radius: fills pillar notches, keeps convex corners
    'simplify': 0.2,       # Douglas-Peucker tolerance
    'min_area': 0.5,       # islands and holes smaller than this (m.u.^2) are dropped
    'frame_margin': 0.0,   # floor whose projected centroid is off the 512 frame by more than this is dropped
    'bounds_margin_yalm': 16.0,
    'grid': 2048,
    'reach': None,         # on | off; None = off for zones with three or more map records (Q10), else on
    # Recast bake (SPEC 6.3), in yalms
    'cell_size': 0.25,
    'cell_height': 0.1,
    'agent_height': 2.0,
    'climb': 1.0,
    'wade': None,          # water spans passable; None = on in fields, off in towns and dungeons
    'max_drop': 0.0,       # one-way drops up to this height; 0 = off
    'min_piece': 4.0,      # m.u.^2: smaller level regions take their neighbour's level
    'min_unreached': 25.0,  # m.u.^2: smallest unreached floor component listed
    'min_wall': 0.5,       # m.u.^2: smallest wall-between-floors component cut from the fill
    'min_inner_edge': 1.0,  # map units: shorter inner-edge lines are dropped
    'cut_above': 3.0,      # yalms above the cut surface that the level renders keep
    'min_step_len': 1.0,   # yalms: shorter step lines are dropped (kerbs, planters)
    'loose_steps': None,   # step lines outside a flight: None = kept except in fields (rocks and tree bases there)
    'theme_kind': None,    # town | field | dungeon; None = from ZONE_KIND
    'art_style': None,     # line | field | dark; None = from ART_STYLE
    'client_style': 'auto',  # mask style for the client map; auto = dark if the map's border is dark, else line
    'water_terrain': 9,
}

# Towns draw straight built walls and no hillshade (style sheet). Zones not listed are fields or dungeons by the
# number of map records (one record: field; several: dungeon).
TOWNS = {26, 48, 50, 53, 80, 87, 94, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245,
         246, 247, 248, 249, 250, 252, 256, 257, 280, 281}

# Art styles for the compare (POC compare.py): 'line' parchment line drawings, 'field' filled regions, 'dark'.
ART_STYLE = {100: 'field', 101: 'field', 102: 'field', 103: 'field', 104: 'field', 114: 'dark', 132: 'field',
             81: 'field', 265: 'field', 4: 'field'}


def floor_cos(params):
    return float(np.cos(np.radians(params['floor_slope_deg'])))


def settings_path(map_key, repo='.'):
    return os.path.join(repo, SETTINGS_DIR, f'{map_key}.json')


def load_settings(map_key, repo='.'):
    p = settings_path(map_key, repo)
    if not os.path.exists(p):
        return {}
    with open(p) as fh:
        return json.load(fh)


def effective(map_key, zone, n_records, repo='.'):
    """DEFAULTS with zone-derived values filled in and the map's settings file merged on top."""
    params = copy.deepcopy(DEFAULTS)
    params['theme_kind'] = 'town' if zone in TOWNS else ('dungeon' if n_records >= 3 else 'field')
    params['art_style'] = ART_STYLE.get(zone, 'line')
    params.update(load_settings(map_key, repo).get('params', {}))
    if params['reach'] is None:
        params['reach'] = 'off' if n_records >= 3 else 'on'
    if params['wade'] is None:
        params['wade'] = params['theme_kind'] == 'field'
    if params['loose_steps'] is None:
        params['loose_steps'] = params['theme_kind'] != 'field'
    return params


def cell_u2(params, s):
    """Area of one bake cell in m.u.^2 at map scale s (map units per yalm)."""
    return (params['cell_size'] * s) ** 2
