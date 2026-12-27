"""Where the names of seas, rivers and lakes may stand: zones/water-names.json. Our own code.

Spalose wants the names of the sea where the older maps of Remapster have them (2026-12-26). No role may see those maps, so the middle of
each name, its line breaks and its type were measured by hand, to about 6 px, and only these numbers are in the file. The decorator's sandbox
gets those of its map as water-names.json, in the format of labels.json, as a suggestion: nothing checks whether a name stands there.
A map without an entry has none, and an alternate that is stored as a patch gets none, since its names are its original's.
"""
import json
import logging
import os
import re

from . import alternate as AL
from .imgio import json_text

SOURCE = 'zones/water-names.json'
FILE = 'water-names.json'


def names(key, repo='.'):
    """The measured names of the map `key`, [{'text', 'type', 'at': [x, y] in px}]."""
    path = os.path.join(repo, SOURCE)
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)['maps'].get(key, [])


def labels(entries):
    """The names as labels, each with its middle at the place."""
    return [{'id': 'water.' + re.sub(r'[^a-z0-9]+', '-', n['text'].lower().replace("'", '')), 'type': n['type'], 'anchor': {'map': n['at']},
             'label': {'text': n['text'], 'align': 'center', 'valign': 'middle'}} for n in entries]


def for_decorator(bundle, repo='.'):
    """The file for the decorator's sandbox, or None. It helps, and stops no run."""
    if AL.is_one(bundle):
        return None
    try:
        found = labels(names(bundle.map, repo))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        logging.getLogger('mapgen').warning(f'{SOURCE}: not given to the decorator: {e}')
        return None
    return json_text({'units': 'px', 'labels': found}) if found else None
