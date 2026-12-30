"""The targets (SPEC 56): what a finished map is made into for one use of it, each in a file of its own, assets/targets/<name>.json."""
import json
import os

FOLDER = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'targets')
FORMAT = 1
# what `leave_out` can name, with its id in map.svg; the last two are more than one element (addon.leave_out)
PARTS = {'title': 'title', 'compass': 'compass', 'banner': 'ornaments.gen.banner', 'grid-letters': 'grid.letters', 'paper': 'texture',
         'torn-edge': None, 'ships': None}


def load(name):
    """The target `name`. Stops at one that is not there, and at a name in it that nobody knows."""
    there = sorted(f[:-5] for f in os.listdir(FOLDER) if f.endswith('.json'))
    if name not in there:
        raise SystemExit(f'no target {name}; there are {", ".join(there)}')
    with open(os.path.join(FOLDER, f'{name}.json'), encoding='utf-8') as fh:
        target = json.load(fh)
    if target['format'] != FORMAT:
        raise SystemExit(f'target {name}: its format is {target["format"]}, not {FORMAT}')
    if unknown := [n for n in target['leave_out'] if n not in PARTS]:
        raise SystemExit(f'target {name}: nothing to leave out is called {", ".join(unknown)}; there are {", ".join(PARTS)}')
    return target
