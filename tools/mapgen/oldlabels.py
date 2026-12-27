"""The label places of a map that `mapgen fresh` starts over: labels.before.json in the map's folder. Our own code.

A drawing from nothing gets nothing of the old one but this (Akaden, 2026-12-25: "Yes, keep label positions"), since labels that move
without a reason unbalance a map that was right. The file has each label's id, type, place and text, no leader, arrow, style or note,
and nothing of the drawing. `ops.fresh` writes it before it deletes, the decorator's sandbox gets it in the first run after that, and
`svgq labels` lists what moved. compose does not read it.

An alternate starts again with its original's names in their places, so of those it keeps only what was its own: the exits, and the names
that it had placed or written in another way.
"""
import json
import logging
import os

from . import alternate as AL
from . import byhand
from . import layout as LY
from .imgio import json_text

FILE = 'labels.before.json'
PLACE = {'anchor': ('map',), 'label': ('text', 'pre', 'sub', 'offset', 'align', 'valign', 'rotate', 'wrap', 'path')}
BROKEN = (ValueError, KeyError, TypeError, AttributeError)


def _places(data):
    """(the document's units or None, its labels with their places alone) of a labels.json's bytes."""
    doc = json.loads(data)
    whole = isinstance(doc, dict)
    out = [{**{k: x[k] for k in ('id', 'type') if k in x},
            **{k: {f: x[k][f] for f in fields if x[k].get(f) is not None} for k, fields in PLACE.items() if k in x}}
           for x in (doc['labels'] if whole else doc)]
    return doc.get('units') if whole else None, out


def text(bundle, read):
    """The file's text for the map whose files `read` gives (name: bytes or None); None when it has no label of its own to keep."""
    data = read('labels.json')
    if data is None or byhand.left('labels.json', data) == data:       # a `fresh` left it: the places are in the file that is there
        return None
    units, labels = _places(data)
    patch = read(AL.PATCH)
    if patch:
        of, head = AL.parse(patch)[:2]
        if 'labels.json' in head:
            theirs = _places(AL.blob(bundle, head['labels.json'][0], 'labels.json', of))[1]
            labels = [x for x in labels if x.get('type') == 'exit' or x not in theirs]
    return json_text({**({'units': units} if units else {}), 'labels': labels}) if labels else None


def now(bundle):
    """(the file's text for the map as it is, or None; [a line when labels.json cannot be read]). It writes nothing: `mapgen fresh` asks
    before it changes anything, and writes before it deletes. With None the file that is there stays, as after a `fresh` whose run never
    came to the labels."""
    try:
        return text(bundle, lambda name: AL._read(os.path.join(bundle.zone, name))), []
    except BROKEN as e:
        return None, [f'labels.json cannot be read, so its places are not kept: {e}']


def for_decorator(bundle, run=None):
    """The file in px for the decorator's sandbox, or None. Only until a run since the last `fresh` has placed the labels: after that
    labels.json has their places, and what an editor moved in it stays. `run`: the run under way, as for history.for_role."""
    from . import history as H
    data = AL._read(os.path.join(bundle.zone, FILE))
    if data is None or (os.path.exists(os.path.join(bundle.zone, 'labels.json')) and H.for_role(bundle, 'decorator', run)):
        return None
    try:
        doc, labels = LY.px_labels(data.decode('utf-8')), AL._read(os.path.join(bundle.zone, 'labels.json'))
        if labels:                                # what an editor removed since does not come back
            doc = byhand.keep({'units': 'px', 'removed': LY.px_labels(labels.decode('utf-8')).get('removed', [])}, doc)[0]
            doc.pop('removed', None)
        return json_text(doc)
    except BROKEN as e:                           # it helps, and stops no run
        logging.getLogger('mapgen').warning(f'{os.path.join(bundle.zone, FILE)}: not given to the decorator: {e}')
        return None
