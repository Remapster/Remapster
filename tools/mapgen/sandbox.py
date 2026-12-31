"""The agents' sandboxes (SPEC.md 9.1, 9.2, 19, 21): `agent-in` fills a role's folder with exactly the files the agent
may see, `agent-out` takes its outputs into zones/ (the surveyor's once its cover check passes), and `verify` is criterion L11 (the agent never
saw the art). Each role (ROLES, SPEC 18) has its folder in the map's run folder,
<work root>/runs/<zone>/<id>/ (bundle.work_root): the surveyor survey-in/, the
cartographer agent-in/, the decorator decor-in/.

Every sandbox holds:
- skill/: the role's skill, the files of .claude/skills/remapster-<role>/ (SPEC 21), copies pinned by their git blob,
  which must equal the committed version;
- style-guide/: the style guide (.claude/skills/remapster-style-guide/), pinned likewise: the role's pages (all for a
  reviewer) and that of the map's type, for a battlefield also that of its look, each with its picture sheet (zonefile.guides, by frame.json);
- the role's feedback (<role>.feedback.json, SPEC 18), copied from zones/, so the editors can edit it while the sandbox stands;
- frame.json without the check settings (`params.art_style`, `params.client_style`); for the drawing roles in px;
- the game map (gamemap.webp and its sidecar, from the map's cache folder);
- svgq.py, with svgreach.py (its reach, doors and diff --cells), svglabels.py and svgtraced.py (its commands in their
  own files) from tools/mapgen/agent/ (the SVGs by element, SPEC 28), pinned like the skill.

The surveyor's also holds its previous trim.json, if any. The cartographer and the decorator build their SVGs on one
canvas of 2048 x 2048 px, so every position in their sandboxes is in px (SPEC 25): the copies of the data here are
converted from map units, and so is a drawing from before that. Their sandboxes also hold:
- ximap.py (the viewer, SPEC 26), measure.py and svgedit.py (svgq's path editing) from tools/mapgen/agent/, style/
  (assets/stencils/), pinned like the skill,
  tokens.css with the px classes only, and stencils.json, each stencil's size and anchor, and `live` for a ship; for the decorator and the reviewer stencil-gallery-*.png, the common ones with their ids;
- exits.json (the ornament file's entries whose rule starts with `exit.`: no manual entries, no overrides, no agent
  labels; each anchor in px) and brief.md, which agent-in regenerates in the run folder;
- features.geojson (RID boxes and markers) and the texture and height map of each extracted layer
  (the replay of trim.json in the map's cache folder, Bundle.extract, SPEC 16; a map with no extraction gets the level
  maps of SPEC 7 instead), with sidecars. Not edges.geojson or extract/floor.geojson: the checks' reference only (SPEC 9.1, 18);
- rooms.geojson: each room's baked floor, the `interior` features of walkable.geojson and nothing else of it (no street
  floor), in px (SPEC 22.8), for `svgq room`, `leaders` and `labels --full`;
- walkable.geojson (every role's, the surveyor's too): the walkable floor of each level and the rooms' floors, its
  `walkable` and `interior` features only (in px for the roles in px), and walkable.floor-L<k>.png, a picture of each
  level's floor on the 2048 px grid: inputs, to tell walkways from decoration and scenery; no check reads them;
  barriers.geojson, the rock faces and thin walls that floor runs across, red in those pictures (SPEC 52);
- stops.geojson, in px, and stops.png, a picture of it over the floor (SPEC 53), for a map whose setup made it: where
  something unseen stops people and where they can drop. An input too: no check reads it;
- reachable.geojson, in px, the part of the walkable floor that people reach (SPEC 54), when there. It colours the floor in stops.png;
- gallery/: the wall-simplification examples of assets/examples/gallery (pinned like the style files) and their
  texture-map triples from <work root>/cache/gallery, leaving out every spot from the zone being drawn, its caption in
  gallery.json too (SPEC 9.5);
- the cartographer: its previous drawing.svg, or the prepared file to start from (layout.prepared: the canvas, the
  styles and an empty group per room; nothing drawn), and walls.svg, the wall lines traced from each layer's trimmed
  geometry (extract/walls.svg, SPEC 30), when the replay has one;
- the reviewer: walls.svg too, the composed map (map.svg without hand work, and roles.svg), and where origin/master
  has a generated map of this map, what that one had and this one has nothing near (gone.md and two pictures, gone.py);
- on an alternate: original.json, what svgq's checks and `measure.py drops` say of its approved original (ofchecks.py, SPEC 46);
- the decorator: the approved drawing.svg (its input, never its output), the water seen from
  above (extract/water.webp, SPEC 23) when there is any, and its previous decor.svg and labels.json, or prepared ones
  (the canvas with the drawing's areas, no labels).

Every sandbox also holds wrappers that work from any folder (SPEC 29): `mg` (mapgen), `mgpy` (Python with every
package mapgen uses, for scratch scripts) and, beside a ximap.py, `xi` (ximap), on Windows with `.cmd` twins.

history.json, when there is any: what earlier sessions of the role did on the map (history.py, SPEC 34). mapgen-artifacts/, when
there is any: the scripts and data files the role made in an earlier run, for it to read or not; no input, and not in
MANIFEST.txt (artifacts.py).

A sandbox lasts the whole run (tooling plan B.2). agent-in makes it on the role's first run and refreshes it on every
later one (`build`): only the placed files that changed are rewritten, each old copy kept in previous/r<k>/ (k the
round of the role's last run, from 0; previous/before/ for a sandbox from before run.json) and previous/<name> (the last run's copy, for
`svgq diff`); out/, scratch/, views/, preview/ and the role's report stay. MANIFEST.txt and run.json's new run are
written only once the refreshed sandbox passes `verify`: a refused refresh, run again, finds the same changes. "Changed"
is against the last run that ended (agent-out, or the review taken), so a second refresh before that, after an editor's
edit say, still reports everything since (session.base_run). A placed file the agent changed itself is saved in
previous/r<k>/yours/ before it is put back, and START.md names it. START.md
holds the round message (session.py). After a surveyor rerun the cartographer's refresh gives the drawing's traced
ids the new trace's names (`remap_traced`).

The editors' edits win. run.json keeps the git blob each output had in zones/ at the refresh, and the one agent-out took
(session.baseline). An output that differs from it at the next refresh was changed by an editor: it replaces out/'s copy,
once, and the agent's goes to previous/r<k>/out/. An output that differs from it at agent-out was changed while the
agent worked: nothing is copied, and the message names both files. One an editor deleted there goes from out/ too. A
sandbox with no such record takes zones/.

Every placed file is a read-only copy (the wrappers read and run), never a hardlink: a mode set here reaches no other
sandbox and no original. Only the texture pictures, the largest files of a run, are one file for all roles where the disk
can link (`_share`): read-only in each, and never the one in the cache. out/, scratch/, views/, preview/ and previous/ are the agent's;
out/ starts with a writable copy of each output the role starts from (`# seeded:` in MANIFEST.txt), which the agent
edits in place. MANIFEST.txt names the role and lists each placed file with its hash; `verify` rechecks the hashes
and the pins, looks for art files and greps every generated text file for the art's traces. Tracing is allowed
(SPEC 22).

Besides its main outputs a role leaves, in out/ (tooling plan C.3):
- replies.json, its answers to the findings open for it, [{id, reply, text, changed}]: agent-out appends each to the
  finding's history in the map's findings.json (findings.add_replies). What was not taken or not answered is in its next
  round message. The next refresh moves a file that was taken to previous/, so no answer is given twice;
- handoff.json, what it hands on to the later roles, the reviewer and the editor, [{id, for, text, applies_to}]: it
  replaces the one in its status file (notes.record_run), and the brief and round.json give it to those it is for;
- report.md, its report, which agent-out checks in as reports/<role>.md.
A sandbox made anew starts with the last two from the map's last run.
Roles never write feedback files: those are the editors' (SPEC 21).
"""
import contextlib
import filecmp
import glob
import hashlib
import json
import logging
import math
import os
import re
import shutil
import stat
import subprocess
import time
from dataclasses import dataclass, field

from . import alternate as AL
from . import artifacts as AF
from . import history as H
from . import layout as LY
from . import osys
from . import sandgit as SG
from . import svgpatch
from . import zonefile
from .imgio import atomic_write, json_text

log = logging.getLogger(__name__)

SKILLS = '.claude/skills'
PREVIOUS = 'previous'                       # old copies of the inputs: previous/r<k>/ per round, previous/<name> the last
WRITABLE = ('out', 'scratch', 'views', 'preview', PREVIOUS)
OWN = (*WRITABLE, AF.FOLDER)                # what no check looks into: also the role's files of an earlier run (artifacts.py)
START = 'START.md'                          # the round message, placed (session.start_md)
# The checks' files at a sandbox's root before 2026-12-19: a refresh clears them
LEGACY = tuple(f'{c}{x}' for c in ('drawcheck', 'decorcheck') for x in ('.json', '.md', '-details.md', '.log')) + \
    ('preview.log',)
STENCILS = 'assets/stencils'
STENCIL_GALLERY = [f'assets/style/stencil-gallery-{i}.png' for i in (1, 2)]     # the common ones, with id and use
NO_STENCILS = ('door', 'stairs', 'ladder')     # not among a role's stencils: no door symbols, and stairs are lines (F-08)
SVGEDIT = ('svgedit.py', 'tools/mapgen/agent/svgedit.py')   # svgq's path editing: not the surveyor's, who draws no SVG
SVGQ = [('svgq.py', 'tools/mapgen/agent/svgq.py'),      # every role's: the SVGs by element (SPEC 28), and the
        ('svgreach.py', 'tools/mapgen/agent/svgreach.py')]  # module of its reach, doors and diff --cells
SVGQ_PARTS = [('svglabels.py', 'tools/mapgen/agent/svglabels.py'),   # svgq's commands in their own files, beside it
              ('svgtraced.py', 'tools/mapgen/agent/svgtraced.py'), ('svgbanner.py', 'tools/mapgen/agent/svgbanner.py')]
COMMON_DOCS = [('ximap.py', 'tools/mapgen/agent/ximap.py'), ('measure.py', 'tools/mapgen/agent/measure.py'), *SVGQ,
               *SVGQ_PARTS, SVGEDIT]
TERMS = ('terms.md', '.claude/skills/remapster-terminology/roles.md')    # every role's: the words mapgen uses
TOKENS, TOKENS_CSS = 'assets/style/tokens.json', 'assets/style/tokens.css'
WITHHELD = ('edges.geojson', 'floor.geojson')     # the checks' reference: never in a sandbox
WALKABLE = 'walkable.geojson'               # the walkable floor by level and the rooms: every role's input (Akaden)
BARRIERS = 'barriers.geojson'                # beside it: the rock faces and walls its floor runs across (barriers.py)
WALK_KINDS = ('walkable', 'interior')       # of its features: not the floor nobody walks, the edges or the water
STOPS = 'stops.geojson'                     # the unseen walls and the drops (SPEC 53)
REACHABLE = 'reachable.geojson'             # the part of the floor that people reach (SPEC 54)
ROOMS = 'rooms.geojson'                     # the rooms' floors from walkable.geojson, no street floor (SPEC 22.8)
GALLERY = 'assets/examples/gallery'
SHARED = 'texturemap.'                      # the placed files that the sandboxes of a run have as one file (`_share`)
IMAGES = ('heightmap.', 'texturemap.', 'gamemap.')
CHECK_PARAMS = ('art_style', 'client_style')
FINDINGS = 'findings.json'                  # the map's findings, placed
REPLIES = 'replies.json'                    # in out/: a role's answers to its findings (findings.add_replies)
HANDOFF = 'handoff.json'                    # in out/: what a role hands on (notes.record_run)
REPORT = 'report.md'                         # in out/: what a role writes for people, checked in as reports/<role>.md
WRAPPERS = {'mg': 'mapgen from any folder, through the repository\'s mg',
            'mgpy': 'Python with every package mapgen uses, from any folder',
            'xi': 'this sandbox\'s ximap, from any folder'}

# What each role reads from the map's folder in zones/ (SPEC 21): its approval records these files' git blobs, and the
# role is stale when one changes. The data stages' committed outputs, and the surveyor's: trim.json stands for its
# replay (the extracted layers, the floor nobody walks, the water), rebuilt from it in the map's cache folder.
DATA = ('frame.json', 'walkable.geojson', 'edges.geojson', 'features.geojson')
SURVEYED = ('trim.json',)


@dataclass(frozen=True)
class Role:
    """A role (SPEC 18, 21): its sandbox folder in the map's run folder, its check at agent-out (the
    surveyor's cover; None for the others, whose outputs agent-out takes once `verify` passes), the outputs agent-out
    copies from out/ to zones/, `made` (the zones/ files an
    approval of the role records: its outputs and what agent-out builds from them), `reads` (the zones/ files whose
    blobs its approval records as inputs), and `inputs` (files it needs from zones/)."""
    name: str
    folder: str
    check: str
    outputs: tuple
    made: tuple
    reads: tuple
    inputs: tuple = ()
    draws: bool = True

    @property
    def skill(self):
        return f'{SKILLS}/remapster-{self.name}'

    @property
    def notes(self):
        return f'{self.name}.feedback.json'

    def docs(self, repo='.'):
        """[(rel in the sandbox, repo path)]: the pinned documents."""
        root = os.path.join(repo, self.skill)
        skill = [(f'skill/{n}', f'{self.skill}/{n}') for n in sorted(os.listdir(root))
                 if os.path.isfile(os.path.join(root, n))]
        if self.name == REVIEWER:                 # the viewer, the style, and the guides of the roles it reviews
            guides = [(f'guides/{r}/{n}', f'{SKILLS}/remapster-{r}/{n}') for r in MAKERS
                     for n in sorted(os.listdir(os.path.join(repo, SKILLS, f'remapster-{r}')))
                     if n.endswith('.md')]
            return skill + [TERMS] + COMMON_DOCS + guides     # measure.py too: heights by command, not by hand (plan F.2 #18)
        return skill + [TERMS] + (COMMON_DOCS if self.draws else [*SVGQ, *SVGQ_PARTS])

    @property
    def in_px(self):
        """Whether the sandbox is in px of the 2048 px map (SPEC 25): the drawing roles' and the reviewer's."""
        return self.draws or self.name == REVIEWER


ROLES = {'surveyor': Role('surveyor', 'survey-in', 'cover', ('trim.json',), SURVEYED,
                          ('surveyor.feedback.json', 'frame.json', 'walkable.geojson', 'features.geojson'), draws=False),
         'cartographer': Role('cartographer', 'agent-in', None, ('drawing.svg',), ('drawing.svg',),
                              ('cartographer.feedback.json',) + DATA + SURVEYED),
         'decorator': Role('decorator', 'decor-in', None, ('decor.svg', 'labels.json'),
                           ('decor.svg', 'labels.json'), ('decorator.feedback.json', 'drawing.svg') + DATA + SURVEYED,
                           inputs=('drawing.svg',))}
REVIEWER = 'reviewer'
MAKERS = ('surveyor', 'cartographer', 'decorator')
# The reviewer (SPEC 27): what it may see of the map's folder, besides the brief, the pictures and the game map.
REVIEW_NOTES = tuple(f'{r}.feedback.json' for r in MAKERS + (REVIEWER,))
REVIEW_FILES = ('map.svg', 'drawing.svg', 'decor.svg', 'labels.json')
REVIEWED = ('drawing.svg', 'decor.svg', 'labels.json')    # kept in previous/ when the reviewer's sandbox is refilled
ROLES[REVIEWER] = Role(REVIEWER, 'review-in', None, ('review-delta.json',), (),
                       REVIEW_NOTES + REVIEW_FILES + DATA + SURVEYED, inputs=REVIEW_FILES, draws=False)
ORDER = tuple(ROLES)
# The zone reviewer (zonereview.py) works on a zone, not on a map: it is in no map's order.
ZONE_REVIEWER = 'zone-reviewer'
ROLES[ZONE_REVIEWER] = Role(ZONE_REVIEWER, 'review-in', None, ('review-delta.json',), (), (), draws=False)
# What a sandbox may not hold: the paths and files of the hand-drawn maps, and the word itself. An editor's name is no
# trace (Spalose gives remarks and runs mapgen from a folder of that name).
TRACES = re.compile(r'mapgen\.agent|img/maps|assets/examples|remapster2/routes|art\.png|(?<![a-z0-9_])art(?![a-z0-9_])', re.I)
# The contents of a data: URI, such as a mask in map.svg: letters of a picture's code are no trace, though they can spell one.
EMBEDDED = re.compile(r'(\bdata:[\w.+-]+/[\w.+-]+(?:;(?!base64,)[\w.+=-]+)*)(?:(;base64),(?:[A-Za-z0-9+/=]|&#(?:1[03]|x0?[ad]);)*|,[^\s"\'()<>]*)', re.I)
TEXT = ('.md', '.json', '.geojson', '.txt', '.svg')
# The folders of the hand-drawn maps (addons/remapster/img/maps: refs.ART_DIR), of their crops and of the addon's
# hand-drawn routes (addons/remapster2/routes), wherever they stand
DRAWN = ('img/maps', 'assets/examples', 'remapster2/routes')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()[:16]


def sha_of(data):
    return hashlib.sha256(data).hexdigest()[:16]


def git_blob(path):
    """The git blob id of a file as git stores it (`git hash-object`): a text file's CRLF line ends count as LF, as a
    Windows checkout with core.autocrlf writes them, so a pin or an approval holds on every platform."""
    with open(path, 'rb') as fh:
        return blob_of(fh.read())


def blob_of(data):
    """git_blob of a file's bytes."""
    if b'\0' not in data[:8000]:
        data = data.replace(b'\r\n', b'\n')
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def committed_blob(path):
    """The blob id of the file at HEAD in the repository that holds it, or None."""
    real = os.path.realpath(path)
    try:
        top = subprocess.run(['git', '-C', os.path.dirname(real), 'rev-parse', '--show-toplevel'],
                             capture_output=True, text=True, encoding='utf-8', check=True).stdout.strip()
        rel = os.path.relpath(real, top).replace(os.sep, '/')
        return subprocess.run(['git', '-C', top, 'rev-parse', f'HEAD:{rel}'], capture_output=True, text=True,
                              encoding='utf-8', check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def folder_of(bundle, role='cartographer'):
    return os.path.join(bundle.root, ROLES[role].folder)


def role_of(folder):
    """The role whose sandbox this is, from MANIFEST.txt's `# role:` line."""
    p = os.path.join(folder, 'MANIFEST.txt')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as fh:
            for line in fh:
                if line.startswith('# role: '):
                    return ROLES[line.split()[2]]
    return ROLES['cartographer']


def _unlock(folder, skip=()):
    """Make a sandbox writable again so its files can be replaced or removed (Windows refuses to delete a read-only
    file), leaving out the top folders in `skip` (a refresh: the agent's own, whose modes are its business). Links are
    not followed, and a file with a second hardlink (`_share`, or a sandbox from before 2026-12-19) keeps its mode: the
    other name is another role's or an original."""
    for d, dirs, files in os.walk(folder):
        os.chmod(d, 0o755)
        if d == folder:
            dirs[:] = [n for n in dirs if n not in skip]
        for name in files:
            p = os.path.join(d, name)
            if not os.path.islink(p) and os.stat(p).st_nlink == 1:
                os.chmod(p, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def exits_doc(bundle, repo='.'):
    """The exit ornaments only (rule `exit.*`) from the map's ornament file, or its bundle copy."""
    from .features import ornaments_path
    path = ornaments_path(bundle, repo)
    if os.path.exists(path):
        with open(path, encoding='utf-8') as fh:
            doc = json.load(fh)
    elif bundle.exists('ornaments.json'):
        doc = bundle.read_json('ornaments.json')
    else:
        doc = {'generated': []}
    keep = [o for o in doc.get('generated', []) if str(o.get('source', {}).get('rule', '')).startswith('exit.')]
    from .mapnumbers import with_lines
    from .signs import names
    called = names(bundle)                        # in px, as signs.json has them
    return {'about': 'the exit labels compose draws on this map: the anchor, the text, its second line and the arrow',
            'zone': doc.get('zone'), 'map': doc.get('map'), 'exits': with_lines(bundle.map, keep, repo), **({'names': called} if called else {})}


def _px_frame(frame):
    """frame.json for a drawing role: the canvas and px per yalm instead of the game map's record."""
    out = {k: frame[k] for k in ('map', 'zone', 'remapster_map', 'map_id', 'type', 'look', 'params') if k in frame}
    return {**out, 'units': 'px', 'size': LY.SIZE, 'px_per_yalm': round(frame['s'] * LY.PX, 6)}


def _px_exits(doc, frame, repo='.'):
    """exits_doc in px, each anchor as its place on the map, and each zone name as its text (compose's name), so svgq
    and the agents read exit labels like any other."""
    from .compose import zone_namer
    from .draw import resolve_text
    from .frame import project
    name = zone_namer(repo)
    exits = []
    for o in doc['exits']:
        o = json.loads(json.dumps(o))
        w = (o.get('anchor') or {}).get('world')
        if w:
            o['anchor'] = {'map': [round(float(v), 2) for v in project(frame, w['x'], w['y'])]}
        lb = o.get('label') or {}
        for k in ('text', 'sub', 'pre'):
            if isinstance(lb.get(k), dict) and lb[k].get('key') == 'zone.name':
                lb[k] = resolve_text(lb[k], name)
        exits.append(o)
    return {**doc, 'units': 'px', 'exits': LY.labels_scaled(exits, LY.PX)}


def rooms_doc(doc):
    """rooms.geojson (SPEC 22.8): the rooms' floors of walkable.geojson, its `interior` features only, in px."""
    return LY.px_geojson({**doc, 'features': [f for f in doc['features']
                                              if (f.get('properties') or {}).get('kind') == 'interior']})


def walkable_doc(doc, px=True):
    """walkable.geojson as a sandbox holds it: the walkable floor of each level and the rooms' floors (kinds
    `walkable` and `interior`), in px for the roles in px. Only the data's floor: nothing of an old map or the art."""
    out = {**doc, 'features': [f for f in doc['features'] if (f.get('properties') or {}).get('kind') in WALK_KINDS]}
    return LY.px_geojson(out) if px else out


WALK_RGB = {0: (60, 170, 70), 1: (230, 140, 30), 2: (150, 70, 200), 3: (200, 60, 90)}   # the levels' floor
ROOM_RGB = (60, 110, 230)


def walkable_pictures(doc, barriers=()):
    """{level: RGB picture (PIL) of 2048 px}: one per level of walkable.geojson (map units), that level's floor
    filled in its colour and its rooms in blue over the other levels' floor in grey, with the cell grid. `barriers`: the features of
    barriers.geojson (map units), red."""
    from PIL import Image, ImageDraw
    from shapely.geometry import shape
    feats = [(f['properties'], shape(f['geometry'])) for f in doc['features']
             if (f.get('properties') or {}).get('kind') in WALK_KINDS and f.get('geometry')]
    levels = sorted({int(p.get('level') or 0) for p, _ in feats})
    s = LY.PX

    def rings(g):
        for poly in getattr(g, 'geoms', [g]):
            if poly.geom_type == 'Polygon':
                yield [(x * s, y * s) for x, y in poly.exterior.coords], [
                    [(x * s, y * s) for x, y in r.coords] for r in poly.interiors]

    out = {}
    for lv in levels:
        im = Image.new('RGB', (2048, 2048), (255, 255, 255))
        dr = ImageDraw.Draw(im)
        order = sorted(feats, key=lambda pg: (int(pg[0].get('level') or 0) == lv, pg[0].get('kind') == 'interior'))
        for p, g in order:
            mine = int(p.get('level') or 0) == lv
            rgb = (ROOM_RGB if p.get('kind') == 'interior' else WALK_RGB.get(lv, (120, 120, 120))) if mine \
                else (215, 215, 215)
            for ext, holes in rings(g):               # through a mask: a hole shows what lies under it
                x0, y0 = int(min(x for x, _ in ext)), int(min(y for _, y in ext))
                x1, y1 = int(max(x for x, _ in ext)) + 2, int(max(y for _, y in ext)) + 2
                mask = Image.new('L', (x1 - x0, y1 - y0), 0)
                md = ImageDraw.Draw(mask)
                md.polygon([(x - x0, y - y0) for x, y in ext], fill=255)
                for h in holes:
                    md.polygon([(x - x0, y - y0) for x, y in h], fill=0)
                im.paste(rgb, (x0, y0), mask)
                edge = tuple(int(c * 0.6) for c in rgb)
                for ring in (ext, *holes):
                    dr.line(ring, fill=edge)
        red = [q for f in barriers if f['properties']['level'] == lv for q in f['geometry']['coordinates']]
        for x, y in red:
            dr.rectangle((x * s - 2, y * s - 2, x * s + 1, y * s + 1), fill=(210, 0, 0))
        for i in range(16):                          # the cells: A-O east, 1-15 south, 128 px from 64
            v = 64 + 128 * i
            dr.line([(v, 0), (v, 2047)], fill=(150, 150, 150))
            dr.line([(0, v), (2047, v)], fill=(150, 150, 150))
            if i < 15:
                dr.text((128 + 128 * i - 4, 4), 'ABCDEFGHIJKLMNO'[i], fill=(0, 0, 0))
                dr.text((4, 124 + 128 * i), str(i + 1), fill=(0, 0, 0))
        dr.text((80, 2030), f'walkable floor of level {lv} (colour), its rooms (blue), the other levels (grey)'
                + (', rock faces and walls in it (red)' if red else ''),
                fill=(0, 0, 0))
        out[lv] = im
    return out


REACH_RGB = {'foot': (60, 170, 70), 'drop': (60, 130, 240), 'doubtful': (250, 190, 0), 'out': (240, 90, 90)}


def reachable_picture(doc, reach):
    """walkable.geojson's floor (map units) in the colour of whether people reach it (RGB, PIL): all levels in one, what they reach on top."""
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (2048, 2048), (255, 255, 255))
    by = {name: [] for name in ('out', 'doubtful', 'drop', 'foot')}
    for f in walkable_doc(doc, px=False)['features'] + reach['features']:
        p, g = f['properties'], f['geometry']
        name = p['by'] if p['kind'] == 'reachable' else 'doubtful' if p['kind'] == 'doubtful' else 'out'
        by[name] += [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for name, polys in by.items():
        for rings in polys:                           # through a mask: a hole shows what lies under it
            rings = [[(x * LY.PX, y * LY.PX) for x, y in r] for r in rings]
            (x0, y0), (x1, y1) = ([int(f(v)) for v in zip(*rings[0])] for f in (min, max))
            mask = Image.new('1', (x1 - x0 + 2, y1 - y0 + 2))
            for k, r in enumerate(rings):
                ImageDraw.Draw(mask).polygon([(x - x0, y - y0) for x, y in r], fill=int(k == 0))
            im.paste(REACH_RGB[name], (x0, y0), mask)
    return im


def stops_picture(doc, floor, key=''):
    """stops.geojson (px) over a picture of the floor, made pale: RGB (PIL). Short strokes point to the side people come
    from, for a drop its low side. `key`: what the floor's colours mean."""
    from PIL import Image, ImageDraw
    im = Image.blend(floor, Image.new('RGB', floor.size, (255, 255, 255)), 0.6)
    dr = ImageDraw.Draw(im)
    for f in doc['features']:
        p, pts = f['properties'], f['geometry']['coordinates']
        rgb = (20, 70, 220) if p['kind'] == 'drop' else (210, 0, 0) if p['stops'] == 'both ways' else (235, 110, 0)
        dr.line([tuple(q) for q in pts], fill=rgb, width=3)
        at = 3.0                                           # how far on the next stroke is
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]) if p['stops'] != 'both ways' else ():
            long = math.hypot(x1 - x0, y1 - y0)
            while at < long:                               # to the right of the way the line runs
                ux, uy = (x1 - x0) / long, (y1 - y0) / long
                dr.line([(x0 + ux * at, y0 + uy * at), (x0 + ux * at - uy * 7, y0 + uy * at + ux * 7)], fill=rgb)
                at += 8
            at -= long
    dr.rectangle([70, 2008 if key else 2024, 1130, 2047], fill=(255, 255, 255))
    dr.text((80, 2012), key, fill=(0, 0, 0))
    dr.text((80, 2030), 'red: an unseen wall that stops people both ways. orange: one that stops only who comes from the side of the '
            'strokes. blue: a drop, the strokes on its low side', fill=(0, 0, 0))
    return im


def _walkable_files(bundle, R, folder, placed):
    """walkable.geojson and walkable.floor-L<k>.png in the sandbox: what people walk on, to tell walkways from
    decoration and scenery (Akaden, 2026-12-20). Beside them, for the roles in px, stops.geojson, reachable.geojson
    and one picture of both. Inputs only: no check reads the sandbox's copies."""
    src = os.path.join(bundle.zone, WALKABLE)
    if not os.path.exists(src):
        return
    with open(src, encoding='utf-8') as fh:
        doc = json.load(fh)
    atomic_write(os.path.join(folder, WALKABLE), json_text(walkable_doc(doc, px=R.in_px)))
    placed[WALKABLE] = None
    red = []
    if bundle.exists('geometry', BARRIERS):
        lines = bundle.read_json('geometry', BARRIERS)
        red = lines['features']
        atomic_write(os.path.join(folder, BARRIERS), json_text(LY.px_geojson(lines) if R.in_px else lines))
        placed[BARRIERS] = None
    for lv, im in walkable_pictures(doc, red).items():
        rel = f'walkable.floor-L{lv}.png'
        im.save(os.path.join(folder, rel), optimize=True)
        placed[rel] = None
    if not R.in_px:
        return
    lines, reach = (bundle.read_json('geometry', name) if bundle.exists('geometry', name) else None for name in (STOPS, REACHABLE))
    for name, more in ((STOPS, lines), (REACHABLE, reach)):      # a map set up before SPEC 53 and 54 has none
        if more:
            atomic_write(os.path.join(folder, name), json_text(LY.px_geojson(more)))
            placed[name] = None
    if reach and reach['start'] == 'known':
        floor, key = reachable_picture(doc, reach), 'the floor: green, people reach it. pale blue: by a drop only. yellow: doubtful. pale red: out of reach'
    else:
        floors = walkable_pictures(doc) if lines else {}
        floor, key = floors[min(floors)] if floors else None, ''
    if floor:
        stops_picture(LY.px_geojson(lines or {'features': []}), floor, key).save(os.path.join(folder, 'stops.png'), optimize=True)
        placed['stops.png'] = None


def _px_text(name, text, css, repo):
    """A drawing role's file (its notes, outputs or input) as its sandbox holds it: in px."""
    if name.endswith('.svg'):
        return LY.to_px(text, name[:-len('.svg')], css)
    if name == 'labels.json':
        return json_text(LY.px_labels(text))
    doc = json.loads(text)
    for k in ('remarks', 'findings'):              # remarks: the editors' words, as written (layout.px_entry)
        if isinstance(doc, dict) and k in doc:
            doc[k] = [LY.px_entry(n, person=k == 'remarks') for n in doc[k]]
    return json_text(doc if isinstance(doc, dict) else [LY.px_entry(f) for f in doc])


def _room_areas(bundle):
    """(id, name) of an area group per room the cartographer draws: the sub-areas no `exclude` remark leaves out."""
    from .notes import excluded
    out = excluded(bundle)[0]
    if not bundle.exists('geometry', 'walkable.geojson'):
        return []
    rooms = {f['properties'].get('sub_area') for f in bundle.read_features('geometry', 'walkable.geojson')
             if f['properties']['kind'] == 'interior'}
    return [(f'room-{sa}', f'Room {sa}') for sa in sorted(r for r in rooms if r is not None and r not in out)]


def build(bundle, repo='.', force=False, pin=True, role='cartographer', by=None):
    """agent-in: the role's sandbox, made on its first run and refreshed on every later one (tooling plan B.2).

    A refresh never removes the sandbox: it fills a staging folder beside it as a first run would, then rewrites only
    the placed files that changed, moving each old copy to previous/r<k>/ (k the round of the role's last run) and to
    previous/<name> (always the copy from the last run, for `svgq diff`). out/, scratch/, views/, preview/ and notes are
    the agent's and stay, except that an output an editor changed in zones/ since the role's last refresh or agent-out
    replaces out/'s copy, once (the editors' edits win; the old one goes to previous/r<k>/out/). What would be placed is
    verified first: a refused agent-in leaves the sandbox as it was, and records no run. The reviewer's last
    out/review-delta.json goes to previous/r<k>/out/ once that review is taken, so each review writes its own; before,
    it stays. A sandbox with work in it but no MANIFEST.txt is refused. `force` starts over from nothing;
    `from_failed` is a refresh (kept for old commands: out/ already holds the failed attempt). The reviewer's sandbox
    opens a review loop when the map has never been reviewed (`by` opens it), and is refused unless a review is what
    comes next (review.next_step). Returns the folder."""
    from . import review
    from . import session as SN
    t0 = time.time()
    R = ROLES[role]
    folder = folder_of(bundle, role)
    if R.name == REVIEWER:
        review.open_for_review(bundle, by or 'coordinator')
    else:
        review.may_rerun(bundle, role)            # the cap on extra rounds after failures (SPEC 22.7)
        review.open_for_remarks(bundle, role, by or 'coordinator')
    for name in R.inputs:
        if not os.path.exists(os.path.join(bundle.zone, name)):
            raise SystemExit(f'{os.path.join(bundle.zone, name)}: the {R.name} needs it; run the step before')
    SN.ensure(bundle, repo)
    k = SN.next_round(bundle, role)
    fresh = force or not os.path.exists(os.path.join(folder, 'MANIFEST.txt'))
    if fresh and not force:
        _refuse_unlisted(bundle, R, folder)
    target = os.path.join(bundle.root, f'.refresh-{R.folder}')
    _remove(target)
    with open(os.path.join(repo, TOKENS_CSS), encoding='utf-8') as fh:
        css = fh.read()
    last = SN.last_run(bundle, role)
    open_run = last if last and not last.get('end') else None         # refreshed again before its agent-out
    base = SN.base_run(bundle, role)              # the run whose inputs the agent last worked from
    st = {} if fresh else SN.refresh_state(bundle, role)
    zones = _zones_blobs(bundle, R)               # before they are read: a later edit is then seen next time
    placed = _fill(bundle, repo, R, target, css, folder)
    same = bool(open_run) and R.name == REVIEWER and _same_review(bundle, open_run)
    entry = {'round': k, 'start': SN.now(), 'why': 'build' if k == 0 else 'rerun', 'fresh': fresh, 'base': base,
             'pin_warnings': SN.pin_changes(bundle, role, repo)}
    if R.name == REVIEWER:
        doc = review.round_doc(bundle)
        since = next((e['start'] for e in SN.runs(bundle, REVIEWER) if e['round'] == base and e.get('end')), '')
        from . import findings as F
        from . import looked
        entry.update(notes_changed=doc['new_remarks'], notes_removed=doc.get('removed_remarks', []), review=doc['review'],
                     loop=doc['loop'],
                     map=doc['reviewed'].get('map.svg'), handoffs=[looked.handoff_key(h) for h in doc['handoffs']],
                     replies=F.replies_since(F.load(bundle)),
                     out_kept=same and any(os.path.exists(os.path.join(folder, 'out', n)) for n in R.outputs)
                     and (_moved_on(target, placed, SN.load_manifest(bundle, role, open_run['round']))
                          or bool(open_run.get('out_kept') and not open_run.get('refused'))),     # not read yet
                     roles_reran=[r for r in MAKERS if any(e.get('start', '') > since for e in SN.runs(bundle, r))],
                     composed=max([x['start'] for x in SN.load(bundle).get('steps', []) if x.get('step') == 'compose'
                                   and x.get('ok', True) and x.get('start', '') > since] or [None],
                                  key=lambda x: x or ''),
                     roles_after=max([e.get('start', '') for r in MAKERS for e in SN.runs(bundle, r)
                                      if e.get('start', '') > since] or [None], key=lambda x: x or ''))
    else:
        old = next((e.get('notes') for e in SN.runs(bundle, role) if e['round'] == base), None)
        hashes = SN.note_hashes(bundle, (role,))
        entry.update(notes=hashes, notes_changed=SN.changed_notes(old, hashes) if old is not None else [],
                     notes_removed=SN.removed_notes(old, hashes),
                     findings=SN.open_findings(bundle, role), keep=SN.keep_findings(bundle, role))
        if open_run:                              # the reason it was sent back stands too
            entry.update({x: open_run[x] for x in ('why', 'feedback', 'failed') if x in open_run})

    entry['guide_changed'] = {} if fresh else guide_changes(
        guide_files(folder), guide_files(target), (open_run or {}).get('guide_changed'))

    def start_md(d):
        atomic_write(os.path.join(d, START), SN.start_md(bundle, role, os.path.abspath(folder), repo, entry=entry))

    def seal(d, seeded):
        """MANIFEST.txt's text for the sandbox at `d`, its problems."""
        _lock(d, placed)
        text = _manifest(bundle, R, d, placed, seeded)
        return text, verify(d, repo, pin=pin, man=parse_manifest(text), role=role)

    def refuse(problems):
        bundle.log('agent-in-refused', t0, role=role, problems=len(problems))
        raise SystemExit(f'{folder}: the sandbox fails L11:\n  ' + '\n  '.join(problems))
    if fresh:
        for d in WRITABLE:
            os.makedirs(os.path.join(target, d))
    seeded = _seed_out(target, R, placed) if fresh else []
    entry.update(_seed_last_run(bundle, R, target) if fresh else
                 {x: open_run[x] for x in ('prior', 'history', 'artifacts', 'notes_new') if x in (open_run or {})})
    if fresh:
        old = AF.place(bundle, role, target, SN.load(bundle).get('started'))
        entry.update({'artifacts': old} if old else {})
    if fresh and k == 0:
        entry.update({'history': True} if H.PLACED in placed else {})
        doc = review.record(bundle)               # a map that was finished before: what the editors wrote since
        if role != REVIEWER and len(doc.get('loops', [])) > 1 and review.active(doc):
            new = [n for n in review.active(doc)['new_remarks'] if n.split(':', 1)[0] == role]
            entry.update({'notes_new': new} if new else {})
    start_md(target)                              # a refresh: what it says beside the changes, which are file names
    placed[START] = None
    manifest, problems = seal(target, seeded)
    if not fresh:
        clear_torn(folder)
        problems += _strays(folder, set(placed), bundle.frame().get('zone'), skip={*read_manifest(folder), *LEGACY})
    if problems:                                  # nothing touched, no run: the next agent-in finds the same changes
        _remove(target)
        refuse(problems)
    if fresh:
        for rel in seeded:                        # mg's, until the agent changes it
            st.setdefault('applied', {})[rel.split('/', 1)[1]] = sha(os.path.join(target, rel))
        entry.update(changed_inputs=[], edits={}, saved={}, previous=None, zones=zones, remap=[])
        _write_manifest(target, manifest)
        if os.path.isdir(folder):                 # `--force`: a fresh start, with what it held in its history
            if SG.commit(folder, f'before r{k} starts over: what the sandbox held'):
                SG.hold(folder, _git_aside(bundle, R))
            elif SG.has_repo(folder) or not os.path.isdir(_git_aside(bundle, R)):     # else a fresh start committed it, and was stopped
                _keep(bundle, R, folder)
        _remove(folder)
        osys.rename(target, folder)
    else:
        _unlock(target)
        changed, edits, old_walls = _sync(bundle, R, folder, target, placed, base, k - 1, css, repo, zones, st, same)
        if R.name == 'cartographer' and old_walls:
            _remap(bundle, role, folder, old_walls, st)
        _remove(target)
        for d in WRITABLE:
            os.makedirs(os.path.join(folder, d), exist_ok=True)
        seeded = _seed_out(folder, R, placed, only_missing=True, leave=st.get('deleted', []))
        for rel in seeded:
            st.setdefault('applied', {})[rel.split('/', 1)[1]] = sha(os.path.join(folder, rel))
        saved, remap = {**st.get('saved', {})}, st.get('remap', [])
        if open_run:                              # what its message said still holds: the agent may not have read it
            edits = {**{n: line for n, line in open_run.get('edits', {}).items() if _untouched(folder, n, st)}, **edits}
            saved = {**open_run.get('saved', {}), **saved}
            remap = open_run.get('remap', []) + remap
        if R.notes in changed and R.name != REVIEWER and old is None:       # a run from before run.json
            entry['notes_changed'] = sorted(hashes)
        inputs = [c for c in changed if c not in R.outputs and c not in (START, FINDINGS, 'round.json')] + \
            list(edits.values())
        before = f'{PREVIOUS}/{SN.tag(base)}'
        entry.update(changed_inputs=inputs, edits=edits, saved=saved, zones=zones, remap=remap,
                     previous=before if changed and os.path.isdir(os.path.join(folder, before)) else None)
        start_md(folder)
        st.setdefault('placed', {}).setdefault(START, []).append(sha(os.path.join(folder, START)))
        SN.save_refresh_state(bundle, role, st)
        manifest, problems = seal(folder, seeded)
        if problems:
            refuse(problems)
    SG.put_back(_git_aside(bundle, R), folder)    # also after a fresh start that was stopped half way
    had = SG.has_repo(folder)
    took = SG.init(folder, leave_out=_mg_pictures(placed),
                   message=f'agent-in: r{k} of the {R.name}, as mg placed it' if fresh and not had else
                   f'agent-in: r{k} of the {R.name} starts over from nothing' if fresh else
                   f'inputs for r{k}' + ('' if had else ' (the sandbox had no repository before)'))
    SN.start_run(bundle, role, os.path.abspath(folder), **entry)      # first: without it the next refresh would take
    SN.save_manifest(bundle, role, k, manifest)   # zones/ over out/; without the manifest it only looks again
    _write_manifest(folder, manifest)
    SN.save_refresh_state(bundle, role, {x: v for x, v in st.items() if x in ('applied', 'kept', 'deleted')})
    _remove(_undo_folder(bundle, R))
    bundle.log('agent-in', t0, role=role, files=len(placed), problems=0, round=f'r{k}', refreshed=not fresh,
               changed=len(entry['changed_inputs']), git_s=took[0] if took else None,
               git=(took[1] or '-') if took else 'none')
    SN.step(bundle, 'agent-in' if fresh else 'refresh', t0, role=role)
    return folder


PICTURES = ('.webp', '.png', '.npy')
CUT = ('views/cells', 'views/blocks')                   # the reviewer's cell pictures, cut by mg (cut_cells)
# What a role's commands make and can make again (Akaden, 2026-12-21): crops and sheets from xi, mg view and the wall
# previews in views/ (with their sidecars), compose's preview, pictures its own scripts draw in scratch/, Python's
# bytecode. What it writes by hand (outputs, handoff, notes, replies, scripts) stays in.
REMADE = ([f'/views/**/*{ext}' for ext in PICTURES + ('.jpg', '.svg', '.json')] + ['/preview/'] +
          [f'/scratch/**/*{ext}' for ext in PICTURES + ('.jpg',)] + ['__pycache__/'])


def _mg_pictures(placed):
    """What the sandbox's repository leaves out (sandgit.exclude; the owner, 2026-12-20 and 2026-12-21): the
    pictures mg places (height, texture, the game's map, the walkable floor), their old copies in previous/, the cell
    pictures it cuts, and every picture a command makes again (REMADE). The role's hand work stays in."""
    pics = sorted(rel for rel in placed if rel.endswith(PICTURES))
    return ([f'/{rel}' for rel in pics] + [f'/{PREVIOUS}/{rel}' for rel in pics] +
            [f'/{PREVIOUS}/*/{rel}' for rel in pics] +
            [f'/{d}/**/*{ext}' for d in CUT for ext in PICTURES] + REMADE)


def _git_aside(bundle, R):
    """Where the sandbox's repository waits while `agent-in --force` replaces the folder."""
    return os.path.join(bundle.root, f'.{R.folder}.git')


def _keep(bundle, R, folder):
    """Set a sandbox aside whole, its repository with it, when what it holds could not be committed (a git that was killed
    leaves an index.lock): `agent-in --force` deletes no work that is nowhere else. The fresh sandbox gets a new repository."""
    from . import session as SN
    n = 1
    while os.path.exists(kept := os.path.join(bundle.root, f'{R.folder}.not-committed-{n}')):
        n += 1
    osys.rename(folder, kept)
    what = f'what the {R.name}\'s sandbox held could not be committed before it started over: it is kept, whole, in {kept}'
    log.warning(what)
    doc = SN.load(bundle)
    doc.setdefault('warnings', []).append({'at': SN.now(), 'what': what})
    SN.save(bundle, doc)


def _moved_on(staging, placed, had):
    """Whether what would be placed differs from what the manifest `had` lists."""
    return had is None or any(rel != 'round.json' and (had.get(rel) or {}).get('sha') != sha(os.path.join(staging, rel))
                              for rel in placed)


def _remove(folder):
    if os.path.exists(folder):
        _unlock(folder)
        osys.rmtree(folder)


def _refuse_unlisted(bundle, R, folder):
    """A first run starts from nothing: not where a sandbox stands that only lost its MANIFEST.txt."""
    from . import session as SN
    out, n = os.path.join(folder, 'out'), len(SN.runs(bundle, R.name))
    if not os.path.isdir(folder) or not (n or os.path.isdir(out) and os.listdir(out)):
        return
    had = SN._manifest_path(bundle, R.name, n - 1)
    raise SystemExit(f'{folder}: the sandbox has no MANIFEST.txt, but the {R.name} has worked in it: nothing changed. '
                     + (f'Put it back (copy {had} to {os.path.join(folder, "MANIFEST.txt")}), or start' if
                        os.path.exists(had) else 'Start')
                     + f' over from nothing with `mapgen agent-in {bundle.map} --role {R.name} --force` (out/, '
                       'scratch/ and previous/ go)')


def _zones_blobs(bundle, R):
    """{output: its git blob in zones/, None when it is not there}: what an editor's later edit is seen against."""
    if R.name == REVIEWER:
        return {}
    paths = {n: os.path.join(bundle.zone, n) for n in R.outputs}
    return {n: git_blob(p) if os.path.exists(p) else None for n, p in paths.items()}


def _as_placed(R, name, data, css, repo):
    """The bytes of a file of zones/ as the role's sandbox holds it: in px for the roles in px."""
    return _px_text(name, data.decode('utf-8'), LY.px_css(css), repo).encode('utf-8') if R.in_px else data


def _fill(bundle, repo, R, folder, css, home):
    """Every file agent-in places for the role, written into `folder` (the sandbox on a first run, a staging folder
    on a refresh); `home` is the sandbox itself, which the wrappers name. Returns {rel: pinned source or None}."""
    from .notes import for_surveyor
    os.makedirs(os.path.join(folder, 'skill'))
    placed = {}                                   # relative path -> pinned source (repo path) or None

    def link(src, rel):
        if not (rel.startswith(SHARED) and _share(src, bundle, folder, home, rel)):
            shutil.copyfile(src, os.path.join(folder, rel))
        placed[rel] = None

    frame = bundle.frame()
    for rel, src in R.docs(repo) + zonefile.guides([zonefile.frame_style(frame)], R.name):
        os.makedirs(os.path.dirname(os.path.join(folder, rel)), exist_ok=True)
        shutil.copyfile(os.path.join(repo, src), os.path.join(folder, rel))
        placed[rel] = src
    frame['params'] = {k: v for k, v in frame['params'].items() if k not in CHECK_PARAMS}
    atomic_write(os.path.join(folder, 'frame.json'), json_text(_px_frame(frame) if R.in_px else frame))
    placed['frame.json'] = None
    if R.in_px:
        _drawing_files(bundle, repo, R, folder, placed, link)
    else:                                         # the surveyor: the brief too, from the data (its positions in px)
        from . import brief
        brief.build(bundle, repo)
        link(brief.path(bundle), 'brief.md')
    _walkable_files(bundle, R, folder, placed)
    if R.in_px:
        from . import ofchecks
        placed.update(dict.fromkeys(ofchecks.place(bundle, folder, repo)))
    if R.name == REVIEWER:
        _review_maps(bundle, folder, placed, repo)
    for name in sorted(os.listdir(bundle.cache)) if os.path.isdir(bundle.cache) else []:
        if name == 'gamemap.json' and R.in_px:
            with open(os.path.join(bundle.cache, name), encoding='utf-8') as fh:
                side = json.load(fh)
            side.pop('grid', None)
            if side.get('shift'):
                side['shift'].pop('map_units', None)
            atomic_write(os.path.join(folder, name), json_text(side))
            placed[name] = None
        elif name.startswith('gamemap.'):
            link(os.path.join(bundle.cache, name), name)
    for name in sorted(os.listdir(bundle.zone)):
        if R.name == REVIEWER:
            if name not in REVIEW_NOTES + REVIEW_FILES or name == 'map.svg':
                continue                          # map.svg: _review_files places it, without hand work
        elif not (name == R.notes or name in R.inputs + R.outputs):
            continue
        src, dst = os.path.join(bundle.zone, name), os.path.join(folder, name)   # copies: the editors edit feedback meanwhile
        if R.in_px or name == R.notes:
            try:
                with open(src, encoding='utf-8') as fh:
                    text = _px_text(name, fh.read(), LY.px_css(css), repo) if R.in_px else for_surveyor(fh.read())
            except Exception as e:                # an editor's edit, say: a role's output is parsed at agent-out
                raise SystemExit(f'{src}: cannot be read: {e or type(e).__name__}; correct it, then run agent-in '
                                 'again') from None
            atomic_write(dst, text)
        else:
            shutil.copyfile(src, dst)
        placed[name] = None
    if R.draws:
        _prepare(bundle, R, folder, css, placed)
    if os.path.exists(os.path.join(bundle.zone, FINDINGS)):           # the map's findings with their history
        from . import findings as F
        atomic_write(os.path.join(folder, FINDINGS), F.text(F.for_agents(F.load(bundle))))
        placed[FINDINGS] = None
    if R.name == REVIEWER:
        from . import review
        atomic_write(os.path.join(folder, review.ROUND), json_text(review.round_doc(bundle)))
        placed[review.ROUND] = None
    from . import session as SN
    text = H.for_role(bundle, R.name, SN.load(bundle).get('started'))
    if text:
        atomic_write(os.path.join(folder, H.PLACED), text)
        placed[H.PLACED] = None
    from . import oldlabels as OL
    text = OL.for_decorator(bundle, SN.load(bundle).get('started')) if R.name == 'decorator' else None
    if text:                                      # where the labels were before `mg fresh`
        atomic_write(os.path.join(folder, OL.FILE), text)
        placed[OL.FILE] = None
    from . import waternames as WN
    text = WN.for_decorator(bundle, repo) if R.name == 'decorator' else None
    if text:                                      # where the names of water may stand
        atomic_write(os.path.join(folder, WN.FILE), text)
        placed[WN.FILE] = None
    from . import ticket
    text = ticket.placed(bundle)
    if text and R.in_px:                          # shapes changed on master that the role's own file has not (SPEC 48)
        atomic_write(os.path.join(folder, ticket.PLACED), text)
        placed[ticket.PLACED] = None
    _wrappers(folder, R, repo, placed, home)
    return placed


def _share(src, bundle, folder, home, rel):
    """Place `rel` in `folder` as a hard link to the same file in another role's sandbox of the run, never to `src`, which setup may
    write anew. False where there is none with the bytes of `src`, or where links do not work (another disk, some file systems)."""
    for R in ROLES.values():
        other = os.path.join(folder_of(bundle, R.name), rel)
        if os.path.abspath(home) == os.path.abspath(folder_of(bundle, R.name)) or os.path.islink(other) or not os.path.isfile(other):
            continue
        with contextlib.suppress(OSError):
            if filecmp.cmp(src, other, shallow=False):
                os.link(other, os.path.join(folder, rel))
                return True
    return False


def _kept(rel, pinned):
    """Whether an old copy of a placed file goes to previous/: the inputs, not the pinned documents, the wrappers,
    START.md or MANIFEST.txt."""
    return not (pinned or rel.removesuffix('.cmd') in WRAPPERS or rel in (START, 'MANIFEST.txt', *WITHHELD)
                or rel.startswith(f'{PREVIOUS}/'))


def _copy_old(src, dst):
    """A writable copy of `src` at `dst`, whatever was there."""
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.lexists(dst):
        osys.remove(dst)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)


def _keep_beside(src, folder, rel):
    """Copy `src` to `rel` in the sandbox, beside a different file already there (drawing.2.svg): the agent's work is
    never written over. Returns the copy's path in the sandbox."""
    stem, ext = os.path.splitext(rel)
    n = 1
    while True:
        to = f'{stem}{f".{n}" if n > 1 else ""}{ext}'
        dst = os.path.join(folder, to)
        if not os.path.exists(dst):
            _copy_old(src, dst)
            return to
        if sha(dst) == sha(src):
            return to
        n += 1


def _keep_out(folder, name, k):
    """Keep the agent's out/<name> in previous/r<k>/out/."""
    from .session import tag
    return _keep_beside(os.path.join(folder, 'out', name), folder, f'{PREVIOUS}/{tag(k)}/out/{name}')


def _keep_edited(folder, rel, was, k):
    """Before mg replaces or removes one of its own copies in previous/: one the agent changed (its sha is not in
    `was`, what mg wrote there) goes to previous/r<k>/yours/. Returns its path there, or None."""
    p = os.path.join(folder, rel)
    if not os.path.isfile(p) or sha(p) in was:
        return None
    from .session import tag
    return _keep_beside(p, folder, f'{PREVIOUS}/{tag(k)}/yours/{rel}')


def _undo_folder(bundle, R):
    from . import session as SN
    return os.path.join(bundle.root, SN.SESSIONS, f'{R.name}.undo')


def _untouched(folder, name, st):
    """Whether out/<name> is still as mg left it: else the agent has worked on it, so it knows of the edit."""
    p = os.path.join(folder, 'out', name)
    return sha(p) == st.get('applied', {}).get(name) if os.path.exists(p) else name in st.get('deleted', [])


def _same_review(bundle, run):
    """Whether the reviewer's run is for the review that is due now: it was refreshed, not taken."""
    from . import review
    doc = review.round_doc(bundle, check=False)
    return (run.get('loop', doc['loop']), run.get('review')) == (doc['loop'], doc['review'])


def _remap(bundle, role, folder, old_walls, st):
    """remap_traced on out/, its lines kept in the refresh state: a refresh refused after it does not run it twice."""
    from . import session as SN
    p = os.path.join(folder, 'out', 'drawing.svg')
    ours = os.path.exists(p) and sha(p) == st.get('applied', {}).get('drawing.svg')
    lines = remap_traced(bundle, folder, old_walls, os.path.join(folder, 'walls.svg'))
    if ours:                                      # still no work of the agent's in it
        st['applied']['drawing.svg'] = sha(p)
    st['remap'] = st.get('remap', []) + lines
    SN.save_refresh_state(bundle, role, st)
    return lines


ARTICLE = re.compile(r'<article id="([\w-]+)">(.*?)</article>', re.S)


def guide_files(folder):
    """{the pages of the style guide and the files of the role's own guide in a sandbox: their text}."""
    return {rel: _read(p) for d in ('style-guide', 'skill') for p in sorted(
        glob.glob(os.path.join(glob.escape(os.path.join(folder, d)), '**', '*'), recursive=True))
        if p.endswith(('.html', '.md')) for rel in [os.path.relpath(p, folder).replace(os.sep, '/')]}


def guide_changes(old, new, told=None):
    """{file: [ids of the rules that are new, changed or gone]} between two `guide_files`, [] where no rule can be named.
    `told`: what a round before this one was to say, whose message may not have been read. A resumed session has the old
    text in mind, so its round message names them. A file that is gone is not named: nobody can read it again."""
    out = {rel: set(ids) for rel, ids in (told or {}).items()}
    for rel in sorted({*old, *new}):
        if old.get(rel) != new.get(rel):
            was, now = (dict(ARTICLE.findall(x.get(rel) or '')) for x in (old, new))
            out.setdefault(rel, set()).update(x for x in {**now, **was} if was.get(x) != now.get(x))
    return {rel: sorted(ids) for rel, ids in out.items() if rel in new}


def _sync(bundle, R, folder, staging, placed, base, last, css, repo, zones, st, same):
    """Bring the sandbox to the staging folder's placed files (a refresh): only what changed is rewritten; files no
    longer placed go. Changed means: not as the manifest of run `base` has it, the last run that ended. That run's copy
    of each changed input is in previous/r<base>/ and previous/; previous/<name> of one that did not change is removed
    (it would show an older change). A placed file that is neither what mg wrote last nor what a refused refresh left
    (`st`, the refresh state) was changed by the agent: it goes to previous/r<last>/yours/ first. Then the editors' edits
    to the outputs in zones/ replace out/'s copies, and one deleted there goes from out/; `zones` gets the blobs of what
    was applied. `st['undo']` says what out/ held before a refresh that was stopped before its run was recorded, for an
    edit taken back meanwhile. The reviewer's out/ moves aside unless this is the `same` review, refreshed. Returns
    (changed rels, {output: the edit, as a line}, the walls.svg that was replaced, if one was)."""
    from . import session as SN
    now = read_manifest(folder)
    old = SN.load_manifest(bundle, R.name, base)
    if old is None:                               # a sandbox from before run.json: what it holds is all there is
        SN.save_manifest(bundle, R.name, base, _read(os.path.join(folder, 'MANIFEST.txt')))
        old = now
    _unlock(folder, skip=(*OWN, SG.GIT))
    for d in WRITABLE:
        if os.path.isdir(os.path.join(folder, d)):
            os.chmod(os.path.join(folder, d), 0o755)
    for name in LEGACY:                           # the checks' files from before 2026-12-19: verify would refuse them
        p = os.path.join(folder, name)
        if os.path.isfile(p):
            osys.remove(p)
    if st.get('undo_round') != last:              # that refresh's run was recorded after all
        st.update(undo={}, undo_round=last)
    ours, yours = st.setdefault('placed', {}), st.setdefault('saved', {})
    for rel in sorted(set(now) | set(placed)):    # placed: the agent may have made a file that only now gets placed
        p = os.path.join(folder, rel)
        if rel.startswith(f'{PREVIOUS}/') or rel == START or not os.path.isfile(p):
            continue
        new = [sha(os.path.join(staging, rel))] if rel in placed else []
        if sha(p) not in [*([now[rel]['sha']] if rel in now else new), *ours.get(rel, [])]:
            yours[rel] = _keep_beside(p, folder, f'{PREVIOUS}/r{last}/yours/{rel}')
    written = SN.written(bundle, R.name)          # {rel: the shas mg ever placed}: its copies in previous/

    def keep_mine(rel, name):
        at = _keep_edited(folder, rel, written.get(name, set()) | {now[rel]['sha']} if rel in now else
                          written.get(name, ()), last)
        if at:
            yours[rel] = at
    for rel in placed:
        ours.setdefault(rel, []).append(sha(os.path.join(staging, rel)))
    SN.save_refresh_state(bundle, R.name, st)     # before anything is replaced
    changed, old_walls = [], None
    for rel in sorted(set(old) | set(now) | set(placed)):
        if rel == 'MANIFEST.txt' or rel.startswith(f'{PREVIOUS}/'):
            continue
        cur, new = os.path.join(folder, rel), os.path.join(staging, rel)
        keep = (rel in old or rel in placed) and _kept(rel, placed.get(rel) if rel in placed else old[rel]['blob'])
        was = old[rel]['sha'] if rel in old else None
        rk, prev = os.path.join(folder, PREVIOUS, f'r{base}', rel), os.path.join(folder, PREVIOUS, rel)
        if keep:
            keep_mine(f'{PREVIOUS}/{rel}', rel)
            keep_mine(f'{PREVIOUS}/r{base}/{rel}', rel)
            if was and os.path.isfile(rk) and sha(rk) != was:             # the copy of the last run's file, worked on
                osys.remove(rk)
                if os.path.isfile(prev) and sha(prev) == was:
                    _copy_old(prev, rk)
        if keep and was != (sha(new) if rel in placed else None):
            changed.append(rel)
            if was and not os.path.exists(rk) and os.path.isfile(cur) and sha(cur) == was:
                _copy_old(cur, rk)
            if was and os.path.exists(rk):
                _copy_old(rk, prev)
            elif os.path.isfile(prev):
                osys.remove(prev)
        elif keep:                                # as the last run saw it
            for stale in (prev, rk):
                if os.path.isfile(stale):
                    osys.remove(stale)
        if rel not in placed:
            if os.path.exists(cur):
                osys.remove(cur)
        elif not os.path.exists(cur) or sha(cur) != sha(new) or os.stat(cur).st_nlink > 1 and not rel.startswith(SHARED):
            if rel == 'walls.svg' and os.path.exists(cur) and rel not in yours and sha(cur) != sha(new):
                old_walls = prev if os.path.exists(prev) and sha(prev) == sha(cur) else os.path.join(staging, 'walls.old.svg')
                if old_walls != prev:             # the ids in out/ are of this trace, not the last run's
                    shutil.copyfile(cur, old_walls)
            os.makedirs(os.path.dirname(cur), exist_ok=True)
            osys.replace(new, cur)
    edits = {}
    applied, kept, deleted = (st.setdefault(x, v) for x, v in (('applied', {}), ('kept', {}), ('deleted', [])))

    undo, undone = st['undo'], _undo_folder(bundle, R)

    def remember(name, p):
        """What out/<name> is, before this refresh changes it: until its run is recorded, the edit may be taken back."""
        if name not in undo:
            had = os.path.exists(p)
            if had:
                _copy_old(p, os.path.join(undone, name))
            undo[name] = {'had': had, 'applied': applied.get(name), 'kept': kept.get(name), 'deleted': name in deleted}
            SN.save_refresh_state(bundle, R.name, st)

    def take_back(name, p):
        """out/<name> as it was before a refresh that was stopped halfway: the edit it brought in is gone again."""
        was = undo.pop(name)
        if os.path.exists(p) and sha(p) != applied.get(name):
            was = {**was, 'had': False}           # not changed yet
        for d, v in ((applied, was['applied']), (kept, was['kept'])):
            d.pop(name, None)
            if v is not None:
                d[name] = v
        if name in deleted:
            deleted.remove(name)
        if was['deleted']:
            deleted.append(name)
        if was['had']:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            _copy_old(os.path.join(undone, name), p)

    def set_aside(name, p):
        """The agent's out/<name> to previous/, unless mg wrote it: then the agent's is where it went before."""
        if sha(p) != applied.get(name):
            kept[name] = _keep_out(folder, name, last)
            copy = os.path.join(folder, PREVIOUS, 'out', name)
            same_as = [os.path.join(folder, PREVIOUS, d, 'out', name)
                       for d in os.listdir(os.path.join(folder, PREVIOUS))]
            at = _keep_edited(folder, f'{PREVIOUS}/out/{name}', [sha(x) for x in same_as if os.path.isfile(x)], last)
            if at:
                yours[f'{PREVIOUS}/out/{name}'] = at
            _copy_old(p, copy)
    for name in R.outputs:
        p = os.path.join(folder, 'out', name)
        if R.name == REVIEWER:                    # each review writes its own findings and report
            if os.path.exists(p) and not same:
                _keep_out(folder, name, last)
                osys.remove(p)
            continue
        z = os.path.join(bundle.zone, name)
        known, at = SN.baseline(bundle, R.name, name)
        if not os.path.exists(z):
            if known and at is None and name in undo:
                take_back(name, p)
            elif known and at is not None:
                if name not in deleted:
                    remember(name, p)
                    if os.path.exists(p):
                        set_aside(name, p)
                    deleted.append(name)
                    SN.save_refresh_state(bundle, R.name, st)
                elif name in undo and os.path.exists(p):          # stopped before it was removed
                    set_aside(name, p)
                if name in undo and os.path.exists(p):            # later it is the agent's, written again on purpose
                    osys.remove(p)
                mine = f'; yours is {kept[name]}' if name in kept else ''
                edits[name] = (f'{name} (an editor deleted it in zones/ since your last run, so out/{name} is gone '
                               f'too{mine}; nothing puts it back unless you write it again)')
            continue
        with open(z, 'rb') as fh:
            data = fh.read()
        zones[name] = blob_of(data)
        if known and zones[name] == at:           # nobody touched it: out/ is the agent's
            if name in undo:
                take_back(name, p)
            if name in deleted:
                deleted.remove(name)
            continue
        text = _as_placed(R, name, data, css, repo)
        remember(name, p)
        if name in deleted:
            deleted.remove(name)
        if os.path.exists(p) and (sha_of(text) == sha(p) or git_blob(p) == zones[name]):
            if sha(p) != applied.get(name):
                kept.pop(name, None)              # the agent has the same version
            applied[name] = sha(p)
        else:
            if os.path.exists(p):
                set_aside(name, p)
            applied[name] = sha_of(text)
            SN.save_refresh_state(bundle, R.name, st)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            tmp = os.path.join(staging, f'{name}.new')
            with open(tmp, 'wb') as fh:
                fh.write(text)
            os.chmod(tmp, 0o644)
            osys.replace(tmp, p)
        mine = f', yours is {kept[name]}' if name in kept else ''
        if known:
            edits[name] = (f'{name} (an editor changed it in zones/ since your last run; out/{name} is now that '
                           f'version{mine})')
        elif mine:
            edits[name] = (f'{name} (zones/ differs from your out/ and no record says who changed it last; out/{name} '
                           f'is now the zones/ version{mine})')
    p = os.path.join(folder, 'out', REPLIES)
    if os.path.exists(p) and sha(p) == (SN.last_run(bundle, R.name) or {}).get('replies_taken'):
        _keep_out(folder, REPLIES, last)          # they are in findings.json: the next round's answers are new
        osys.remove(p)
    SN.save_refresh_state(bundle, R.name, st)
    return changed, edits, old_walls


def remap_traced(bundle, folder, old_walls, new_walls):
    """The traced-id remap hook (tooling plan B.2, D.4): after a surveyor rerun retraced walls.svg, map the drawing's
    traced ids in out/drawing.svg from the old trace to the new one (svgtraced.remap_hook). Returns the report's lines
    for START.md: ids renamed, pieces whose line the retrace changed (data-trace-gone), new lines. Not of an alternate: its
    walls keep the ids of the original, or the patch would have each of them."""
    if AL.is_one(bundle):
        return []
    from .agent import svgq
    return svgq.extension('svgtraced').remap_hook(old_walls, new_walls, os.path.join(folder, 'out', 'drawing.svg'))


def _lock(folder, placed):
    """Placed files read-only (the wrappers runnable), the pinned folders too; the agent's folders writable."""
    for rel in placed:
        os.chmod(os.path.join(folder, rel), 0o555 if rel.removesuffix('.cmd') in WRAPPERS else 0o444)
    for d in [os.path.join('guides', r) for r in MAKERS] + ['guides', 'style-guide/sheets', 'style-guide', 'skill', 'style/stencils', 'style', 'gallery']:
        if os.path.isdir(os.path.join(folder, d)):
            os.chmod(os.path.join(folder, d), 0o555)
    for d in WRITABLE:
        os.makedirs(os.path.join(folder, d), exist_ok=True)
        os.chmod(os.path.join(folder, d), 0o755)


def _manifest(bundle, R, folder, placed, seeded):
    """MANIFEST.txt's text for the sandbox as it stands."""
    lines = [f'# {R.folder} for {bundle.map} ({R.name}), written by `python -m tools.mapgen agent-in`. One line per '
             'placed file: sha256 (first 16 hex), size, path, and for copied documents the git blob of the committed '
             'version.', f'# role: {R.name}']
    lines += [f'# seeded: {sha(os.path.join(folder, rel))} {rel}' for rel in seeded]
    if 'walls.svg' in placed:                     # which trace the sandbox got (geolines.walls: data-trace-sha)
        with open(os.path.join(folder, 'walls.svg'), encoding='utf-8') as fh:
            m = re.search(r'data-trace-sha="([0-9a-f]+)"', fh.readline())
        lines.append(f'# walls: {m.group(1) if m else "untraced ids (traced before content ids)"}')
    for rel in sorted(placed):
        q = os.path.join(folder, rel)
        blob = f'  blob {git_blob(q)}' if placed[rel] else ''
        lines.append(f'{sha(q)}  {os.path.getsize(q)}  {rel}{blob}')
    return '\n'.join(lines) + '\n'


def _write_manifest(folder, text):
    p = os.path.join(folder, 'MANIFEST.txt')
    if os.path.exists(p):
        os.chmod(p, 0o644)
    atomic_write(p, text)
    os.chmod(p, 0o444)


def set_start(bundle, role, folder, repo='.', cells=None):
    """Rewrite START.md (after the reviewer's cells are cut, say) and its line in MANIFEST.txt."""
    from . import session as SN
    p = os.path.join(folder, START)
    if os.path.exists(p):
        os.chmod(p, 0o644)
    atomic_write(p, SN.start_md(bundle, role, os.path.abspath(folder), repo, cells))
    os.chmod(p, 0o444)
    lines = _read(os.path.join(folder, 'MANIFEST.txt')).splitlines()
    lines = [f'{sha(p)}  {os.path.getsize(p)}  {START}' if ln.split()[2:3] == [START] and not ln.startswith('#')
             else ln for ln in lines]
    _write_manifest(folder, '\n'.join(lines) + '\n')


def _read(path):
    with open(path, encoding='utf-8') as fh:
        return fh.read()


WINS = 'their edit wins'
STALE = 'run agent-in again'                # ends an agent-out refusal that a refresh settles, not the agent
CELLS_CACHE = 'cells'                       # in the map's cache: the reviewer's cached cell pictures (SPEC 29), kept
                                            # across `mg fresh` (they are keyed by their inputs; 2026-12-20)


def first_review(bundle):
    """Whether no review of the map was ever taken, or none in this run: its reviewer is new to the map."""
    from . import review
    from . import session as SN
    return not (any(lp.get('rounds') for lp in review.record(bundle).get('loops', []))
                and any(e.get('end') for e in SN.runs(bundle, REVIEWER)))


def cut_cells(bundle, folder=None, workers=None, repo='.'):
    """The reviewer's pictures, cut by mg when its sandbox is refreshed (SPEC 29, tooling plan B.2): the sandbox's
    skill/cells.py, run on it with the map's cache, <cache>/cells/. It lists the drawn cells (views/cells/index.json)
    and the changed ones, and cuts no picture per cell (until 2026-12-21 it cut them all); the reviewer cuts one when it
    asks. The first review of a run gets every drawn cell; a later one the cells whose map changed since the last review
    and their neighbours, or every one again where `why_all` says so. The map the last review saw is drawn only when the reviewer asks for it (`cells.py before`).
    Then come the larger pictures (views/blocks/), 2 by 2 cells each, few enough to show every cell this review needs
    (looked.needed, kept in run.json for the count at its end).
    Returns (its summary line, the cells changed since the last review: 'all' before the first one is taken, or a list
    of drawn cells); a failure is a line too, and the reviewer can cut them."""
    from . import looked
    from . import session as SN
    t0, workers = time.time(), workers or CELL_WORKERS
    folder = folder or folder_of(bundle, REVIEWER)
    line, cells, ok = _index_cells(bundle, folder, workers)
    run = SN.last_run(bundle, REVIEWER) or {}
    before = next((e for e in SN.runs(bundle, REVIEWER) if e['round'] == run.get('base')), {}).get('handoffs')
    new = None if before is None else set(run.get('handoffs', [])) - set(before)
    try:
        index = json.loads(_read(os.path.join(folder, 'views', 'cells', 'index.json')))
        drawn, game = index['drawn'], index.get('game_only') or []
    except (OSError, ValueError, KeyError):
        drawn, game = None, []
    need = looked.needed(folder, drawn, cells)
    later = need is not None and cells != 'all'
    spots = _spots(bundle, folder, cells)
    if spots:
        need = list(spots)
    SN.update_run(bundle, REVIEWER, cells_needed=need, cells_game_only=[c for c in game if c in (need or [])],
                  cells_drawn=len(drawn) if later else None, spots=spots,
                  cells_places={k: sorted(v, key=looked.order) for k, v in looked.places(folder, drawn).items()} if later else None,
                  cells_handed=looked.handed(folder, drawn, need, new) if later else [])
    if need:
        good, said = _cells_py(bundle, folder, workers, 'blocks', *need)
        line += f'; {said}' if good else f'; not all larger pictures are there: {said}'
        ok = ok and good
    bundle.log('cells', t0, ok=ok)                # the reviewer starts after it
    SN.step(bundle, 'cells', t0, role=REVIEWER)
    return line, cells


def _spots(bundle, folder, cells):
    """What the first review of a run needs of an alternate, written to looked.SPOTS: differs.spots and the whole map beside its
    original. None for any other map and review: they look at cells."""
    from . import differs, looked
    path, spots = os.path.join(folder, looked.SPOTS), None
    if os.path.exists(path):
        os.remove(path)
    if cells == 'all' and AL.is_one(bundle):
        found = [(f['id'], f.get('box') or looked.cell_box(f['cell'])) for f in looked.open_findings(folder)]
        spots = differs.spots(bundle, found + looked.new_remarks(folder))
        spots[looked.WHOLE] = {'box': looked.ALL, 'for': 'the whole map beside its original'}
        atomic_write(path, json_text(spots))
    return spots


def _cells_py(bundle, folder, workers, *args):
    """Run the sandbox's skill/cells.py. Returns (whether it went well, what it said last, with its complaints)."""
    import sys
    args = [sys.executable, os.path.join(folder, 'skill', 'cells.py'), *args, '--cache',
            os.path.join(bundle.cache, CELLS_CACHE)]
    if workers:
        args += ['--workers', str(workers)]
    r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', stdin=subprocess.DEVNULL)
    lines = (r.stdout.strip().splitlines() or [''])[-1:] + (r.stderr.strip().splitlines()[-5:] if r.returncode else [])
    return r.returncode == 0, ' | '.join(lines)


CELL_WORKERS = 2                            # processes for mg's cut: 4.9 GB and 26 s on 111, where 6 took 9.9 GB and 22 s


def _index_cells(bundle, folder, workers):
    """cut_cells' first part: cells.py --index lists the drawn cells. A cell folder the reviewer cut from another map
    goes (a file of its own there to previous/). Returns (line, changed cells, whether it went well)."""
    from . import session as SN
    root = os.path.join(folder, 'views', 'cells')
    now_map = os.path.join(folder, 'map.svg')
    made = os.path.join(root, 'cut.json')
    try:
        was = json.loads(_read(made))
    except (OSError, ValueError):
        was = {}
    state = {'map': sha(now_map)}
    first = first_review(bundle)
    why = None if first else why_all(bundle, folder)
    prev = os.path.join(folder, PREVIOUS, 'map.svg')            # none when the map is the one the last review saw
    changed = changed_cells(prev, now_map) if not first and not why and os.path.exists(prev) else []
    cells = 'all' if first or why else with_neighbours(changed)
    if was.get('map') != state['map'] and os.path.isdir(root):
        last = (SN.last_run(bundle, REVIEWER) or {'round': 0})['round'] - 1
        for c in os.listdir(root):
            here = os.path.join(root, c)
            if not (re.fullmatch(r'[A-O]-\d{1,2}', c) and os.path.isdir(here)):
                continue
            for d, _, files in os.walk(here):
                for n in files:
                    if not re.fullmatch(r'(map|roles|sheet|gamemap|original|height\..+|texture\..+)\.(webp|json)', n):
                        rel = os.path.relpath(os.path.join(d, n), folder).replace(os.sep, '/')
                        _keep_beside(os.path.join(d, n), folder, f'{PREVIOUS}/{SN.tag(last)}/{rel}')
            osys.rmtree(here)
    ok, line = _cells_py(bundle, folder, workers, '--index')
    try:
        now = json.loads(_read(os.path.join(root, 'index.json'))).get('drawn')
    except (OSError, ValueError):
        now = None
    told = cells if cells == 'all' or now is None else [c for c in cells if c in now]
    SN.update_run(bundle, REVIEWER, cells_changed=told, cells_all=why,
                  cells_near=[] if told == 'all' else [c for c in told if c not in changed])
    if not ok:
        return f'the drawn cells were not listed (the reviewer can run skill/cells.py --index): {line}', told, False
    atomic_write(made, json_text(state))
    return line, told, True


CELL_DIFF = 16                              # a cell changed when a pixel of the map differs by more than this (0-255)


def _cell_name(c, r):
    return f'{chr(65 + c)}-{r + 1}'


def why_all(bundle, folder):
    """Why a later review needs every drawn cell again, or None: there is nothing to compare its map with, or the map is
    another one all over (SPEC 27)."""
    from . import session as SN
    run = SN.last_run(bundle, REVIEWER) or {}
    inputs = run.get('changed_inputs') or []
    if 'frame.json' in inputs:
        return 'the frame of the map changed since your last review'
    if any(n.startswith(('heightmap.', 'texturemap.')) for n in inputs):
        return 'the trim changed since your last review: the height and texture maps are new'
    if not os.path.exists(os.path.join(folder, PREVIOUS, 'map.svg')):
        old = SN.load_manifest(bundle, REVIEWER, run.get('base')) if run.get('base') is not None else None
        if ((old or {}).get('map.svg') or {}).get('sha') != sha(os.path.join(folder, 'map.svg')):
            return 'the map your last review saw is missing, so nobody can say what changed'
    return None


def changed_cells(old_svg, new_svg):
    """The cells (as 'H-9') whose picture differs between two maps, sorted."""
    import numpy as np
    from .agent import ximap as X
    size = (X.SIZE, X.SIZE)
    pics = []
    for p in (old_svg, new_svg):
        with open(p, encoding='utf-8') as fh:
            pics.append(np.asarray(X.rsvg(X.viewport(fh.read(), (0, 0, X.SIZE, X.SIZE), size), size)).astype(int))
    return cells_differing(pics[0], pics[1])


def cells_differing(a, b, cell=128, origin=64, n=15):
    """The cells where two pictures of the map (2048 px, the grid's) differ."""
    import numpy as np
    diff = np.abs(a - b).max(axis=-1) > CELL_DIFF
    return [_cell_name(c, r) for r in range(n) for c in range(n)
            if diff[origin + r * cell:origin + (r + 1) * cell, origin + c * cell:origin + (c + 1) * cell].any()]


def with_neighbours(cells, n=15):
    """The cells and the 8 round each, sorted."""
    at = {(ord(x[0]) - 65 + dc, int(x[2:]) - 1 + dr) for x in cells for dc in (-1, 0, 1) for dr in (-1, 0, 1)}
    return [_cell_name(c, r) for r, c in sorted((r, c) for c, r in at if 0 <= c < n and 0 <= r < n)]


def wrapper_text(kind, folder, repo, cmd=False):
    """A sandbox's wrapper, `mg` (mapgen through the repository's mg, with REMAPSTER_SANDBOX set so `view` writes
    into the sandbox's views/), `mgpy` (Python with mapgen's packages)
    or `xi` (the sandbox's ximap.py, with REMAPSTER_REPO set so `map` can run the preview), each working from any
    folder: a sh script, which a session on Windows runs in Git Bash, or `cmd`: its .cmd twin, for PowerShell (SPEC 29)."""
    if cmd:
        run = {'mg': f'set "REMAPSTER_SANDBOX={folder}"\r\ncall "{repo}\\mg.cmd" %*', 'mgpy': f'call "{repo}\\mgpy.cmd" %*',
               'xi': f'set "REMAPSTER_REPO={repo}"\r\ncall "{repo}\\mgpy.cmd" "{folder}\\ximap.py" %*'}[kind]
        return f'@echo off\r\nrem {WRAPPERS[kind]} (agent-in)\r\nsetlocal\r\n{run}\r\nexit /b %ERRORLEVEL%\r\n'
    q = lambda p: "'" + p.replace(os.sep, '/').replace("'", "'\\''") + "'"
    run = {'mg': f'REMAPSTER_SANDBOX={q(folder)}; export REMAPSTER_SANDBOX\nexec {q(repo + "/mg")} "$@"', 'mgpy': f'exec {q(repo + "/mgpy")} "$@"',
           'xi': f'REMAPSTER_REPO={q(repo)}; export REMAPSTER_REPO\nexec {q(repo + "/mgpy")} {q(folder + "/ximap.py")} "$@"'
           }[kind]
    return f'#!/bin/sh\n# {WRAPPERS[kind]} (agent-in)\n{run}\n'


def _wrappers(folder, R, repo, placed, home):
    """The role's wrappers for its sandbox `home`, written into `folder`: mg and mgpy for every role, xi where there is a ximap.py."""
    for kind in WRAPPERS:
        if kind == 'xi' and not R.in_px:
            continue
        for end in ('', '.cmd') if osys.WINDOWS else ('',):
            with open(os.path.join(folder, kind + end), 'w', encoding='utf-8', newline='') as fh:
                fh.write(wrapper_text(kind, os.path.abspath(home), os.path.abspath(repo), cmd=bool(end)))
            placed[kind + end] = None


def _seed_out(folder, R, placed, only_missing=False, leave=()):
    """out/ starts with a writable copy of each output the role starts from (its previous one or the prepared file),
    so the agent edits it there directly: the placed file is read-only, and a copy that kept its mode could not be
    written (SPEC 29). On a refresh only a missing one is seeded: out/ is the agent's
    (and one an editor deleted in zones/, in `leave`, is not). The reviewer starts from
    nothing. Returns the paths, relative."""
    if R.name == REVIEWER:
        return []
    seeded = []
    for name in R.outputs:
        if name in placed and name not in leave and not (only_missing and os.path.exists(os.path.join(folder, 'out', name))):
            dst = os.path.join(folder, 'out', name)
            shutil.copyfile(os.path.join(folder, name), dst)
            os.chmod(dst, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
            if R.name == 'decorator' and name == 'labels.json':
                _seed_exits(folder, dst)
            seeded.append(f'out/{name}')
    return seeded


def _seed_last_run(bundle, R, folder):
    """A sandbox made anew starts with what the map's last run left in git (tooling plan C.5): out/report.md from
    reports/<role>.md and out/handoff.json from the role's status file, and nothing in scratch/ (Akaden, 2026-12-22: old scripts
    carried old mistakes along; they are in mapgen-artifacts/, artifacts.place). Returns what run.json keeps of it: `prior`, the paths, relative; `handoff_seeded`, the sha
    of the handoff."""
    from . import notes as N
    out, more, note = [], {}, checked_in(bundle, R.name)
    if os.path.exists(note):
        _copy_old(note, os.path.join(folder, 'out', REPORT))
        out.append(f'out/{REPORT}')
    handoff = N.status(bundle, R.name).get('handoff') if R.name != REVIEWER else None
    if handoff:
        atomic_write(os.path.join(folder, 'out', HANDOFF), json_text(
            [{k: v for k, v in (LY.px_entry(e) if R.in_px else e).items() if k not in ('by', 'at')} for e in handoff]))
        out.append(f'out/{HANDOFF}')
        more['handoff_seeded'] = sha(os.path.join(folder, 'out', HANDOFF))
    return {'prior': out, **more}


def _seed_exits(folder, dst):
    """The decorator places the exit labels (tooling plan E): on any run, out/labels.json gains every exit label of
    exits.json it does not hold yet (compose.exit_labels), so placing one is a move. compose draws its entry instead
    of the generated one."""
    from .compose import exit_labels
    path = os.path.join(folder, 'exits.json')
    if not os.path.exists(path):
        return
    with open(path, encoding='utf-8') as fh:
        exits = json.load(fh)
    with open(dst, encoding='utf-8') as fh:
        labels = json.load(fh)
    doc, added = exit_labels(labels, exits)
    if added:
        atomic_write(dst, json_text(doc))


def _prepare(bundle, R, folder, css, placed):
    """The files a drawing role starts from where it has no earlier ones: the canvas with the styles and empty area
    groups (the rooms, or the drawing's areas), and for the decorator a labels.json with no labels."""
    def put(name, text):
        if name not in placed:
            atomic_write(os.path.join(folder, name), text)
            placed[name] = None
    if R.name == 'cartographer':
        put('drawing.svg', LY.prepared(LY.px_css(css, LY.CARTOGRAPHER_CLASSES), _room_areas(bundle)))
    else:
        put('decor.svg', LY.prepared(LY.role_css(css), LY.areas_of(LY.parse(os.path.join(folder, 'drawing.svg')))))
        put('labels.json', json_text({'units': 'px', 'labels': []}))


def _drawing_files(bundle, repo, R, folder, placed, link):
    """The files of the roles in px beyond the common ones: stencils, gallery (the drawing roles), exits, brief,
    features and the layer maps (and the water, for the decorator and the reviewer)."""
    from . import brief

    def place(rel, text):
        atomic_write(os.path.join(folder, rel), text)
        placed[rel] = None
    os.makedirs(os.path.join(folder, 'style', 'stencils'), exist_ok=True)
    stencils = os.path.join(repo, STENCILS)
    with open(os.path.join(repo, TOKENS), encoding='utf-8') as fh:
        sizes = {k: v for k, v in json.load(fh)['stencils'].items() if k != 'note'}
    out = set(NO_STENCILS)
    for name in sorted(os.listdir(stencils)):
        if name == 'stencils.svg':          # all of them in one file: without the symbols the map draws none of,
            with open(os.path.join(stencils, name), encoding='utf-8') as fh:     # and without the authors' titles
                no = '|'.join(sorted(out))
                text = re.sub(r'<symbol id="rm-(?:%s)".*?</symbol>\n?' % no, '', fh.read(), flags=re.S)
            text = re.sub(r'<use href="#rm-(?:%s)"[^>]*/>\n(?:<text[^>]*>(?:%s)</text>\n)?' % (no, no), '', text)   # its sheet
            place(f'style/stencils/{name}', re.sub(r'[ \t]*<title>[^<]*</title>\n?', '', text))
        elif os.path.isfile(os.path.join(stencils, name)) and name.removesuffix('.svg') not in out:
            shutil.copyfile(os.path.join(stencils, name), os.path.join(folder, 'style', 'stencils', name))
            placed[f'style/stencils/{name}'] = f'{STENCILS}/{name}'
    with open(os.path.join(repo, TOKENS_CSS), encoding='utf-8') as fh:
        had = os.path.join(bundle.zone, 'decor.svg')              # a drawn map's decor may have a class no role uses now
        place('style/tokens.css', LY.role_css(fh.read(), LY.without_styles(_read(had)) if os.path.exists(had) else ''))
    place('style/stencils.json', json_text({k: {n: v[n] for n in ('size_px', 'anchor_px', 'live', 'use') if n in v}
                                            for k, v in sizes.items() if k not in out}))
    for src in STENCIL_GALLERY if R.name in ('decorator', REVIEWER) else ():
        rel = f'style/{os.path.basename(src)}'
        shutil.copyfile(os.path.join(repo, src), os.path.join(folder, rel))
        placed[rel] = src
    if R.draws:
        os.makedirs(os.path.join(folder, 'gallery'))
    for rel, src in gallery_files(bundle.frame()['zone'], repo) if R.draws else []:
        if src == f'{GALLERY}/gallery.json':       # the captions; where each spot lies is for the script that cut it
            with open(os.path.join(repo, src), encoding='utf-8') as fh:
                doc = json.load(fh)
            from . import gallery as G         # only the captions of the spots placed: none from the zone drawn
            place(rel, json_text({'spots': [{k: v for k, v in s.items() if k not in ('at', 'size')}
                                            for s in doc['spots'] if G.zone_of(s['map']) != bundle.frame()['zone']]}))
            continue
        shutil.copyfile(os.path.join(repo, src), os.path.join(folder, rel))
        placed[rel] = src if src.startswith(GALLERY) else None
    place('exits.json', json_text(_px_exits(exits_doc(bundle, repo), bundle.frame(), repo)))
    brief.build(bundle, repo)                     # from the notes and trim as they are now
    link(brief.path(bundle), 'brief.md')
    from .extract import WALLS
    extracted = bundle.extract
    has_layers = os.path.isdir(extracted) and any(n.startswith('heightmap.') for n in os.listdir(extracted))
    if has_layers:
        for name in sorted(os.listdir(extracted)):
            if (name.startswith(IMAGES) or (R.name in ('decorator', REVIEWER) and name.startswith('water.'))
                    or (R.name in ('cartographer', REVIEWER) and name == WALLS)):
                link(os.path.join(extracted, name), name)
    # The level maps of SPEC 7 give way to the extracted layers: the height maps are committed, the texture maps cached.
    for d, level_maps in ((bundle.zone, 'heightmap.L'), (bundle.cache, 'texturemap.')):
        for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if d == bundle.zone and name == 'features.geojson':
                with open(os.path.join(d, name), encoding='utf-8') as fh:
                    place(name, json_text(LY.px_geojson(json.load(fh))))
            elif d == bundle.zone and name == 'walkable.geojson':         # the rooms' floors only (SPEC 22.8)
                with open(os.path.join(d, name), encoding='utf-8') as fh:
                    place(ROOMS, json_text(rooms_doc(json.load(fh))))
            elif (name.startswith(level_maps) and not has_layers):
                link(os.path.join(d, name), name)


def without_hand_work(path):
    """map.svg as text with every `.art` group (hand work kept from an older map, SPEC v1 9.4) the addon's hidden shapes
    (SPEC 41), the links to the paper sheet (SPEC 47) and the torn edge (SPEC 49) taken out, and how many `.art` groups held
    something. The reviewer judges mapgen's work only and never sees the old maps."""
    from lxml import etree
    from . import edge, paper, vectors
    root = edge.off(paper.flat(vectors.without(etree.parse(path, etree.XMLParser(huge_tree=True)).getroot())))
    held = 0
    for g in list(root.iter('{http://www.w3.org/2000/svg}g')):
        if (g.get('id') or '').endswith('.art'):
            held += len(g) > 0
            g.getparent().remove(g)
    return etree.tostring(root, encoding='unicode') + '\n', held


def _review_maps(bundle, folder, placed, repo='.'):
    """The reviewer's composed map (map.svg, no hand work), the same tinted by each shape's maker (roles.svg, for
    ximap's `roles`), and what the last map on origin/master had that this one has not (gone.md and its pictures,
    SPEC 27; information only, so a failure there only goes in the log)."""
    from . import compose
    from . import gone
    from .ximap_repo import role_svg
    text, _ = without_hand_work(os.path.join(bundle.zone, 'map.svg'))
    atomic_write(os.path.join(folder, 'map.svg'), text)
    placed['map.svg'] = None
    lab = os.path.join(bundle.zone, 'labels.json')
    labels = compose.read_labels(lab) if os.path.exists(lab) else []
    atomic_write(os.path.join(folder, 'roles.svg'), role_svg(os.path.join(folder, 'map.svg'), labels) + '\n')
    placed['roles.svg'] = None
    t0 = time.time()
    try:
        made = gone.place(bundle, folder, repo)
    except Exception as e:                        # the list blocks nothing
        bundle.log('gone-failed', t0, error=f'{type(e).__name__}:{e}'.replace(' ', '_')[:200])
        made = []
    placed.update(dict.fromkeys(made))
    if AL.is_one(bundle):
        from . import differs
        atomic_write(os.path.join(folder, differs.MD), differs.changes_text(bundle))
        of = os.path.join(type(bundle)(AL.original(bundle), bundle.repo).zone, 'map.svg')
        atomic_write(os.path.join(folder, 'original.svg'), without_hand_work(of)[0])
        placed.update({differs.MD: None, 'original.svg': None})


def gallery_files(zone, repo='.'):
    """[(rel in agent-in, repo path)]: gallery.json, each spot's pair and, when built, its texture triple; none from
    `zone`."""
    from . import gallery as G
    textures = G.textures_dir(repo)
    if not os.path.exists(os.path.join(repo, G.INDEX)):
        return []
    out = [('gallery/gallery.json', G.INDEX)]
    for spot in G.load(repo)['spots']:
        if G.zone_of(spot['map']) == zone:
            continue
        n = G.name_of(spot)
        out.append((f'gallery/{n}.webp', f'{GALLERY}/{n}.webp'))
        if os.path.exists(os.path.join(textures, f'{n}.texture.png')):
            out.append((f'gallery/{n}.texture.png', os.path.join(textures, f'{n}.texture.png')))
    return out


def parse_manifest(text):
    out = {}
    for line in text.splitlines():
        if line.startswith('#') or not line.strip():
            continue
        parts = line.split()
        out[parts[2]] = {'sha': parts[0], 'size': int(parts[1]), 'blob': parts[4] if len(parts) > 4 else None}
    return out


def read_manifest(folder):
    return parse_manifest(_read(os.path.join(folder, 'MANIFEST.txt')))


def pinned_source(R, rel):
    """The repository path a pinned sandbox file was copied from, or None for a placed file that is not a document."""
    for prefix, src in (('skill/', R.skill), ('style/stencils/', STENCILS), ('gallery/', GALLERY),
                        ('style-guide/', zonefile.GUIDE)):
        if rel.startswith(prefix):
            return f'{src}/{rel[len(prefix):]}'
    m = re.match(r'guides/(\w+)/(.+)$', rel)
    if m:
        return f'{SKILLS}/remapster-{m.group(1)}/{m.group(2)}'
    return dict([TERMS, *COMMON_DOCS, *((f'style/{os.path.basename(p)}', p) for p in STENCIL_GALLERY)]).get(rel)


def top_of(rel):
    return rel.split('/')[0] if '/' in rel else ''


def clear_torn(folder):
    """Remove what an mg that was stopped while it wrote a placed file left beside it (imgio.atomic_write's
    <name>.tmp<pid>), outside the agent's folders."""
    for d, dirs, files in os.walk(folder):
        if d == folder:
            dirs[:] = [n for n in dirs if n not in OWN and n != SG.GIT]
        for name in files:
            if re.search(r'.\.tmp\d+$', name):
                os.chmod(d, 0o755)
                osys.remove(os.path.join(d, name))


def verify(folder, repo='.', pin=True, man=None, role=None):
    """L11 (SPEC 9.1, 13): problems with the sandbox, [] when clean. Checks every manifest file is unchanged; copied
    documents match their pinned blob and, with `pin`, the committed version; no file outside the manifest and the
    writable folders; no art file anywhere (nor the checks' reference floor, but for the agent's own `svgq floor`
    export, floor.geojson, in its folders); and no trace of the art in the generated text files (manifest files that
    are not pinned documents). `man` and `role`: agent-in's manifest and role, before it writes MANIFEST.txt."""
    problems = []
    R = ROLES[role] if role else role_of(folder)
    man = read_manifest(folder) if man is None else man
    for rel, m in sorted(man.items()):
        p = os.path.join(folder, rel)
        if not os.path.exists(p):
            problems.append(f'{rel}: listed in MANIFEST.txt but missing')
            continue
        if sha(p) != m['sha']:
            problems.append(f'{rel}: changed since agent-in wrote it')
        if m['blob']:
            if git_blob(p) != m['blob']:
                problems.append(f'{rel}: does not match its pinned blob')
            src = pinned_source(R, rel)
            if pin and src is not None:
                repo_file = os.path.join(repo, src)
                c = committed_blob(repo_file) if os.path.exists(repo_file) else None
                if c != m['blob']:
                    problems.append(f'{rel}: not the committed version of {src} (commit it, then rerun agent-in)')
    grep = [rel for rel, m in man.items() if not m['blob'] and rel.endswith(TEXT)]
    zone = None
    if os.path.exists(os.path.join(folder, 'frame.json')):
        with open(os.path.join(folder, 'frame.json'), encoding='utf-8') as fh:
            zone = json.load(fh).get('zone')
    problems += _strays(folder, {*man, 'MANIFEST.txt'}, zone)
    problems += _git_strays(folder, zone)
    for rel in sorted(grep):
        if rel.endswith('.feedback.json') or rel == FINDINGS:     # signed by anyone: the leak check skips the `by` fields (SPEC 21)
            from .notes import leaks
            with open(os.path.join(folder, rel), encoding='utf-8') as fh:
                problems += [f'{rel}: {where[1:]}: "{m}"' for where, m in leaks(json.load(fh))]
            continue
        with open(os.path.join(folder, rel), encoding='utf-8', errors='replace') as fh:
            for n, line in enumerate(fh, 1):
                m = TRACES.search(line) and TRACES.search(EMBEDDED.sub(r'\1\2,', line))
                if m:
                    problems.append(f'{rel}:{n}: "{m.group(0)}" ({line.strip()[:80]})')
    return problems


def _git_strays(folder, zone):
    """L11 in the sandbox's repository (sandgit): an art file, the checks' floor or a gallery example of the zone
    under .git/ or anywhere in its history (a deleted file stays there), and a .git that is not its own."""
    why = SG.foreign(folder)
    if why:
        return [f'{SG.GIT}: {why}, not the sandbox\'s own repository']
    if not SG.has_repo(folder):
        return []
    names = [os.path.relpath(os.path.join(d, n), folder).replace(os.sep, '/')
             for d, _, files in os.walk(os.path.join(folder, SG.GIT)) for n in files]
    out = [f'{p[0]}: {p[1]}' for p in _bad_names(names, zone)]
    out += [f'{rel} (in the {SG.GIT} history): {what}' for rel, what in _bad_names(SG.history_names(folder), zone,
                                                                                   writable=True)]
    return out


def _bad_names(rels, zone, writable=False):
    """[(rel, why)] of the paths whose names L11 refuses anywhere: art, the checks' floor (but the agent's own
    floor.geojson in its folders, or anywhere with `writable`), a gallery example of the zone."""
    out = []
    for rel in rels:
        name = rel.rsplit('/', 1)[-1]
        if name == 'art.png' or any(d in rel for d in DRAWN) or name.startswith('art.'):
            out.append((rel, 'an art file'))
        if name in WITHHELD and not (name == 'floor.geojson' and (writable or top_of(rel) in OWN)):
            out.append((rel, 'the checks\' reference floor'))
        if rel.startswith('gallery/') and name != 'gallery.json' and zone is not None:
            from . import gallery as GA
            if GA.from_zone([name], zone):
                out.append((rel, f'a gallery example from the zone being drawn ({zone})'))
    return out


def _strays(folder, listed, zone, skip=()):
    """Problems with the files of a sandbox that agent-in did not place (`listed`), and with their names: art, the
    checks' floor, a gallery example of the zone being drawn. `skip`: what the refresh at work removes."""
    problems = []
    for d, dirs, files in os.walk(folder):
        dirs[:] = [x for x in dirs if x != '__pycache__'    # Python's bytecode of ximap.py, imported by a scratch script
                   and not (d == folder and x == SG.GIT)]     # the sandbox's own repository (sandgit)
        for name in files:
            rel = os.path.relpath(os.path.join(d, name), folder).replace(os.sep, '/')   # as MANIFEST.txt spells it
            if rel == 'MANIFEST.txt' or rel in skip and rel not in listed:
                continue
            if name == 'art.png' or any(d in rel for d in DRAWN) or name.startswith('art.'):
                problems.append(f'{rel}: an art file in the sandbox')
            if name in WITHHELD and not (name == 'floor.geojson' and top_of(rel) in OWN):
                problems.append(f'{rel}: the floor is the checks\' reference only, never in a sandbox')
            if rel.startswith('gallery/') and name != 'gallery.json':
                from . import gallery as G
                if zone is not None and G.from_zone([name], zone):
                    problems.append(f'{rel}: a gallery example from the zone being drawn ({zone})')
            if rel not in listed and rel.split('/')[0] not in OWN:
                problems.append(f'{rel}: not placed by agent-in')
    return problems


def _outputs_sha(folder, R):
    return '+'.join(sha(p) if os.path.exists(p) else '-' for p in (os.path.join(folder, 'out', n) for n in R.outputs))


def take_out(bundle, repo='.', role='cartographer'):
    """agent-out: once the sandbox is clean (`verify`, L11), the role's outputs to zones/, with its findings and the
    run recorded in its status file (SPEC 21). The cartographer's and the decorator's are taken as they are: no
    software check decides on a drawing. The surveyor's trim must pass `extract cover` first, and is replayed
    (`extract build`) once copied; a cover failure copies nothing, is recorded in its status file (review.fail) and
    the coordinator decides, rerun or accept (`mapgen next`, `mapgen accept`, SPEC 22.7). A sandbox that fails L11 is
    refused outright: a leak is never accepted."""
    t0 = time.time()
    R = ROLES[role]
    folder = folder_of(bundle, role)
    from . import session as SN
    clear_torn(folder)
    left = SG.commit(folder, f'agent-out: what the {role} left after r'      # first: whatever agent-out says
                    f'{(SN.last_run(bundle, role) or {}).get("round", 0)}')
    if left:
        bundle.log('git', t0, role=role, s=left[0], commit=left[1] or '-')
    main = os.path.join(folder, 'out', R.outputs[0])
    if not os.path.exists(main):
        gone = SN.refresh_state(bundle, role).get('deleted', [])          # by an editor, in zones/: the rest is taken
        if R.outputs[0] not in gone or not any(os.path.exists(os.path.join(folder, 'out', n)) for n in R.outputs):
            raise SystemExit(f'{main}: nothing to take out')
    clear_torn(folder)
    problems = verify(folder, repo, pin=False)
    if problems:
        raise SystemExit(f'{folder}: the sandbox fails L11, nothing copied:\n  ' + '\n  '.join(problems))
    if role == REVIEWER:
        return _take_review(bundle, folder, t0)
    _people_first(bundle, folder, R, repo)        # before a long check; again just before the copy (_copy_out)
    back = _by_hand_back(bundle, folder, R)
    _parses(bundle, folder, R, repo)
    not_drawn = _stairs_or_doors_found(folder, R)
    handed = _read_handed(bundle, folder)
    measured = {}                                 # the surveyor's cover, for the replay of the same trim
    errors, summary = role_check(bundle, folder, R, repo, measured)
    if errors:
        from . import review
        f = review.fail(bundle, role, errors, f'agent-out refused the attempt: {summary}',
                        outputs=_outputs_sha(folder, R))
        _ran(bundle, role, t0, ok=False, failed=f['id'])
        bundle.log('agent-out', t0, role=role, failed=f['id'], errors=len(errors))
        raise SystemExit(f'{bundle.map}: {summary}; nothing copied. Recorded as {f["id"]} in {role}.status.json: the '
                         f'coordinator reruns or accepts it, `mapgen next {bundle.map}` gives both commands')
    copied = _copy_out(bundle, folder, R, handed, lambda took: f'{summary}; agent-out took {took} into zones/', repo=repo,
                       measured=measured)
    if not_drawn:
        from . import session as SN
        SN.update_run(bundle, role, not_drawn=not_drawn)
    if back:
        SN.update_run(bundle, role, put_back=back)
    _ran(bundle, role, t0, ok=True)               # first: the log says the run is over
    bundle.log('agent-out', t0, role=role, copied=','.join(copied), handoff=len(handed.handoff or ()),
               not_drawn=len(not_drawn), put_back=len(back),
               replies=len(handed.replies) if isinstance(handed.replies, list) else 0)
    return copied


def took_line(bundle, role, copied):
    """What agent-out prints once it took a role's outputs: for the surveyor also the check's summary, as its status
    file's history has it (the cover shares, and the floor marked as not floor)."""
    from . import notes as N
    from . import session as SN
    said = f'copied {", ".join(copied) or "nothing"} to zones/'
    back = (SN.last_run(bundle, role) or {}).get('put_back')
    said += f'; put back what an editor did by hand: {"; ".join(back)}' if back else ''
    hist = N.status(bundle, role).get('history') if role == 'surveyor' else None
    return f'{said}; {hist[-1]["what"]}' if hist else said


def _by_hand_back(bundle, folder, R):
    """What an editor edited or removed on the map goes back into out/ as zones/ has it, whatever the role made of it (SPEC 50). Returns a line
    for each; they go in the run (`put_back`) for the role's next round."""
    from . import byhand
    out = []
    for name in R.outputs:
        p = os.path.join(folder, 'out', name)
        new = AL._read(p)
        if new is None:
            continue
        data, said = byhand.put_back(name, AL._read(os.path.join(bundle.zone, name)), new)
        if data != new:
            atomic_write(p, data)
        out += said
    return out


def _parses(bundle, folder, R, repo='.'):
    """Refuse outputs that do not parse, that use an id twice, or that the next agent-in could not read, with the parser's words."""
    bad = []
    with open(os.path.join(repo, TOKENS_CSS), encoding='utf-8') as fh:
        css = fh.read()
    for name in R.outputs:
        p = os.path.join(folder, 'out', name)
        if not os.path.exists(p):
            continue
        with open(p, 'rb') as fh:
            data = fh.read()
        try:
            if name.endswith('.svg'):
                double = svgpatch.twice(data)
                if double:
                    raise ValueError(f'the id {", ".join(double)} is there twice; every id must be used once')
            else:
                json.loads(data.decode('utf-8'))
            _as_placed(R, name, data, css, repo)
            if name == 'labels.json':
                from .compose import label_problems
                bad += [f'out/{name}: {p}' for p in label_problems(json.loads(data.decode('utf-8')), bundle,
                                                                        repo, looks=False)]
        except (Exception, SystemExit) as e:      # whatever it stumbles on, the agent gets to read it
            bad.append(f'out/{name}: {e or type(e).__name__}')
    if bad:
        raise SystemExit(f'{folder}: an output does not parse, nothing copied:\n  ' + '\n  '.join(bad))


def stairs_or_doors(path, kind):
    """The names of what drawing.svg or decor.svg (`kind` drawing or decor) draws that compose leaves out: every shape on
    a `doors` layer (a data-layer in the area layout, a group in the layer layout), in the drawing on `stairs` too, a
    door symbol or the stairs stencil anywhere, and a tread outside the decor's `stairs`."""
    from lxml import etree
    root = LY.read(path, kind).root
    out = []
    for g in root:
        if not isinstance(g.tag, str) or etree.QName(g).localname != 'g':
            continue
        for c in (c for c in g if isinstance(c.tag, str) and etree.QName(c).localname not in ('desc', 'title')):
            stairs = g.get('id') == 'stairs'
            if g.get('id') in LY.DECOR_DROPPED or stairs and kind == 'drawing':
                out.append(f'{c.get("id") or "<" + etree.QName(c).localname + ">"} ({g.get("id")})')
                continue
            for el in (x for x in c.iter() if isinstance(x.tag, str)):
                href = el.get('href') or el.get(f'{{{LY.XLINK}}}href') or ''
                cls = set((el.get('class') or '').split())
                if href in ('#rm-door', '#rm-stairs') or not stairs and cls & {'rm-m-step', 'rm-s-step', 'rm-m-stair', 'rm-s-stair'}:
                    what = 'a door symbol' if href == '#rm-door' else 'a stair'
                    out.append(f'{el.get("id") or c.get("id") or "<" + etree.QName(el).localname + ">"} ({what})')
    return out


def _stairs_or_doors_found(folder, R):
    """A line for each of drawing.svg and decor.svg that draws door symbols, or stairs where none belong, naming each shape. A report, not
    a refusal (the owner, 2026-12-20): agent-out takes the files, compose skips the shapes, and the lines go in the
    run (`not_drawn`) for the role's next round and for the reviewer."""
    out = []
    for name, kind in (('drawing.svg', 'drawing'), ('decor.svg', 'decor')):
        p = os.path.join(folder, 'out', name)
        if name not in R.outputs or not os.path.exists(p):
            continue
        found = stairs_or_doors(p, kind)
        if found:
            more = f' and {len(found) - 80} more' if len(found) > 80 else ''
            out.append(f'{name}: {len(found)} shapes of door symbols, or of stairs outside the decor\'s `stairs` '
                       f'layer, which compose leaves out: {", ".join(found[:80])}{more}')
    return out


def is_stale(refusal):
    """Whether agent-out refused because zones/ changed under the agent (an editor's edit): a refresh settles it."""
    return STALE in refusal or WINS in refusal


def _people_first(bundle, folder, R, repo='.'):
    """Refuse an agent-out that would write over an editor's edit: an output that changed in zones/, or went, since the
    refresh (session.baseline; a sandbox with no record: that is no longer what agent-in placed). Nothing is copied;
    the agent's versions are kept in previous/r<k>/out/ too, and the message names both files."""
    from . import session as SN
    clash, man = [], read_manifest(folder)
    k = (SN.last_run(bundle, R.name) or {'round': -1})['round']
    for name in R.outputs:
        p, z = os.path.join(folder, 'out', name), os.path.join(bundle.zone, name)
        known, at = SN.baseline(bundle, R.name, name)
        if not os.path.exists(p):
            continue
        theirs = 'theirs'
        if not os.path.exists(z):
            same, theirs = not known or at is None, 'deleted there'
        else:
            with open(z, 'rb') as fh:
                data = fh.read()
            with open(p, 'rb') as fh:
                if blob_of(data) == blob_of(AL.stored(bundle, name, fh.read())):
                    continue
            if known:
                same = blob_of(data) == at
            else:
                with open(os.path.join(repo, TOKENS_CSS), encoding='utf-8') as fh:
                    same = name in man and sha_of(_as_placed(R, name, data, fh.read(), repo)) == man[name]['sha']
        if not same:
            clash.append(f'{z} ({theirs}) and {os.path.join(folder, _keep_out(folder, name, k))} (the {R.name}\'s)')
    if clash:
        raise SystemExit(
            f'{bundle.map}: an editor changed the {R.name}\'s output in zones/ since its sandbox was refreshed; {WINS}, '
            'nothing copied:\n  ' + '\n  '.join(clash) + f'\nRun `mapgen agent-in {bundle.map} --role {R.name}` '
            f'(out/ follows zones/, the {R.name}\'s version stays in previous/), then resume the {R.name} with the new '
            f'{os.path.join(folder, START)}')


def _ran(bundle, role, t0, **kw):
    """agent-out's line in run.json: the run's end and agent-out's time and result."""
    from . import session as SN
    SN.update_run(bundle, role, end=SN.now(), agent_out={'s': round(time.time() - t0, 1), **kw})
    SN.step(bundle, 'agent-out', t0, role=role)


def role_check(bundle, folder, R, repo='.', keep=None):
    """([error lines], summary) of the role's check on its sandbox outputs: extract cover on the surveyor's trim.
    The other roles have no check: ([], a summary). `keep`: as extract.cover_all's."""
    if R.name != 'surveyor':
        return [], 'sandbox clean'
    from . import extract
    trim = extract.read_trim(bundle, os.path.join(folder, 'out', R.outputs[0]))
    try:
        _, report, _ = extract.cover_all(bundle, trim=trim, keep=keep)
    except Exception:
        from .extract_tools import check_trim
        bad = check_trim(trim)
        if not bad:                               # not the trim's form: advance hands on the crash
            raise
        raise SystemExit(f'{folder}: out/{R.outputs[0]} is not a trim, nothing copied:\n  ' + '\n  '.join(bad)) from None
    from .notfloor import taken
    shares = ', '.join(f"{x['layer']} {x['visible_share']:.3f}" for x in report['layers'])
    out = taken(report)                           # a room marked as not floor no longer counts as poorly shown: say so
    out = f'; {out}' if out else ''
    if report['passed']:
        return [], (f"extract cover passed ({shares}; all floor {report['overall']['visible_share']:.3f}){out}")
    errors = [f"cover: trim {x['layer']} shows {x['visible_share']:.3f} of its floor (goal {report['goal']})"
              for x in report['layers'] if x['visible_share'] < report['goal']]
    if report['overall']['visible_share'] < report['goal']:
        errors.append(f"cover: all trims show {report['overall']['visible_share']:.3f} of the floor (goal "
                      f"{report['goal']})")
    return errors, f'extract cover fails ({shares}){out}'


def _copy_out(bundle, folder, R, handed, what, accepted=None, repo='.', measured=None):
    """The role's outputs from out/ to zones/ (read-only copies), the surveyor's trim replayed, its answers added to
    findings.json, its notes checked in, the run recorded with its handoff (notes.record_run, with `accepted` when the
    coordinator let a failure through) and the open review loop told.
    `what` gives the history line from the names copied; `measured`, the trim's cover as role_check just took it. Returns
    the names."""
    from . import notes as N
    from . import review
    handoff = handed.handoff
    if handoff and R.draws and LY.px_folder(folder):          # their boxes and words are in px (layout.units_box)
        handoff = [{**f, 'units': 'px'} for f in handoff]
    _people_first(bundle, folder, R, repo)
    copied, was = [], _zones_blobs(bundle, R)
    for name in R.outputs:
        p = os.path.join(folder, 'out', name)
        if os.path.exists(p):
            with open(p, 'rb') as fh:
                data = AL.stored(bundle, name, fh.read())
            dst = os.path.join(bundle.zone, name)
            tmp = f'{dst}.tmp{os.getpid()}'
            with open(tmp, 'wb') as fh:
                fh.write(data)
            os.chmod(tmp, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
            osys.replace(tmp, dst)
            copied.append(name)
    AL.ready(bundle)                              # what git keeps of an alternate's drawing and decor
    from . import session as SN
    took = {n: git_blob(os.path.join(bundle.zone, n)) for n in copied}
    SN.took(bundle, R.name, took, outputs_changed=[n for n in copied if took[n] != was[n]])
    if R.name == 'surveyor':
        from . import extract
        extract.build(bundle, measured=measured)
    _take_replies(bundle, folder, R, handed)
    check_in_report(bundle, folder, R)
    N.record_run(bundle, R.name, what(', '.join(copied)), handoff, accepted=accepted)
    SN.update_run(bundle, R.name, **handed.taken)      # last: what a stop before this left unsaved is still new
    review.step_done(bundle, R.name)              # a fix of the open review loop, if there is one (SPEC 27)
    return copied


def accept(bundle, role, failure, accepted, repo='.'):
    """`mapgen accept` for a role: the failed attempt still in its sandbox (out/ as it was when agent-out recorded
    `failure`) goes to zones/ as agent-out would have taken it, with the accept recorded. Returns the files copied."""
    t0 = time.time()
    R = ROLES[role]
    folder = folder_of(bundle, role)
    if not os.path.exists(os.path.join(folder, 'out', R.outputs[0])):
        raise SystemExit(f'{folder}: out/ holds no {R.outputs[0]}: the failed attempt is gone, nothing to accept')
    if failure.get('outputs') and _outputs_sha(folder, R) != failure['outputs']:
        raise SystemExit(f'{folder}: out/ changed since agent-out recorded {failure["id"]}: run agent-out again, then '
                         'accept what it records')
    problems = verify(folder, repo, pin=False)
    if problems:
        raise SystemExit(f'{folder}: the sandbox fails L11, a leak is never accepted:\n  ' + '\n  '.join(problems))
    back = _by_hand_back(bundle, folder, R)
    _parses(bundle, folder, R, repo)
    copied = _copy_out(bundle, folder, R, _read_handed(bundle, folder),
                       lambda took: f'accepted by {accepted["by"]} with {len(failure["errors"])} errors '
                                    f'({failure["id"]}): {accepted["why"]}; took {took} into zones/', accepted, repo=repo)
    bundle.log('accept', t0, role=role, failure=failure['id'], copied=','.join(copied))
    from . import session as SN
    SN.update_run(bundle, role, accepted=failure['id'], **({'put_back': back} if back else {}))
    return copied


def _take_review(bundle, folder, t0):
    """agent-out for the reviewer (SPEC 27): its round (out/review-delta.json) merged into the map's findings.json and
    recorded as a review of the open loop (review.take), and the findings as they then stand kept in the run's review/ folder. What the merge skipped or
    has to say goes into run.json, for the reviewer's next round message. Returns the roles with open findings to fix."""
    from . import findings as F
    from . import review
    sent = os.path.join(folder, 'out', F.DELTA)
    try:
        delta = json.loads(_read(sent))
    except ValueError as e:
        raise SystemExit(f'{sent}: not JSON: {e}') from None
    if not isinstance(delta, dict):
        raise SystemExit(f'{sent}: want an object, {{"format": "{F.DELTA_FORMAT}", "new": [...], "changes": [...], '
                         '"remarks": {...}, "summary": "..."}, not a list: nothing taken')
    asked = json.loads(_read(os.path.join(folder, review.ROUND)))
    from . import session as SN
    from .advance import in_flight
    rnd = review.taken(bundle, asked) if (in_flight(bundle) or [None])[0] == REVIEWER else None
    if rnd:                                       # stopped after the review was recorded: only the rest is left
        last = F.load(bundle)['rounds'][-1]
        return _review_taken(bundle, asked, rnd, {'report': (SN.last_run(bundle, REVIEWER) or {}).get('report', []),
                                                  'skipped': last.get('skipped', [])}, t0)
    now = review.round_doc(bundle, check=False)
    if (now['loop'], now['review']) != (asked['loop'], asked['review']):
        raise SystemExit(f'{folder}: this sandbox is for loop {asked["loop"]} r{asked["review"]}, but what is '
                         f'due is loop {now["loop"]} r{now["review"]}; {STALE}')
    if now['reviewed'] != asked['reviewed']:
        changed = sorted(k for k in set(now['reviewed']) | set(asked['reviewed'])
                         if now['reviewed'].get(k) != asked['reviewed'].get(k))
        raise SystemExit(f'{bundle.map}: {", ".join(changed)} changed in zones/ since agent-in: the review is of an '
                         f'older map; {STALE}')
    said = json.dumps([delta.get(k) for k in ('remarks', 'summary')], ensure_ascii=False)
    unsaid = [n for n in asked['new_remarks'] if n.split(':', 1)[1] not in said]
    if unsaid:
        raise SystemExit(f'{sent}: say for each remark to check whether the map follows it (in `remarks`); not named: '
                         f'{", ".join(unsaid)}')
    told = {}
    rnd = review.take(bundle, delta, asked['reviewed'], notes=asked.get('remarks'), told=told)
    return _review_taken(bundle, asked, rnd, told, t0)


def _review_taken(bundle, asked, rnd, told, t0):
    """What agent-out does once a review is recorded; run again when it was stopped on the way."""
    from . import findings as F
    from . import review
    os.makedirs(bundle.review, exist_ok=True)
    stem = os.path.join(bundle.review, f'loop-{asked["loop"]}-r{asked["review"]}')
    atomic_write(stem + '.md', F.render(F.load(bundle)))
    atomic_write(stem + '.json', json_text(rnd['findings']))
    back = [a for a in review.AGENTS if rnd['sent_back'] and any(f['role'] == a for f in rnd['findings'])]
    from . import session as SN
    SN.update_run(bundle, REVIEWER, report=told['report'], skipped=told['skipped'])
    check_in_report(bundle, folder_of(bundle, REVIEWER), ROLES[REVIEWER])
    _ran(bundle, REVIEWER, t0, ok=True, findings=len(rnd['findings']), sent_back=rnd['sent_back'])
    bundle.log('agent-out', t0, role=REVIEWER, findings=len(rnd['findings']), sent_back=rnd['sent_back'])
    return back


@dataclass(frozen=True)
class Handed:
    """What a role left beside its outputs: `replies` as it wrote them (None: no file; agent-out reports, it refuses
    none), `handoff` checked (None: it says nothing new about one, so the last recorded stands), and the shas of the two
    files as run.json keeps them."""
    replies: object = None
    handoff: object = None
    taken: dict = field(default_factory=dict)


def _json_of(p):
    try:
        return json.loads(_read(p))
    except ValueError as e:                       # not UTF-8 counts too
        raise SystemExit(f'{p}: does not parse, nothing copied: {e}') from None


def _read_handed(bundle, folder):
    """out/replies.json and out/handoff.json. SystemExit when one does not parse, or the handoff is not right.

    A handoff.json the role wrote is its whole handoff: an empty list takes every one back. One left as mg seeded it or
    as an earlier round's agent-out took it says nothing."""
    from . import findings as F
    from . import session as SN
    rep, hand = (os.path.join(folder, 'out', n) for n in (REPLIES, HANDOFF))
    replies, handoff = (_json_of(p) if os.path.exists(p) else None for p in (rep, hand))
    F.load(bundle)                                # a broken file stops here, before anything is copied
    taken = {k: sha(p) if os.path.exists(p) else None
             for k, p in (('replies_taken', rep), ('handoff_taken', hand))}
    if handoff is not None:
        handoff = _check_handoff(handoff, hand)
        last = next((e.get('handoff_taken') or e.get('handoff_seeded') for e in SN.runs(bundle, role_of(folder).name)[::-1]
                     if e.get('handoff_taken') or e.get('handoff_seeded')), None)
        if last == taken['handoff_taken']:        # as the newest run that took, or seeded, the file left it
            handoff = None
    return Handed(replies, handoff, taken)


def _check_handoff(entries, p):
    """The handoff entries, checked: a list, each with an id, a text, and if it has them a `for` (roles, the reviewer or
    the editor; made a list) and an `applies_to` object (the brief and the sheets read its keys), and no trace of the art
    outside the `by` fields. SystemExit on a problem."""
    from . import notes as N
    from .looked import is_box
    if not isinstance(entries, list) or any(not (isinstance(f, dict) and isinstance(f.get('id'), str) and f['id']
                                                 and isinstance(f.get('text'), str) and f['text']) for f in entries):
        raise SystemExit(f'{p}: want a list of entries, each with an id and a text')
    readers, out = N.NOTE_ROLES + (N.EDITOR,), []
    for f in entries:
        if not isinstance(f.get('applies_to', {}), dict):
            raise SystemExit(f'{p}: {f["id"]}: applies_to must be an object such as {{"box": [u0, v0, u1, v1]}}, '
                             f'{{"sub_area": 456}} or {{"feature": "_6j0"}}')
        if 'box' in f.get('applies_to', {}) and not is_box(f['applies_to']['box']):
            raise SystemExit(f'{p}: {f["id"]}: the box must be four numbers, [u0, v0, u1, v1] in px')
        if not isinstance(f.get('meant', False), bool):          # a slip in a mark holds up no hand-in
            print(f'agent-out: handoff {f["id"]}: "meant" counts only as true, without quotes: taken as not meant')
            f = {k: v for k, v in f.items() if k != 'meant'}
        to = f.get('for')
        to = [to] if isinstance(to, str) else to
        if to is not None and not (isinstance(to, list) and all(x in readers for x in to)):
            raise SystemExit(f'{p}: {f["id"]}: for must name one or more of {", ".join(readers)}')
        out.append({**{k: v for k, v in f.items() if k != 'for'}, **({'for': to} if to else {})})
    bad = N.leaks(out)
    if bad:
        raise SystemExit(f'{p}: {bad[0][0]}: "{bad[0][1]}": it reaches later sessions and must not draw on the art')
    return out


def _take_replies(bundle, folder, R, handed):
    """The role's answers into findings.json, as answers to its latest review; what was not taken or not answered goes
    into run.json, for the role's next round message."""
    from . import findings as F
    from . import review
    from . import session as SN
    doc = F.load(bundle)
    if not doc['findings'] and handed.replies is None:
        return
    before = F.text(doc)
    report = F.add_replies(doc, R.name, handed.replies, *F.latest(doc), zone=review.zone_round(bundle))
    if F.text(doc) != before:
        F.save(bundle, doc)
    SN.update_run(bundle, R.name, report=report)


def checked_in(bundle, role):
    """Where the role's own notes are kept with the map: reports/<role>.md."""
    return os.path.join(bundle.zone, 'reports', f'{role}.md')


def check_in_report(bundle, folder, R):
    """agent-out: out/report.md to reports/<role>.md, committed with the map, for the role's next run. What may not enter
    a sandbox is blanked: these notes are no reason to refuse the work."""
    p = os.path.join(folder, 'out', REPORT)
    if not os.path.isfile(p):
        return
    with open(p, encoding='utf-8', errors='replace') as fh:
        text = TRACES.sub('[...]', fh.read())
    dst = checked_in(bundle, R.name)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    atomic_write(dst, text)
