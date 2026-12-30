"""What an editor edited or removed on a map, and how the agents' tools keep it (SPEC 50). Our own code.

`mg edit` marks what an editor made or changed: `"by_hand": true` on an entry of labels.json, `data-by-hand="1"` on a shape of decor.svg.
What an editor removed stays in the file: a label in `removed`, beside `labels`, a shape where it was, with `data-by-hand="removed"` and
`display="none"`. compose draws neither. The glow of all of a kind on the map is in `glow`, beside `labels` (glow.py).

The files in zones/ are the ones that count. `keep` brings a labels.json that somebody else wrote back to them, `keep_decor` a decor.svg.
`left` is what stays of a map that starts from nothing. An alternate starts from its original's names without the marks (`unmarked`): nobody
worked on them there. No mark counts that the old file does not have: an agent that copies an entry copies its mark.
"""
import copy
import json

from lxml import etree

from . import glow as G
from . import layout as LY
from .imgio import json_text

MARK, REMOVED = 'by_hand', LY.REMOVED       # an entry's mark, and the list of labels.json that has the removed ones
SHAPE = LY.BY_HAND                          # a shape's mark: "1", or REMOVED


# ---- labels.json ------------------------------------------------------------------------------------------------------------

def _labels(doc):
    return doc.get('labels', []) if isinstance(doc, dict) else doc


def _gone(doc):
    return doc.get(REMOVED, []) if isinstance(doc, dict) else []


def words(label):
    """What a label says, for comparing: letters and spaces normalized; '' for a text that only mapgen resolves."""
    text = (label.get('label') or {}).get('text')
    text = text.get('en') if isinstance(text, dict) else text
    return ' '.join(text.split()).casefold() if isinstance(text, str) else ''


def unmarked(labels):
    """The labels without the mark."""
    return [{k: v for k, v in x.items() if k != MARK} for x in labels]


def keep(old, new):
    """(the labels.json `new`, parsed, with all that an editor did in `old`, [what was put back, a line each]). An entry by hand stands as it
    was. A removed one stays removed: its id, and a new label that says the same, unless one in `old` says it too. The exits are known by
    their ids alone: two of them may lead to the same place. The `glow` of the kinds is an editor's alone."""
    units = [doc.get('units') if isinstance(doc, dict) else None for doc in (old, new)]
    if 'px' in units and units[0] != units[1]:    # an older file in map units
        old, new = (LY.px_labels(json.dumps(doc)) for doc in (old, new))
    gone = {x.get('id') for x in _gone(old)}
    mine = {x['id']: (n, x) for n, x in enumerate(_labels(old)) if x.get(MARK) and x['id'] not in gone}
    had, said_before = {x.get('id') for x in _labels(old)}, {words(x) for x in _labels(old)}
    gone_words = {words(x) for x in _gone(old)} - said_before - {''}
    out, said, seen = [], [], set()
    for x in _labels(new):
        i = x.get('id')
        if i in gone or i not in had and x.get('type') != 'exit' and words(x) in gone_words:
            said.append(f'`{i}` ({words(x) or "no text"}): an editor removed this label, so it stays out')
        elif i not in mine:
            out += unmarked([x])
        elif i not in seen:
            seen.add(i)
            out.append(mine[i][1])
            if {**x, MARK: True} != mine[i][1]:
                said.append(f'`{i}`: an editor placed this label, so it stands again as it was')
    for i, (n, x) in mine.items():
        if i not in seen:
            out.insert(n, x)
            said.append(f'`{i}`: an editor placed this label, so it is back')
    doc = {k: v for k, v in new.items() if k not in (REMOVED, G.KEY)} if isinstance(new, dict) else {}
    kinds = {G.KEY: old[G.KEY]} if isinstance(old, dict) and old.get(G.KEY) else {}
    if kinds and (not isinstance(new, dict) or new.get(G.KEY) != old[G.KEY]):
        said.append(f'the glow of {", ".join(old[G.KEY])}: an editor set it, so it stands again as it was')
    return {**doc, 'labels': out, **({REMOVED: _gone(old)} if _gone(old) else {}), **kinds}, said


# ---- decor.svg --------------------------------------------------------------------------------------------------------------

def _root(text):
    return etree.fromstring(text.encode('utf-8') if isinstance(text, str) else text, etree.XMLParser(resolve_entities=False, no_network=True, huge_tree=True))


def _marked(root):
    """The outermost elements of an SVG with the mark."""
    every = [e for e in root.iter() if isinstance(e.tag, str) and e.get(SHAPE)]
    return [e for e in every if not any(a.get(SHAPE) for a in e.iterancestors())]


def _same(a, b):
    plain = [copy.deepcopy(e) for e in (a, b)]
    for e in plain:
        e.tail = None
    return etree.tostring(plain[0], method='c14n') == etree.tostring(plain[1], method='c14n')


def _text(root):
    return etree.tostring(root, encoding='unicode') + '\n'


def _place(e, dest):
    """((the one before, the one after) a shape in its group, of those that the group `dest` of the other file has too, None for none;
    whether it stands in `dest` beside one of the two already)."""
    ids = [x.get('id') for x in dest if isinstance(x.tag, str)]
    olds = [x.get('id') for x in e.getparent() if isinstance(x.tag, str)]
    both, name = set(ids) & set(olds) - {None}, e.get('id')

    def beside(row):
        row = [i for i in row if i in both or i == name]
        n = row.index(name)
        return row[n - 1] if n else None, row[n + 1] if n + 1 < len(row) else None
    want = beside(olds)
    return want, name in ids and any(a == b for a, b in zip(beside(ids), want))


def keep_decor(old, new):
    """The same for the text of a decor.svg: (the text, [lines]). A shape stands again in its area, beside the neighbours that it had."""
    if SHAPE not in old and SHAPE not in new:
        return new, []
    was, root = _root(old), _root(new)
    if LY.is_px(root) and not LY.is_px(was):
        was = _root(LY.to_px(old, 'decor', ''))
    mine, said = {e.get('id'): e for e in _marked(was) if e.get('id')}, []
    at = {e.get('id'): e for e in root.iter() if isinstance(e.tag, str) and e.get('id')}
    for i, e in mine.items():
        here, twin, group = at.get(i), copy.deepcopy(e), e.getparent()
        dest = at.get(group.get('id'))
        if dest is None:                          # its area went too
            dest = at[group.get('id')] = etree.SubElement(root, group.tag, dict(group.attrib))
        (before, after), well = _place(e, dest)
        if well and _same(here, e):
            continue
        if well:
            twin.tail = here.tail
            here.getparent().replace(here, twin)
        else:
            if here is not None:
                here.getparent().remove(here)
            if before is not None:
                at[before].addnext(twin)
            elif after is not None:
                at[after].addprevious(twin)
            else:
                dest.insert(0, twin)
            twin.tail = e.tail
        at[i] = twin
        said.append(f'`{i}`: an editor ' + ('removed this shape, so it stays out' if e.get(SHAPE) == REMOVED else 'made this shape, so it stands again as it was'))
    others = [e for e in root.iter() if isinstance(e.tag, str) and e.get(SHAPE) and not any(a.get('id') in mine for a in (e, *e.iterancestors()))]
    for e in others:
        del e.attrib[SHAPE]
    return (_text(root), said) if said or others else (new, [])


# ---- the files --------------------------------------------------------------------------------------------------------------

def put_back(name, old, new):
    """`keep` or `keep_decor` for a file of a role by its name: (the bytes to write, [lines]). `old` and `new`: bytes; without an old file, or
    for another one, and where one of them cannot be read (whoever reads it next says so), `new` as it is."""
    if old is None or name not in ('labels.json', 'decor.svg'):
        return new, []
    try:
        if name == 'decor.svg':
            text = new.decode('utf-8')
            got, said = keep_decor(old.decode('utf-8'), text)
            return new if got == text else got.encode('utf-8'), said
        doc = json.loads(new)
        got, said = keep(json.loads(old), doc)
        as_it_is = got == doc or not isinstance(doc, dict) and got['labels'] == doc
        return new if as_it_is else json_text(got).encode('utf-8'), said
    except (ValueError, KeyError, TypeError, AttributeError, etree.LxmlError):
        return new, []


def left(name, data):
    """The bytes that stay of a map's labels.json or decor.svg when it starts from nothing (`mapgen fresh`): what an editor did in it, or None."""
    try:
        if name == 'labels.json':
            doc = json.loads(data)
            mine = [x for x in _labels(doc) if x.get(MARK)]
            return json_text({**doc, 'labels': mine}).encode('utf-8') if mine or _gone(doc) or isinstance(doc, dict) and doc.get(G.KEY) else None
        root = _root(data)
        mine = _marked(root)
        if name != 'decor.svg' or not mine:
            return None
        stay = {a for e in mine for a in (*e.iter(), *e.iterancestors())}
        for g in [g for g in root if LY.local(g) == 'g']:
            for e in [e for e in g.iter() if e not in stay and e.getparent() is not None]:
                e.getparent().remove(e)
        return _text(root).encode('utf-8')
    except (ValueError, KeyError, TypeError, AttributeError, etree.LxmlError):
        return None
