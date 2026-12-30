"""What a map's run knows of the regeneration ticket that was claimed for it (SPEC 48). Our own code.

`mapgen q` keeps a claimed ticket in the work root, queue/<zone>-<id>.json: its number, the claim, and what changed on master, as the
ticket's texts have it. A run of that map

- starts from the files as they are on master (`begin`): a review loop of compose and the review. A new remark brings in its role
  first, and so does a shape of map.svg that a role has to take over;
- tells every role and the reviewer what was changed there, and that it stays (`lines`, `placed`).

**Changes to the finished map.** compose makes map.svg anew from the roles' files, so a shape that somebody moved in map.svg itself
would go. `begin` finds those shapes, and changed.svg in the sandbox shows them as they were left; the role that draws them takes
them over into its own file, and the reviewer checks it. A shape counts when the change on master altered it and compose, run on
the files as they are, would not draw it so. What compose alone changed (a new look) is thereby left out. The hand work in a layer's own group
for it needs none of this, since compose carries it over.

**A ticket opened by hand** (regen.py) names no files. Full work, or a reason without a kind: every role works, from the surveyor on,
since it may concern any of them, and each has the reason in its message. Review loop: compose, then the review. Neither a kind nor a
reason: as with any run of a finished map, first the earliest role whose inputs changed since it ran, else compose, then the review.
A map that was never drawn, or that `mapgen fresh` cleared, gets all roles anyway. A compose-only ticket has no run.

**An alternate whose original changed** gets the change with `mapgen patch <map> --update` (late.py), which `mapgen q next` runs before the
run, and the review looks at it. `begin` warns when the change is not in, and the roles' messages say which it is.
"""
import json
import os
import re
import subprocess
from typing import NamedTuple

from lxml import etree

from . import alternate as AL
from . import edge
from . import rendered as RD
from . import svgpatch as P
from . import svgread as SR
from .imgio import atomic_write, json_text

FOLDER = 'queue'                            # in the work root
PLACED = 'changed.svg'                      # in a sandbox
MOST = 40                                   # shapes named in a message; changed.svg has the rest
SVG = '{http://www.w3.org/2000/svg}'
SIDE = 2048                                 # px of a map
SAME = 0.03                                 # map units: Inkscape writes a number it did not change this near
NUMBER = re.compile(r'-?\d+(?:\.\d+)?')
MAKES = {'drawing.svg': 'cartographer', 'decor.svg': 'decorator', 'labels.json': 'decorator', 'trim.json': 'surveyor'}
# map.svg's layers with the roles' shapes, and whose they are where neither file has the id
LAYERS = {'terrain': 'cartographer', 'walls': 'cartographer', 'water': 'decorator', 'buildings': 'decorator', 'steps': 'decorator',
          'decorations': 'decorator', 'labels': 'decorator'}


class Shape(NamedTuple):
    tag: str
    attrs: dict                             # as svgpatch writes them
    text: str
    layer: str
    el: object
    unit: float                             # px of one unit of its file


# ---- the claimed ticket ---------------------------------------------------------------------------------------------

def path(key, repo='.'):
    from .bundle import work_root
    return os.path.join(work_root(repo), FOLDER, key.replace('/', '-') + '.json')


def load(key, repo='.'):
    """The claimed ticket of a map, or None."""
    try:
        with open(path(key, repo), encoding='utf-8') as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return None
    return doc if isinstance(doc, dict) and doc.get('issue') else None


def save(key, doc, repo='.'):
    os.makedirs(os.path.dirname(path(key, repo)), exist_ok=True)
    atomic_write(path(key, repo), json_text(doc))


def drop(key, repo='.'):
    if os.path.exists(path(key, repo)):
        os.remove(path(key, repo))


def number(bundle, gh=None):
    """The number of the claimed ticket that a run of the map has begun for, while it is open; else None. It asks GitHub only when
    there is one. A ticket that is closed is dropped; without an answer it counts as open."""
    from .mapqueue import GhError, GitHub
    doc = _begun(bundle)
    if not doc:
        return None
    try:
        if (gh or GitHub()).api('GET', f'issues/{doc["issue"]}').get('state') == 'closed':
            drop(bundle.map, bundle.repo)
            return None
    except (GhError, ValueError, AttributeError):
        pass
    return doc['issue']


def waits(bundle):
    """Whether a ticket was claimed for the map and no run has begun for it: `mapgen run` then begins one on a finished map."""
    doc = load(bundle.map, bundle.repo)
    return bool(doc) and not doc.get('begun') and not doc.get('composing')


# ---- what changed ---------------------------------------------------------------------------------------------------

def _git(repo, *args):
    p = subprocess.run(['git', '-C', repo, *args], capture_output=True, stdin=subprocess.DEVNULL)
    return p.stdout if not p.returncode else None


def shapes(svg):
    """{id: Shape} of an SVG's drawn elements (bytes), those of the addon's hidden shapes and the torn edge left out."""
    if not svg:
        return {}
    root = edge.off(etree.fromstring(svg, etree.XMLParser(huge_tree=True, resolve_entities=False, remove_comments=True)))
    box = [float(v) for v in NUMBER.findall(root.get('viewBox') or '')]
    unit, out = SIDE / box[2] if len(box) == 4 and box[2] else 1, {}

    def go(e, layer, moved):
        for c in e:
            if not isinstance(c.tag, str) or not c.tag.startswith(SVG) or c.tag == f'{SVG}defs':
                continue
            i, name = c.get('id') or '', c.tag[len(SVG):]
            if i.endswith(('.vec', '.art')):
                continue
            here = layer or i
            parts = [x for x in c.iterdescendants() if isinstance(x.tag, str) and x.tag.startswith(SVG)] if name == 'g' else []
            if name == 'g' and (not i or not parts or any(x.get('id') for x in parts)):
                go(c, here, moved + (c.get('transform') or ''))
            elif i:                               # compose draws some shapes as a group with the id, its parts without
                attrs = {k: P._value(k, v, False) for k, v in c.attrib.items() if not k.startswith('{') and k != 'id'}
                for n, x in enumerate(parts):
                    attrs |= {f'{n}.{x.tag[len(SVG):]}': ''} | {
                        f'{n}.{k}': P._value(k, v, False) for k, v in x.attrib.items() if not k.startswith('{')}
                if moved:
                    attrs['transform'] = moved + attrs.get('transform', '')
                out[i] = Shape(name, attrs, ' '.join(''.join(c.itertext()).split()), here, c, unit)
    go(root, '', '')
    return out


def _near(a, b):
    """Whether two values of an attribute are the same, to what a rewritten number may differ."""
    if a == b:
        return True
    x, y = NUMBER.findall(a), NUMBER.findall(b)
    return len(x) == len(y) and NUMBER.sub('0', a) == NUMBER.sub('0', b) and all(abs(float(p) - float(q)) <= SAME for p, q in zip(x, y))


def same(a, b):
    """Whether two Shapes (or None) are drawn alike."""
    if a is None or b is None:
        return a is b
    return a.tag == b.tag and a.text == b.text and a.attrs.keys() == b.attrs.keys() and all(_near(v, b.attrs[k]) for k, v in a.attrs.items())


def box_of(shape):
    """The px box of a shape without a transform, or None."""
    if any(k.endswith('transform') for k in shape.attrs):
        return None
    pts = [p for el in shape.el.iter() if isinstance(el.tag, str) for ring, _ in SR.element_rings(el) for p in ring]
    if not pts and shape.el.get('x') and shape.el.get('y'):
        pts = [(float(NUMBER.search(shape.el.get('x'))[0]), float(NUMBER.search(shape.el.get('y'))[0]))]
    if not pts:
        return None
    xs, ys = zip(*pts)
    return [round(v * shape.unit) for v in (min(xs), min(ys), max(xs), max(ys))]


def differ(old, new, of, owner, only=lambda i: True):
    """[entry] for the shapes that differ between two {id: Shape}: {id, how, of, role, box, cell}."""
    from .gone import cell_of
    out = []
    for i in dict.fromkeys([*new, *old]):
        a, b = old.get(i), new.get(i)
        if same(a, b) or not only(i):
            continue
        box = box_of(b or a)
        out.append({'id': i, 'how': 'new' if a is None else 'taken out' if b is None else 'changed', 'of': of, 'role': owner(i, b or a),
                    **({'box': box, 'cell': cell_of((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)} if box else {})})
    return out


def _labels(data):
    """{id: Shape} of a labels.json, so that `differ` can compare it."""
    try:
        doc = json.loads(data or b'{}')
    except ValueError:
        return {}
    labels = doc.get('labels', []) if isinstance(doc, dict) else doc
    return {x['id']: Shape('label', {k: json.dumps(v, sort_keys=True) for k, v in x.items() if k != 'id'}, '', '', etree.Element('label'), 1)
            for x in labels if isinstance(x, dict) and x.get('id')}


def _built(bundle, commit):
    """{file: its bytes} of an alternate, as its patch at a commit gives them."""
    data = _git(bundle.repo, 'cat-file', 'blob', f'{commit}:zones/{bundle.map}/{AL.PATCH}')
    if not data:
        return {}
    patch = AL.parse(data)
    return {n: AL._build(bundle, patch, n).encode('utf-8') for n in AL.FILES}


def composed(bundle):
    """map.svg as compose draws it from the files that are there, as bytes; the one in the folder is left as it was."""
    from . import compose
    p = os.path.join(bundle.zone, 'map.svg')
    kept = {}
    for name in ('map.svg', 'map.png', 'ornaments.json'):
        try:
            with open(os.path.join(bundle.zone, name), 'rb') as fh:
                kept[name] = fh.read()
        except FileNotFoundError:
            kept[name] = None
    try:
        if compose.build(bundle, bundle.repo) is None:
            return None
        with open(p, 'rb') as fh:
            return fh.read()
    finally:
        for name, data in kept.items():
            at = os.path.join(bundle.zone, name)
            if data is not None:
                atomic_write(at, data)
            elif os.path.exists(at):
                os.remove(at)


def found(bundle, changes, compose=composed):
    """([entry] of what changed by the ticket's `changes`, [the shapes of changed.svg as text, in px], [what could not be told])."""
    entries, drawn, lost = [], {}, []
    here = lambda name: _read(os.path.join(bundle.zone, name))
    ids = {}
    for name in AL.FILES:
        try:
            ids[name] = set(shapes(here(name)))
        except etree.XMLSyntaxError:              # said below, where the ticket names it; else by the role's own step
            ids[name] = set()

    def of_map(i, s):
        for name, role in (('drawing.svg', 'cartographer'), ('decor.svg', 'decorator')):
            if i in ids[name]:
                return role
        return LAYERS.get(s.layer.split('.')[0], 'cartographer')
    now = fresh = None
    for _, commit, files in changes:
        if _git(bundle.repo, 'cat-file', '-e', f'{commit}^{{commit}}') is None:
            lost.append(f'commit {commit[:10]} is not in this repository')
            continue
        at = lambda c, p: _git(bundle.repo, 'cat-file', 'blob', f'{c}:{p}')
        for p, original in files:
            if original:
                continue
            name = p.rsplit('/', 1)[-1]
            before, after = at(f'{commit}^', p), at(commit, p)
            try:
                if name in AL.FILES:
                    got, keep = differ(shapes(before), shapes(after), name, lambda i, s: MAKES[name]), {}
                elif name == 'labels.json':
                    got, keep = differ(_labels(before), _labels(after), name, lambda i, s: 'decorator'), {}
                elif name == AL.PATCH:
                    a, b, keep = _built(bundle, f'{commit}^'), _built(bundle, commit), {}
                    got = [e for n in AL.FILES for e in differ(shapes(a.get(n)), shapes(b.get(n)), n, lambda i, s: MAKES[n])]
                elif name == 'map.svg' and before and after:
                    if now is None:
                        now, fresh = shapes(here(name)), shapes(compose(bundle))
                    ours = lambda i: not same(now.get(i), fresh.get(i)) and any(
                        s.layer.split('.')[0] in LAYERS for s in (now.get(i), fresh.get(i)) if s)
                    got, keep = differ(shapes(before), shapes(after), name, of_map, ours), now
                    if any(s.layer == 'ornaments' and not same(shapes(before).get(i), s) and not same(s, fresh.get(i))
                           for i, s in now.items()):
                        lost.append('the title or the compass in map.svg: compose places them by title.json and compass.json, where '
                                    '"by_hand" keeps a change')
                else:
                    continue
            except (Exception, SystemExit) as e:      # a file nobody can read, say: the run goes on, and says so
                lost.append(f'{p} at {commit[:10]}: {type(e).__name__}: {" ".join(str(e).split())[:200]}')
                continue
            entries += got
            drawn.update({(e['of'], e['id']): keep[e['id']] for e in got if e['id'] in keep})
    entries = list({(e['of'], e['id']): e for e in entries}.values())      # the last word on each
    return entries, [_px(s, of, i) for (of, i), s in drawn.items()], lost


def _read(p):
    try:
        with open(p, 'rb') as fh:
            return fh.read()
    except FileNotFoundError:
        return None


def _px(shape, of, i):
    """A shape as text for changed.svg, in px."""
    said = etree.tostring(shape.el, with_tail=False, encoding='unicode')
    moved = shape.attrs.get('transform')
    held = shape.el.get('transform')
    group = (moved or '')[:-len(P._value('transform', held, False))] if held and moved else moved or ''
    how = ' '.join(x for x in (f'scale({shape.unit:g})' if shape.unit != 1 else '', group) if x)
    return f'<g data-of="{of}"' + (f' transform="{how}"' if how else '') + f'>{said}</g>'


def changed_svg(parts):
    return (f'<svg xmlns="{SVG[1:-1]}" width="{SIDE}" height="{SIDE}" viewBox="0 0 {SIDE} {SIDE}">\n'
            '<style>path,line,polyline,polygon,rect,circle,ellipse{stroke:#432206;stroke-width:1;fill-opacity:0.3}</style>\n'
            + '\n'.join(parts) + '\n</svg>\n')


# ---- the run --------------------------------------------------------------------------------------------------------

def first_step(entries):
    """The first step of the ticket's run for what changed on master: the earliest role that has a shape of map.svg to take over, else
    compose. A new remark brings in its role by itself (review.start)."""
    from .review import AGENTS, AFTER
    roles = {e['role'] for e in entries if e['of'] == 'map.svg'}
    return next((r for r in AGENTS if r in roles), AFTER[0])


def first_asked(bundle, asked):
    """The first step of a finished map's run for a ticket opened by hand: the surveyor for full work or a reason without a kind;
    compose when every request names less; else as in any run."""
    from .review import AGENTS, AFTER, role_done
    if _whole(asked):
        return AGENTS[0]
    if all(a.get('kind') for a in asked):
        return AFTER[0]
    return next((r for r in AGENTS if not role_done(bundle, r)), AFTER[0])


def _whole(asked):
    """Whether somebody asked for the work of all roles, by its kind or with a reason and no kind."""
    return any(a['why'] or a.get('kind') == 'full-regeneration' for a in asked)


def whole(bundle):
    """Whether a ticket waits for the map's next run that asks for the work of all roles. Not one whose run has begun: it stays claimed until
    GitHub has it closed, and later runs are not for it."""
    return waits(bundle) and _whole(load(bundle.map, bundle.repo).get('asked', []))


def begin(bundle, by, out, compose=composed):
    """At the start of a run, once its data is there: take the claimed ticket up, unless a run has begun for it already."""
    from . import review as R
    from . import session as SN
    doc = load(bundle.map, bundle.repo)
    if not doc or doc.get('begun') or doc.get('composing') or any(x.get('runs') for x in SN.load(bundle).get('roles', {}).values()):
        return
    AL.ready(bundle)
    rec, asked = R.record(bundle), doc.get('asked', [])
    done, fresh = bool(rec.get('loops')), any(a['fresh'] for a in asked)
    if fresh and not done:                        # nothing is left of the files that changed
        doc = {**doc, 'changes': []}
    entries, parts, lost = found(bundle, doc['changes'], compose)
    firsts = ([first_step(entries)] if doc['changes'] or not asked else []) + ([first_asked(bundle, asked)] if asked and done else [])
    first = min(firsts, key=(R.AGENTS + R.AFTER).index, default=R.AGENTS[0])
    if rec.get('loops') and R.active(rec) is None:            # else the roles run anyway
        R.start(bundle, by, f'regeneration ticket #{doc["issue"]}', first)
    lacks = False
    if _originals(doc):
        from . import late
        lacks = AL.is_one(bundle) and late.is_late(bundle)
    save(bundle.map, {**doc, 'done': done, 'lacks': lacks, 'begun': SN.now(), 'shapes': entries, 'drawn': parts, 'lost': lost}, bundle.repo)
    out.append(f'{bundle.map}: regeneration ticket #{doc["issue"]}: ' + (f'{len(entries)} changed shapes and labels to keep' if doc['changes'] or not asked
                                                                          else 'opened by hand') + f', first the {first}')
    if fresh and done:
        out.append(f'{bundle.map}: warning: the ticket asks for a drawing from nothing, but the map has its old one, and the run goes on from it: '
                   f'`mapgen fresh {bundle.map}` comes before the run')
    out += [f'{bundle.map}: warning: not kept by itself: {x}' for x in lost]
    out += [f'{bundle.map}: warning: changes of its original {of} are not in this map: `mapgen patch {bundle.map} --update` brings them in, before a run'
            for of in _originals(doc) if lacks]
    for _, _, files in doc['changes']:
        if any(p.endswith('/map.svg') for p, _ in files) and not any(e['of'] == 'map.svg' for e in entries):
            out.append(f'{bundle.map}: map.svg changed on master, but in no shape that a role draws and compose would lose')
            break


def _originals(doc):
    """The originals whose change a ticket names."""
    return sorted({of for _, _, files in doc['changes'] for _, of in files if of})


def _begun(bundle):
    doc = load(bundle.map, bundle.repo)
    return doc if doc and doc.get('begun') else None


def _asked_lines(doc, role):
    """What the round message says of what somebody asked for by hand. The reason is quoted: it is their text."""
    from .review import AGENTS
    asked = doc.get('asked', [])
    whys = list(dict.fromkeys(w for a in asked if (w := a['why'] or a.get('note'))))
    if not whys:
        return ['This run is for a regeneration ticket that was opened by hand, without a reason. No file changed for it.'
                + (' Go on from the files as they are.' if role in AGENTS else '')] if asked and doc.get('done') and not doc['changes'] else []
    return ['This run is for a regeneration ticket that was opened by hand, for this reason:', *(f'- {json.dumps(w, ensure_ascii=False)}' for w in whys),
            ((('Go on from the files as they are. ' if doc.get('done') else '') + 'Do what concerns your files, and leave the rest to the other roles.')
             if role in AGENTS else 'Check that the map has it.') + ' The editors\' feedback and the style guide rank before it.']


def lines(bundle, role):
    """What the round message says of the ticket: [] without one."""
    from .review import AGENTS
    doc = _begun(bundle)
    if not doc:
        return []
    files = sorted({p for _, _, files in doc['changes'] for p, of in files if not of})
    out = [f'This run is for a regeneration ticket: files of this map changed on master since its last run ({", ".join(files)}).'] if files else []
    out += [f'This run is for a regeneration ticket: the original of this map, {of}, changed on master. ' + (
        'This map does not have the change.' if doc.get('lacks') else 'What it changed in the drawing, decoration and names is in this map already, '
        'and stays, except where the game differs here.') for of in _originals(doc)]
    out += _asked_lines(doc, role)
    if not files:
        return out
    out.append('Those changes stay. Go on from the files as they are, and take none of the changes back.' if role in AGENTS else
               'Those changes are wanted. They are no finding by themselves; that one of them got lost in this run is.')
    mine = [e for e in doc.get('shapes', []) if role not in AGENTS or e['role'] == role]
    own = [e for e in mine if e['of'] in MAKES]
    over = [e for e in mine if e['of'] == 'map.svg']
    told = lambda es: [f'- {e["how"]}: {e["id"]}' + (f' ({e["cell"]}, px {" ".join(map(str, e["box"]))})' if e.get('box') else '')
                       + (f', of the {e["role"]}' if role not in AGENTS else '') for e in es[:MOST]] \
        + ([f'- and {len(es) - MOST} more' + (f', in {PLACED}' if es is not own else '')] if len(es) > MOST else [])
    if own:
        out += ['Changed in the files you start from; keep them so:' if role in AGENTS else 'Changed in the roles\' files:', *told(own)]
    if over:
        out += [f'Changed in the finished map itself. It is composed anew from {"your files" if role in AGENTS else "the roles\' files"}, so '
                + ('these changes are lost unless you take them over into out/. ' if role in AGENTS else 'check that each of them is on the map. ')
                + f'{PLACED} shows the shapes as they were left, in px, with their ids:', *told(over)]
    return out


def placed(bundle):
    """changed.svg for a sandbox, or None."""
    doc = _begun(bundle)
    return changed_svg(doc['drawn']) if doc and doc.get('drawn') else None
