"""The agents' sandboxes (SPEC.md 9.1, 9.2, 19, 21): `agent-in` fills a role's folder with exactly the files the agent
may see, `agent-out` takes its outputs into zones/ once its check passes, and `verify` is criterion L11 (the agent never
saw the art). Each role (ROLES, SPEC 18) has its folder in the map's run folder,
<work root>/runs/<zone>/map<N>/ (bundle.work_root): the surveyor survey-in/, the
cartographer agent-in/, the decorator decor-in/.

Every sandbox holds:
- skill/: the role's skill, the files of .claude/skills/remapster-<role>/ (SPEC 21), copies pinned by their git blob,
  which must equal the committed version;
- the role's notes (<role>.notes.json, SPEC 18), copied from zones/, so people can edit them while the sandbox stands;
- frame.json without the check settings (`params.art_style`, `params.client_style`); for the drawing roles in px;
- the game map (gamemap.webp and its sidecar, from the map's cache folder);
- svgq.py from tools/mapgen/agent/ (the SVGs by element, SPEC 28), pinned like the skill.

The surveyor's also holds its previous trim.json, if any. The cartographer and the decorator build their SVGs on one
canvas of 2048 x 2048 px, so every position in their sandboxes is in px (SPEC 25): the copies of the data here are
converted from map units, and so is a drawing from before that. Their sandboxes also hold:
- ximap.py (the viewer, SPEC 26), measure.py and svgq.py from tools/mapgen/agent/, style/ (style-sheet.md and assets/stencils/), pinned like the skill,
  tokens.css with the px classes only, and stencils.json, each stencil's size and anchor;
- exits.json (the ornament file's entries whose rule starts with `exit.`: no manual entries, no overrides, no agent
  labels; each anchor in px) and brief.md, which agent-in regenerates in the run folder and hardlinks;
- features.geojson (RID boxes and markers) and the texture and height map of each extracted layer
  (the replay of trim.json in the map's cache folder, Bundle.extract, SPEC 16; a map with no extraction gets the level
  maps of SPEC 7 instead), with sidecars. Not walkable.geojson, edges.geojson or extract/floor.geojson: the floor is the checks' reference only (SPEC 9.1, 18);
- gallery/: the wall-simplification examples of docs/mapgen/gallery (pinned like the style files) and their
  texture-map triples from <work root>/cache/gallery, leaving out every spot from the zone being drawn (SPEC 9.5);
- the cartographer: its previous drawing.svg, or the prepared file to start from (layout.prepared: the canvas, the
  styles and an empty group per room; nothing drawn), and walls.svg, the wall lines traced from each layer's trimmed
  geometry (extract/walls.svg, SPEC 30), when the replay has one;
- the reviewer: in previous/, the drawing.svg, decor.svg and labels.json its last sandbox held (what the last review
  saw), when there was one, for `svgq diff`;
- after `agent-in --from-failed` (a send-back after agent-out refused the attempt, SPEC 22): the failed attempt's outputs
  in place of the previous ones, and previous/ with its notes.md, findings.json and last check report;
- the decorator: the approved drawing.svg (its input, never its output), the water seen from
  above (extract/water.webp, SPEC 23) when there is any, and its previous decor.svg and labels.json, or prepared ones
  (the canvas with the drawing's areas, no labels).

Every sandbox also holds wrappers that work from any folder (SPEC 29): `mg` (mapgen), `mgpy` (Python with every
package the pipeline uses, for scratch scripts) and, beside a ximap.py, `xi` (ximap); `.cmd` files on Windows.

Every placed file is read-only (the wrappers read and run). The images are hardlinks (copies on Windows, or across file systems), so their
originals are read-only too; every writer replaces files by rename, so that is safe. out/, scratch/, views/ and preview/ are the agent's;
out/ starts with a writable copy of each output the role starts from (`# seeded:` in MANIFEST.txt), which the agent
edits in place. The role's check (drawcheck or
decorcheck) writes <check>.json and <check>.md beside them and appends one line per run to <check>.log;
`compose --preview` appends one line per run to preview.log. MANIFEST.txt names the role and lists each placed file
with its hash; `verify` rechecks the hashes and the pins, looks for art files, greps every generated text file for the
art's traces, and enforces the drawing roles' process (SPEC 9.3, 19): at most ROUNDS check runs, at most PREVIEWS
previews per round, and no scratch script that calls the checks around their logs. Tracing is allowed (SPEC 22).

Besides its main outputs, a role may leave out/findings.json, a list of findings that agent-out merges into its status
file with the run's history entry. Roles hand facts forward as findings, never as notes: notes are for people only, and
the brief gives the later roles the earlier ones' findings (SPEC 21).
"""
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import time
from dataclasses import dataclass

from . import layout as LY
from .imgio import atomic_write, json_text

SKILLS = '.claude/skills'
WRITABLE = ('out', 'scratch', 'views', 'preview')
STENCILS = 'assets/stencils'
SVGQ = ('svgq.py', 'tools/mapgen/agent/svgq.py')         # every role's: the SVGs by element (SPEC 28)
COMMON_DOCS = [('ximap.py', 'tools/mapgen/agent/ximap.py'), ('measure.py', 'tools/mapgen/agent/measure.py'), SVGQ,
               ('style/style-sheet.md', 'docs/style/style-sheet.md')]
TOKENS, TOKENS_CSS = 'docs/style/tokens.json', 'docs/style/tokens.css'
WITHHELD = ('walkable.geojson', 'edges.geojson', 'floor.geojson')     # the checks' reference: never in a sandbox
GALLERY = 'docs/mapgen/gallery'
IMAGES = ('heightmap.', 'texturemap.', 'gamemap.')
CHECK_PARAMS = ('art_style', 'client_style')
ROUNDS = 3                                  # check runs a drawing role may make (its skill, SPEC 9.3)
PREVIEWS = 3                                # `compose --preview` runs per round (SPEC 19)
PREVIEW_LOG = 'preview.log'
FINDINGS = 'findings.json'                  # an optional output of every role: findings for its status file (SPEC 21)
PREVIOUS = 'previous'                       # agent-in --from-failed: the failed attempt's notes, findings, check report
WRAPPERS = {'mg': 'mapgen from any folder, through the repository\'s mg',
            'mgpy': 'Python with every package the pipeline uses, from any folder',
            'xi': 'this sandbox\'s ximap, from any folder'}
LINK = os.name != 'nt'                      # Windows: copies, so no read-only flag reaches a file in zones/

# What each role reads from the map's folder in zones/ (SPEC 21): its approval records these files' git blobs, and the
# role is stale when one changes. The data stages' committed outputs, and the surveyor's: trim.json stands for its
# replay (the extracted layers, the floor nobody walks, the water), rebuilt from it in the map's cache folder.
DATA = ('frame.json', 'walkable.geojson', 'edges.geojson', 'features.geojson')
SURVEYED = ('trim.json',)


@dataclass(frozen=True)
class Role:
    """A pipeline agent (SPEC 18, 21): its sandbox folder in the map's run folder, its check (whose runs are its
    rounds, for the roles that draw), the outputs agent-out copies from out/ to zones/, `made` (the zones/ files an
    approval of the role records: its outputs and what agent-out builds from them), `reads` (the zones/ files whose
    blobs its approval records as inputs), and `inputs` (files it needs from zones/, hardlinked)."""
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
        return f'{self.name}.notes.json'

    @property
    def log(self):
        return f'{self.check}.log'

    @property
    def check_out(self):
        return ((f'{self.check}.json', f'{self.check}.md', f'{self.check}-details.md', self.log, PREVIEW_LOG)
                if self.draws else ())

    def docs(self, repo='.'):
        """[(rel in the sandbox, repo path)]: the pinned documents."""
        root = os.path.join(repo, self.skill)
        skill = [(f'skill/{n}', f'{self.skill}/{n}') for n in sorted(os.listdir(root))
                 if os.path.isfile(os.path.join(root, n))]
        if self.name == REVIEWER:                 # the viewer, the style, and the rules of the roles it reviews
            rules = [(f'rules/{r}/{n}', f'{SKILLS}/remapster-{r}/{n}') for r in RULES
                     for n in sorted(os.listdir(os.path.join(repo, SKILLS, f'remapster-{r}')))
                     if n.endswith('.md') and n != 'SKILL.md']
            return skill + [d for d in COMMON_DOCS if d[0] != 'measure.py'] + rules
        return skill + (COMMON_DOCS if self.draws else [SVGQ])

    @property
    def in_px(self):
        """Whether the sandbox is in px of the 2048 px map (SPEC 25): the drawing roles' and the reviewer's."""
        return self.draws or self.name == REVIEWER


ROLES = {'surveyor': Role('surveyor', 'survey-in', 'cover', ('trim.json',), SURVEYED,
                          ('surveyor.notes.json', 'frame.json', 'walkable.geojson', 'features.geojson'), draws=False),
         'cartographer': Role('cartographer', 'agent-in', 'drawcheck', ('drawing.svg',), ('drawing.svg',),
                              ('cartographer.notes.json',) + DATA + SURVEYED),
         'decorator': Role('decorator', 'decor-in', 'decorcheck', ('decor.svg', 'labels.json'),
                           ('decor.svg', 'labels.json'), ('decorator.notes.json', 'drawing.svg') + DATA + SURVEYED,
                           inputs=('drawing.svg',))}
REVIEWER = 'reviewer'
RULES = ('surveyor', 'cartographer', 'decorator')
# The reviewer (SPEC 27): what it may see of the map's folder, besides the brief, the pictures and the game map.
REVIEW_NOTES = tuple(f'{r}.notes.json' for r in RULES + (REVIEWER,))
REVIEW_FILES = ('map.svg', 'drawing.svg', 'decor.svg', 'labels.json')
REVIEWED = ('drawing.svg', 'decor.svg', 'labels.json')    # kept in previous/ when the reviewer's sandbox is refilled
ROLES[REVIEWER] = Role(REVIEWER, 'review-in', 'review', ('findings.json', 'review.md'), (),
                       REVIEW_NOTES + REVIEW_FILES + DATA + SURVEYED, inputs=REVIEW_FILES, draws=False)
ORDER = tuple(ROLES)
# Calls that run a check without its log: importing the pipeline's code instead of running its CLI (SPEC 19).
BYPASS = re.compile(r'\b(?:from|import)\s+tools\b|preview_check|tools\.mapgen\.(?:drawcheck|decorcheck|compose)\b')
TRACES = re.compile(r'mapgen\.agent|img/maps|art\.png|spalose|(?<![a-z0-9_])art(?![a-z0-9_])', re.I)
TEXT = ('.md', '.json', '.geojson', '.txt', '.svg')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()[:16]


def git_blob(path):
    """The git blob id of a file as git stores it (`git hash-object`): a text file's CRLF line ends count as LF, as a
    Windows checkout with core.autocrlf writes them, so a pin or an approval holds on every platform."""
    with open(path, 'rb') as fh:
        data = fh.read()
    if b'\0' not in data[:8000]:
        data = data.replace(b'\r\n', b'\n')
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def committed_blob(path):
    """The blob id of the file at HEAD in the repository that holds it, or None."""
    real = os.path.realpath(path)
    try:
        top = subprocess.run(['git', '-C', os.path.dirname(real), 'rev-parse', '--show-toplevel'],
                             capture_output=True, text=True, check=True).stdout.strip()
        rel = os.path.relpath(real, top).replace(os.sep, '/')
        return subprocess.run(['git', '-C', top, 'rev-parse', f'HEAD:{rel}'], capture_output=True, text=True,
                              check=True).stdout.strip()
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


def _unlock(folder):
    """Make a sandbox writable again so it can be removed (Windows refuses to delete a read-only file)."""
    for d, dirs, files in os.walk(folder):
        os.chmod(d, 0o755)
        for name in dirs:
            os.chmod(os.path.join(d, name), 0o755)
        for name in files:
            p = os.path.join(d, name)
            if not os.path.islink(p):
                os.chmod(p, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def _place_link(src, dst):
    if LINK:
        try:
            os.link(src, dst)
            return
        except OSError:
            pass
    shutil.copyfile(src, dst)


def exits_doc(bundle, repo='.'):
    """The exit ornaments only (rule `exit.*`) from the map's ornament file, or its bundle copy."""
    from .features import ORNAMENTS_DIR
    path = os.path.join(repo, ORNAMENTS_DIR, f'{bundle.map}.json')
    if os.path.exists(path):
        with open(path, encoding='utf-8') as fh:
            doc = json.load(fh)
    elif bundle.exists('ornaments.json'):
        doc = bundle.read_json('ornaments.json')
    else:
        doc = {'generated': []}
    keep = [o for o in doc.get('generated', []) if str(o.get('source', {}).get('rule', '')).startswith('exit.')]
    return {'about': 'the exit labels compose draws on this map: the anchor, the text and the arrow',
            'zone': doc.get('zone'), 'map': doc.get('map'), 'exits': keep}


def _px_frame(frame):
    """frame.json for a drawing role: the canvas and px per yalm instead of the client map's record."""
    out = {k: frame[k] for k in ('map', 'zone', 'remapster_map', 'map_id', 'params') if k in frame}
    return {**out, 'units': 'px', 'size': LY.SIZE, 'px_per_yalm': round(frame['s'] * LY.PX, 6)}


def _px_exits(doc, frame):
    """exits_doc in px, each anchor as its place on the map."""
    from .frame import project
    exits = []
    for o in doc['exits']:
        o = json.loads(json.dumps(o))
        w = (o.get('anchor') or {}).get('world')
        if w:
            o['anchor'] = {'map': [round(float(v), 2) for v in project(frame, w['x'], w['y'])]}
        exits.append(o)
    return {**doc, 'units': 'px', 'exits': LY.labels_scaled(exits, LY.PX)}


def _px_text(name, text, css, repo):
    """A drawing role's file (its notes, outputs or input) as its sandbox holds it: in px."""
    if name.endswith('.svg'):
        return LY.to_px(text, name[:-len('.svg')], css)
    if name == 'labels.json':
        return json_text(LY.px_labels(text))
    doc = json.loads(text)
    for k in ('notes', 'findings'):                # notes: people's words, as written (layout.px_entry)
        if isinstance(doc, dict) and k in doc:
            doc[k] = [LY.px_entry(n, person=k == 'notes') for n in doc[k]]
    return json_text(doc if isinstance(doc, dict) else [LY.px_entry(f) for f in doc])


def _room_areas(bundle):
    """(id, name) of an area group per room the cartographer draws: the sub-areas its notes do not exclude."""
    from .notes import excluded
    out = excluded(bundle)[0]
    if not bundle.exists('geometry', 'walkable.geojson'):
        return []
    rooms = {f['properties'].get('sub_area') for f in bundle.read_features('geometry', 'walkable.geojson')
             if f['properties']['kind'] == 'interior'}
    return [(f'room-{sa}', f'Room {sa}') for sa in sorted(r for r in rooms if r is not None and r not in out)]


def build(bundle, repo='.', force=False, pin=True, role='cartographer', from_failed=False, by=None):
    """Fill the role's sandbox. Refuses to replace one whose out/ holds work, unless `force` or `from_failed`. With
    `from_failed` (a rerun after agent-out refused the attempt, SPEC 22) the new sandbox starts from the old one's
    out/: its outputs replace the previous outputs from zones/, and previous/ holds its notes, findings and last check
    report. The rounds start afresh. The reviewer's sandbox opens a review loop when the map has never been reviewed
    (`by` opens it), and is refused unless a review is what comes next (review.next_step). Returns the folder."""
    t0 = time.time()
    R = ROLES[role]
    folder = folder_of(bundle, role)
    out = os.path.join(folder, 'out')
    if R.name == REVIEWER:
        if from_failed:
            raise SystemExit('agent-in --role reviewer: a review starts afresh; use --force')
        if holds_work(folder) and not force:
            raise SystemExit(f'{out} holds work: run agent-out first, or --force to discard it')
        from . import review
        review.open_for_review(bundle, by or 'runner')
    else:
        from . import review
        review.may_rerun(bundle, role)            # the cap on extra runs after failures (SPEC 22.7)
    failed = failed_attempt(folder, R) if from_failed else {}
    failed_px = LY.px_folder(folder)
    if holds_work(folder) and not (force or from_failed):
        raise SystemExit(f'{out} holds work: run agent-out first, pass --from-failed to start from it, or --force to '
                         'discard it')
    for name in R.inputs:
        if not os.path.exists(os.path.join(bundle.zone, name)):
            raise SystemExit(f'{os.path.join(bundle.zone, name)}: the {R.name} needs it; run the step before')
    carried = {}
    if R.name == REVIEWER:                        # what the last review saw, for `svgq diff` (SPEC 28)
        carried = {f'{PREVIOUS}/{n}': _read(os.path.join(folder, n)) for n in REVIEWED
                  if os.path.isfile(os.path.join(folder, n))}
    if os.path.exists(folder):
        _unlock(folder)
        shutil.rmtree(folder)
    os.makedirs(os.path.join(folder, 'skill'))
    placed = {}                                   # relative path -> pinned source (repo path) or None

    def link(src, rel):
        _place_link(src, os.path.join(folder, rel))
        placed[rel] = None

    for rel, src in R.docs(repo):
        os.makedirs(os.path.dirname(os.path.join(folder, rel)), exist_ok=True)
        shutil.copyfile(os.path.join(repo, src), os.path.join(folder, rel))
        placed[rel] = src
    frame = bundle.frame()
    frame['params'] = {k: v for k, v in frame['params'].items() if k not in CHECK_PARAMS}
    atomic_write(os.path.join(folder, 'frame.json'), json_text(_px_frame(frame) if R.in_px else frame))
    placed['frame.json'] = None
    if R.in_px:
        _drawing_files(bundle, repo, R, folder, placed, link)
    if R.name == REVIEWER:
        _review_maps(bundle, folder, placed)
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
    with open(os.path.join(repo, TOKENS_CSS), encoding='utf-8') as fh:
        css = fh.read()
    for name in sorted(os.listdir(bundle.zone)):
        if R.name == REVIEWER:
            if name not in REVIEW_NOTES + REVIEW_FILES or name == 'map.svg':
                continue                          # map.svg: _review_files places it, without hand work
        elif not (name == R.notes or name in R.inputs + R.outputs):
            continue
        src, dst = os.path.join(bundle.zone, name), os.path.join(folder, name)   # copies: people edit notes meanwhile
        if R.in_px:
            with open(src, encoding='utf-8') as fh:
                atomic_write(dst, _px_text(name, fh.read(), LY.px_css(css), repo))
        else:
            shutil.copyfile(src, dst)
        placed[name] = None
    if R.draws:
        _prepare(bundle, R, folder, css, placed)
    if R.name == REVIEWER:
        from . import review
        atomic_write(os.path.join(folder, review.ROUND), json_text(review.round_doc(bundle)))
        placed[review.ROUND] = None
    if failed or carried:
        os.makedirs(os.path.join(folder, PREVIOUS))
    for rel, data in {**failed, **carried}.items():    # the failed attempt over the previous outputs from zones/
        if R.draws and not failed_px:              # an attempt from before SPEC 25, in map units
            data = (_px_text(os.path.basename(rel), data, LY.px_css(css), repo) if not rel.endswith('.md')
                    else LY.px_text(data).replace('map units', 'px'))
        atomic_write(os.path.join(folder, rel), data)
        placed[rel] = None
    _wrappers(folder, R, repo, placed)
    for rel in placed:
        os.chmod(os.path.join(folder, rel), 0o555 if rel.removesuffix('.cmd') in WRAPPERS else 0o444)
    for d in [os.path.join('rules', r) for r in RULES] + ['rules', 'skill', 'style/stencils', 'style', 'gallery',
                                                          PREVIOUS]:
        if os.path.isdir(os.path.join(folder, d)):
            os.chmod(os.path.join(folder, d), 0o555)
    for d in WRITABLE:
        os.makedirs(os.path.join(folder, d), exist_ok=True)
    seeded = _seed_out(folder, R, placed)
    lines = [f'# {R.folder} for {bundle.map} ({R.name}), written by `python -m tools.mapgen agent-in`. One line per '
             'placed file: sha256 (first 16 hex), size, path, and for copied documents the git blob of the committed '
             'version.', f'# role: {R.name}']
    lines += [f'# seeded: {sha(os.path.join(folder, rel))} {rel}' for rel in seeded]
    for rel in sorted(placed):
        p = os.path.join(folder, rel)
        blob = f'  blob {git_blob(p)}' if placed[rel] else ''
        lines.append(f'{sha(p)}  {os.path.getsize(p)}  {rel}{blob}')
    atomic_write(os.path.join(folder, 'MANIFEST.txt'), '\n'.join(lines) + '\n')
    os.chmod(os.path.join(folder, 'MANIFEST.txt'), 0o444)
    problems = verify(folder, repo, pin=pin)
    bundle.log('agent-in', t0, role=role, files=len(placed), problems=len(problems), from_failed=bool(failed))
    if problems:
        raise SystemExit(f'{folder}: the sandbox fails L11:\n  ' + '\n  '.join(problems))
    return folder


def _read(path):
    with open(path, encoding='utf-8') as fh:
        return fh.read()


CELLS_CACHE = 'cells-cache'                 # the run folder's: the reviewer's cached cell pictures (SPEC 29)


def cut_cells(bundle, folder=None, workers=None):
    """The reviewer's pictures, cut before it starts (SPEC 29): the sandbox's skill/cells.py, run on it with the
    run folder's cells-cache/, so the height, texture and original pictures of cells whose inputs did not change are
    copied from the last review. Returns its summary line; a failure is a line too, and the reviewer can cut them."""
    import sys
    t0 = time.time()
    folder = folder or folder_of(bundle, REVIEWER)
    args = [sys.executable, os.path.join(folder, 'skill', 'cells.py'), '--cache', os.path.join(bundle.root, CELLS_CACHE)]
    if workers:
        args += ['--workers', str(workers)]
    r = subprocess.run(args, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    lines = (r.stdout.strip().splitlines() or [''])[-1:] + r.stderr.strip().splitlines()[-5:]
    bundle.log('cells', t0, ok=r.returncode == 0)
    if r.returncode:
        return 'the cell pictures failed (the reviewer can run skill/cells.py itself): ' + ' | '.join(lines)
    return lines[0]


def wrapper_text(kind, folder, repo, nt=None):
    """A sandbox's wrapper, `mg` (mapgen through the repository's mg), `mgpy` (Python with the pipeline's packages)
    or `xi` (the sandbox's ximap.py, with REMAPSTER_REPO set so `map` can run the preview), each working from any
    folder: a sh script, or on Windows a .cmd (SPEC 29)."""
    nt = os.name == 'nt' if nt is None else nt
    if nt:
        run = {'mg': f'call "{repo}\\mg.cmd" %*', 'mgpy': f'call "{repo}\\mgpy.cmd" %*',
               'xi': f'set "REMAPSTER_REPO={repo}"\r\ncall "{repo}\\mgpy.cmd" "{folder}\\ximap.py" %*'}[kind]
        return f'@echo off\r\nrem {WRAPPERS[kind]} (agent-in)\r\nsetlocal\r\n{run}\r\nexit /b %ERRORLEVEL%\r\n'
    q = lambda p: "'" + p.replace("'", "'\\''") + "'"
    run = {'mg': f'exec {q(repo + "/mg")} "$@"', 'mgpy': f'exec {q(repo + "/mgpy")} "$@"',
           'xi': f'REMAPSTER_REPO={q(repo)}; export REMAPSTER_REPO\nexec {q(repo + "/mgpy")} {q(folder + "/ximap.py")} "$@"'
           }[kind]
    return f'#!/bin/sh\n# {WRAPPERS[kind]} (agent-in)\n{run}\n'


def _wrappers(folder, R, repo, placed):
    """The role's wrappers in its sandbox: mg and mgpy for every role, xi where there is a ximap.py."""
    for kind in WRAPPERS:
        if kind == 'xi' and not R.in_px:
            continue
        rel = kind + ('.cmd' if os.name == 'nt' else '')
        with open(os.path.join(folder, rel), 'w', encoding='utf-8', newline='') as fh:
            fh.write(wrapper_text(kind, os.path.abspath(folder), os.path.abspath(repo)))
        placed[rel] = None


def _seed_out(folder, R, placed):
    """out/ starts with a writable copy of each output the role starts from (its previous one, the failed attempt's,
    or the prepared file), so the agent edits it there directly: the placed file is read-only, and a copy that kept
    its mode could not be written (SPEC 29). The reviewer starts from nothing. Returns the paths, relative."""
    if R.name == REVIEWER:
        return []
    seeded = []
    for name in R.outputs:
        if name in placed:
            dst = os.path.join(folder, 'out', name)
            shutil.copyfile(os.path.join(folder, name), dst)
            os.chmod(dst, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
            seeded.append(f'out/{name}')
    return seeded


def seeded_files(folder):
    """{rel: sha} of the files agent-in seeded into out/ (MANIFEST.txt's `# seeded:` lines)."""
    p = os.path.join(folder, 'MANIFEST.txt')
    if not os.path.exists(p):
        return {}
    with open(p, encoding='utf-8') as fh:
        return {parts[3]: parts[2] for parts in (line.split() for line in fh if line.startswith('# seeded: '))}


def holds_work(folder):
    """Whether out/ holds the agent's work: any file there but the seeded copies, unchanged."""
    out = os.path.join(folder, 'out')
    if not os.path.isdir(out):
        return False
    seeded = seeded_files(folder)
    for d, _, files in os.walk(out):
        for name in files:
            p = os.path.join(d, name)
            rel = os.path.relpath(p, folder).replace(os.sep, '/')
            if seeded.get(rel) != sha(p):
                return True
    return False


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
        put('decor.svg', LY.prepared(LY.px_css(css), LY.areas_of(LY.parse(os.path.join(folder, 'drawing.svg')))))
        put('labels.json', json_text({'units': 'px', 'labels': []}))


def failed_attempt(folder, R):
    """{path in the new sandbox: text} of the attempt in `folder`: its outputs (to the root, where the previous
    outputs go), and its out/notes.md, out/findings.json and last check report (to previous/). SystemExit when out/
    has no main output."""
    out = os.path.join(folder, 'out')
    if not os.path.exists(os.path.join(out, R.outputs[0])):
        raise SystemExit(f'{out}: no {R.outputs[0]} to start from')
    files = {name: os.path.join(out, name) for name in R.outputs}
    files.update({f'{PREVIOUS}/{n}': os.path.join(out, n) for n in ('notes.md', FINDINGS)})
    files.update({f'{PREVIOUS}/{n}': os.path.join(folder, n) for n in R.check_out if n.endswith('.md')})
    got = {}
    for rel, p in files.items():
        if os.path.exists(p):
            with open(p, encoding='utf-8') as fh:
                got[rel] = fh.read()
    return got


def _drawing_files(bundle, repo, R, folder, placed, link):
    """The files of the roles in px beyond the common ones: stencils, gallery (the drawing roles), exits, brief,
    features and the layer maps (and the water, for the decorator and the reviewer)."""
    from . import brief

    def place(rel, text):
        atomic_write(os.path.join(folder, rel), text)
        placed[rel] = None
    os.makedirs(os.path.join(folder, 'style', 'stencils'), exist_ok=True)
    stencils = os.path.join(repo, STENCILS)
    for name in sorted(os.listdir(stencils)):
        if os.path.isfile(os.path.join(stencils, name)):
            shutil.copyfile(os.path.join(stencils, name), os.path.join(folder, 'style', 'stencils', name))
            placed[f'style/stencils/{name}'] = f'{STENCILS}/{name}'
    with open(os.path.join(repo, TOKENS_CSS), encoding='utf-8') as fh:
        place('style/tokens.css', LY.px_css(fh.read()))
    with open(os.path.join(repo, TOKENS), encoding='utf-8') as fh:
        sizes = json.load(fh)['stencils']
    place('style/stencils.json', json_text({k: {n: v[n] for n in ('size_px', 'anchor_px') if n in v}
                                            for k, v in sizes.items() if k != 'note'}))
    if R.draws:
        os.makedirs(os.path.join(folder, 'gallery'))
    for rel, src in gallery_files(bundle.frame()['zone'], repo) if R.draws else []:
        if src == f'{GALLERY}/gallery.json':       # the captions; where each spot lies is for the script that cut it
            with open(os.path.join(repo, src), encoding='utf-8') as fh:
                doc = json.load(fh)
            place(rel, json_text({'spots': [{k: v for k, v in s.items() if k not in ('at', 'size')}
                                            for s in doc['spots']]}))
            continue
        shutil.copyfile(os.path.join(repo, src), os.path.join(folder, rel))
        placed[rel] = src if src.startswith(GALLERY) else None
    place('exits.json', json_text(_px_exits(exits_doc(bundle, repo), bundle.frame())))
    brief.build(bundle, repo)                     # from the notes and trim as they are now
    link(brief.path(bundle), 'brief.md')
    from .extract import WALLS
    extracted = bundle.extract
    has_layers = os.path.isdir(extracted) and any(n.startswith('heightmap.') for n in os.listdir(extracted))
    if has_layers:
        for name in sorted(os.listdir(extracted)):
            if (name.startswith(IMAGES) or (R.name in ('decorator', REVIEWER) and name.startswith('water.'))
                    or (R.name == 'cartographer' and name == WALLS)):
                link(os.path.join(extracted, name), name)
    # The level maps of SPEC 7 give way to the extracted layers: the height maps are committed, the texture maps cached.
    for d, level_maps in ((bundle.zone, 'heightmap.'), (bundle.cache, 'texturemap.')):
        for name in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if d == bundle.zone and name == 'features.geojson':
                with open(os.path.join(d, name), encoding='utf-8') as fh:
                    place(name, json_text(LY.px_geojson(json.load(fh))))
            elif (name.startswith(level_maps) and not has_layers):
                link(os.path.join(d, name), name)


def without_hand_work(path):
    """map.svg as text with every `.art` group (hand work kept from an older map, SPEC v1 9.4) taken out, and how
    many of them held something. The reviewer judges the pipeline's work only and never sees the old maps."""
    from lxml import etree
    root = etree.parse(path, etree.XMLParser(huge_tree=True)).getroot()
    held = 0
    for g in list(root.iter('{http://www.w3.org/2000/svg}g')):
        if (g.get('id') or '').endswith('.art'):
            held += len(g) > 0
            g.getparent().remove(g)
    return etree.tostring(root, encoding='unicode') + '\n', held


def _review_maps(bundle, folder, placed):
    """The reviewer's composed map (map.svg, no hand work) and the same tinted by each shape's maker (roles.svg, for
    ximap's `roles`)."""
    from . import compose
    from .ximap_repo import role_svg
    text, _ = without_hand_work(os.path.join(bundle.zone, 'map.svg'))
    atomic_write(os.path.join(folder, 'map.svg'), text)
    placed['map.svg'] = None
    lab = os.path.join(bundle.zone, 'labels.json')
    labels = compose.read_labels(lab) if os.path.exists(lab) else []
    atomic_write(os.path.join(folder, 'roles.svg'), role_svg(os.path.join(folder, 'map.svg'), labels) + '\n')
    placed['roles.svg'] = None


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


def read_manifest(folder):
    out = {}
    with open(os.path.join(folder, 'MANIFEST.txt'), encoding='utf-8') as fh:
        for line in fh:
            if line.startswith('#') or not line.strip():
                continue
            parts = line.split()
            out[parts[2]] = {'sha': parts[0], 'size': int(parts[1]), 'blob': parts[4] if len(parts) > 4 else None}
    return out


def pinned_source(R, rel):
    """The repository path a pinned sandbox file was copied from, or None for a placed file that is not a document."""
    for prefix, src in (('skill/', R.skill), ('style/stencils/', STENCILS), ('gallery/', GALLERY)):
        if rel.startswith(prefix):
            return f'{src}/{rel[len(prefix):]}'
    m = re.match(r'rules/(\w+)/(.+)$', rel)
    if m:
        return f'{SKILLS}/remapster-{m.group(1)}/{m.group(2)}'
    return dict(COMMON_DOCS).get(rel)


def verify(folder, repo='.', pin=True):
    """L11 (SPEC 9.1, 13): problems with the sandbox, [] when clean. Checks every manifest file is unchanged; copied
    documents match their pinned blob and, with `pin`, the committed version; no file outside the manifest, the
    writable folders and the check's output; no art file anywhere; and no trace of the art in the generated text
    files (manifest files that are not pinned documents, and the check's output)."""
    problems = []
    R = role_of(folder)
    man = read_manifest(folder)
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
    for d, dirs, files in os.walk(folder):
        dirs[:] = [x for x in dirs if x != '__pycache__']   # Python's bytecode of ximap.py, imported by a scratch script
        for name in files:
            rel = os.path.relpath(os.path.join(d, name), folder).replace(os.sep, '/')   # as MANIFEST.txt spells it
            if name == 'art.png' or 'img/maps' in rel or name.startswith('art.'):
                problems.append(f'{rel}: an art file in the sandbox')
            if name in WITHHELD:
                problems.append(f'{rel}: the floor is the checks\' reference only, never in a sandbox')
            if rel.startswith('gallery/') and name != 'gallery.json':
                from . import gallery as G
                if zone is not None and G.from_zone([name], zone):
                    problems.append(f'{rel}: a gallery example from the zone being drawn ({zone})')
            top = rel.split('/')[0]
            if rel in man or rel == 'MANIFEST.txt' or top in WRITABLE:
                continue
            if rel in R.check_out:
                grep.append(rel)
                continue
            problems.append(f'{rel}: not placed by agent-in')
    for rel in sorted(grep):
        if rel in (R.log, PREVIEW_LOG):
            continue
        if rel.endswith('.notes.json'):           # signed by anyone: the leak check skips the `by` fields (SPEC 21)
            from .notes import leaks
            with open(os.path.join(folder, rel), encoding='utf-8') as fh:
                problems += [f'{rel}: {where[1:]}: "{m}"' for where, m in leaks(json.load(fh))]
            continue
        with open(os.path.join(folder, rel), encoding='utf-8', errors='replace') as fh:
            for n, line in enumerate(fh, 1):
                m = TRACES.search(line)
                if m:
                    problems.append(f'{rel}:{n}: "{m.group(0)}" ({line.strip()[:80]})')
    return problems + process_problems(folder, R)


def _log_lines(folder, name):
    p = os.path.join(folder, name)
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as fh:
        return [line for line in fh if line.strip()]


def rounds_used(folder, role=None):
    """Check runs logged in the sandbox (one line each in <check>.log)."""
    return len(_log_lines(folder, (role or role_of(folder)).log))


def previews_by_round(folder):
    """{round: previews}: `compose --preview` runs logged in preview.log, by the round they lead up to (rounds used
    + 1 at the time of the run)."""
    out = {}
    for line in _log_lines(folder, PREVIEW_LOG):
        m = re.search(r'before round (\d+)', line)
        k = int(m.group(1)) if m else 0
        out[k] = out.get(k, 0) + 1
    return out


class RoundLimit(SystemExit):
    """The agent has used its check rounds (ROUNDS)."""


def count_round(folder, role):
    """Log one run of the role's check as a round, or refuse it when all ROUNDS are used (SPEC 9.3)."""
    R = ROLES[role]
    used = rounds_used(folder, R)
    if used >= ROUNDS:
        raise RoundLimit(f'{R.check}: all {ROUNDS} rounds are used ({used} runs in {os.path.join(folder, R.log)}). '
                         'Finish with what you have and write what is left in out/notes.md.')
    with open(os.path.join(folder, R.log), 'a', encoding='utf-8') as fh:
        fh.write(f'{time.strftime("%Y-%m-%dT%H:%M:%S")} round {used + 1} of {ROUNDS}\n')


def close_round(folder, role, res):
    """Write a counted round's result on its log line: its error count and the outputs it checked (SPEC 9.3, 29)."""
    R = ROLES[role]
    lines = _log_lines(folder, R.log)
    lines[-1] = f'{lines[-1].rstrip()} errors={len(res["errors"])} outputs={_outputs_sha(folder, R)}\n'
    with open(os.path.join(folder, R.log), 'w', encoding='utf-8') as fh:
        fh.writelines(lines)


def _outputs_sha(folder, R):
    return '+'.join(sha(p) if os.path.exists(p) else '-' for p in (os.path.join(folder, 'out', n) for n in R.outputs))


def round_problem(folder, R):
    """What sets the last counted round apart from the outputs agent-out takes, or None: it passed on them as they
    are now. Since SPEC 29 only a note in agent-out's summary: its own check of out/ decides."""
    lines = _log_lines(folder, R.log)
    m = re.search(r'errors=(\d+) outputs=(\S+)', lines[-1]) if lines else None
    if not m:
        return f'no {R.check} round has finished in {os.path.join(folder, R.log)}'
    if m.group(1) != '0':
        return f'the last {R.check} round had {m.group(1)} errors'
    if m.group(2) != _outputs_sha(folder, R):
        return f'out/ changed after the last {R.check} round passed'
    return None


class PreviewLimit(SystemExit):
    """The agent has used its previews for this round (PREVIEWS)."""


def count_preview(folder):
    """Log one `compose --preview` run, or refuse it when this round's PREVIEWS are used (SPEC 19)."""
    R = role_of(folder)
    k = rounds_used(folder, R) + 1
    used = previews_by_round(folder).get(k, 0)
    if used >= PREVIEWS:
        raise PreviewLimit(f'compose --preview: all {PREVIEWS} previews before round {k} are used '
                           f'({os.path.join(folder, PREVIEW_LOG)}). Run {R.check} (round {k} of {ROUNDS}) or finish.')
    with open(os.path.join(folder, PREVIEW_LOG), 'a', encoding='utf-8') as fh:
        fh.write(f'{time.strftime("%Y-%m-%dT%H:%M:%S")} preview {used + 1} of {PREVIEWS} before round {k}\n')


def process_problems(folder, role=None):
    """The agent's process (SPEC 9.3, 19): at most ROUNDS check runs and PREVIEWS previews per round, a check result
    and a preview only with their logs, and no scratch file that runs a check around its log. Tracing a picture is
    allowed (SPEC 22). The surveyor draws nothing and has no rounds: none of this applies to it."""
    R = role or role_of(folder)
    if not R.draws:
        return []
    out = []
    n = rounds_used(folder, R)
    if n > ROUNDS:
        out.append(f'{R.log}: {n} {R.check} runs, the limit is {ROUNDS}')
    if os.path.exists(os.path.join(folder, f'{R.check}.json')) and not n:
        out.append(f'{R.check}.json without {R.log}: the run log was removed')
    for k, m in sorted(previews_by_round(folder).items()):
        if m > PREVIEWS:
            out.append(f'{PREVIEW_LOG}: {m} previews before round {k}, the limit is {PREVIEWS}')
    if os.path.exists(os.path.join(folder, 'preview', 'map.png')) and not _log_lines(folder, PREVIEW_LOG):
        out.append(f'preview/map.png without {PREVIEW_LOG}: previews were not logged')
    scratch = os.path.join(folder, 'scratch')
    for d, dirs, files in os.walk(scratch):
        for name in sorted(files):
            p = os.path.join(d, name)
            rel = os.path.relpath(p, folder)
            with open(p, 'rb') as fh:
                head = fh.read(1 << 20)
            if b'\0' in head:
                continue                          # binary scratch output (an image): nothing to read
            for i, line in enumerate(head.decode('utf-8', 'replace').splitlines(), 1):
                m = BYPASS.search(line)
                if m:
                    out.append(f'{rel}:{i}: "{m.group(0)}" runs the pipeline code directly; run its checks through '
                               f'the CLI, which logs them ({line.strip()[:80]})')
    return out


def take_out(bundle, repo='.', role='cartographer'):
    """agent-out: the role's check on its sandbox, then (no errors, sandbox clean) its outputs to zones/, with its
    findings and the run recorded in its status file (SPEC 21). The surveyor's check is `extract cover` on
    out/trim.json, and its trim is replayed (`extract build`) once copied. A check with errors copies nothing: the
    failure is recorded in the role's status file (review.fail) and the coordinator decides, rerun or accept
    (`mapgen next`, `mapgen accept`, SPEC 22.7). A sandbox that fails L11 is refused outright: a leak is never
    accepted."""
    t0 = time.time()
    R = ROLES[role]
    folder = folder_of(bundle, role)
    main = os.path.join(folder, 'out', R.outputs[0])
    if not os.path.exists(main):
        raise SystemExit(f'{main}: nothing to take out')
    problems = verify(folder, repo, pin=False)   # before the check's own run writes its json
    if problems:
        raise SystemExit(f'{folder}: the sandbox fails L11, nothing copied:\n  ' + '\n  '.join(problems))
    if role == REVIEWER:
        return _take_review(bundle, folder, t0)
    findings = _read_findings(folder)
    errors, summary = role_check(bundle, folder, R, repo)
    if errors:
        from . import review
        f = review.fail(bundle, role, errors, f'agent-out refused the attempt: {summary}',
                        outputs=_outputs_sha(folder, R))
        bundle.log('agent-out', t0, role=role, failed=f['id'], errors=len(errors))
        raise SystemExit(f'{bundle.map}: {summary}; nothing copied. Recorded as {f["id"]} in {role}.status.json: the '
                         f'coordinator reruns or accepts it, `mapgen next {bundle.map}` gives both commands')
    copied = _copy_out(bundle, folder, R, findings, lambda took: f'{summary}; agent-out took {took} into zones/')
    bundle.log('agent-out', t0, role=role, copied=','.join(copied), findings=len(findings))
    return copied


def role_check(bundle, folder, R, repo='.'):
    """([error lines], summary) of the role's check on its sandbox outputs: extract cover for the surveyor, else
    drawcheck or decorcheck run on out/ as it is, uncounted; that run decides. When the last counted round was of
    other outputs or had errors (round_problem), the summary says so."""
    if R.name == 'surveyor':
        from . import extract
        _, report, _ = extract.cover_all(bundle, trim=extract.read_trim(bundle, os.path.join(folder, 'out',
                                                                                             R.outputs[0])))
        shares = ', '.join(f"{x['layer']} {x['visible_share']:.3f}" for x in report['layers'])
        if report['passed']:
            return [], (f"extract cover passed ({shares}; all floor {report['overall']['visible_share']:.3f})")
        errors = [f"cover: layer {x['layer']} shows {x['visible_share']:.3f} of its floor (goal {report['goal']})"
                  for x in report['layers'] if x['visible_share'] < report['goal']]
        if report['overall']['visible_share'] < report['goal']:
            errors.append(f"cover: all layers show {report['overall']['visible_share']:.3f} of the floor (goal "
                          f"{report['goal']})")
        return errors, f'extract cover fails ({shares})'
    if R.name == 'decorator':
        from . import decorcheck as check
    else:
        from . import drawcheck as check
    problem = round_problem(folder, R)
    res = check.run(bundle, folder, repo, count=False)
    errors = [f'{e["check"]}: {e["message"]}' + (f' at ({e["at"][0]:.0f}, {e["at"][1]:.0f})' if e.get('at') else '')
              for e in res['errors']]
    if errors:
        return errors, f'{R.check} has {len(errors)} errors, see {os.path.join(folder, R.check + ".md")}'
    # Its own run on out/ as it is decides (SPEC 29): a clean drawing passes even when the last counted round was
    # of another version (one the agent then reverted) or found errors it fixed after. The cap still limits rounds.
    return [], (f'{R.check} passed with {len(res["warnings"])} warnings in {rounds_used(folder, R)} rounds and '
                f'{len(_log_lines(folder, PREVIEW_LOG))} previews' + (f' (agent-out\'s own run; {problem})'
                                                                     if problem else ''))


def _copy_out(bundle, folder, R, findings, what, accepted=None):
    """The role's outputs from out/ to zones/ (read-only copies), the surveyor's trim replayed, the run recorded
    (notes.record_run, with `accepted` when the coordinator let a failure through) and the open review loop told.
    `what` gives the history line from the names copied. Returns them."""
    from . import notes as N
    from . import review
    if R.draws and LY.px_folder(folder):          # their boxes and words are in px (layout.units_box)
        findings = [{**f, 'units': 'px'} for f in findings]
    copied = []
    for name in R.outputs:
        p = os.path.join(folder, 'out', name)
        if os.path.exists(p):
            with open(p, 'rb') as fh:
                data = fh.read()
            dst = os.path.join(bundle.zone, name)
            tmp = dst + '.tmp'
            with open(tmp, 'wb') as fh:
                fh.write(data)
            os.chmod(tmp, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
            os.replace(tmp, dst)
            copied.append(name)
    if R.name == 'surveyor':
        from . import extract
        extract.build(bundle)
    N.record_run(bundle, R.name, what(', '.join(copied)), findings, accepted=accepted)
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
    copied = _copy_out(bundle, folder, R, _read_findings(folder),
                       lambda took: f'accepted by {accepted["by"]} with {len(failure["errors"])} errors '
                                    f'({failure["id"]}): {accepted["why"]}; took {took} into zones/', accepted)
    bundle.log('accept', t0, role=role, failure=failure['id'], copied=','.join(copied))
    return copied


def _take_review(bundle, folder, t0):
    """agent-out for the reviewer (SPEC 27): its findings checked and recorded as a review of the open loop, each
    sent back as a `fix` note when the review sends them back, and its report kept in the run's review/ folder.
    Returns the notes files it wrote to."""
    from . import review
    out = os.path.join(folder, 'out')
    rep, got = os.path.join(out, review.REPORT), os.path.join(out, review.FINDINGS)
    for p in (rep, got):
        if not os.path.exists(p):
            raise SystemExit(f'{p}: the review must leave it (an empty list when there are no findings)')
    with open(got, encoding='utf-8') as fh:
        try:
            findings = review.check_findings(json.load(fh), got)
        except json.JSONDecodeError as e:
            raise SystemExit(f'{got}: not JSON: {e}') from None
    with open(os.path.join(folder, review.ROUND), encoding='utf-8') as fh:
        asked = json.load(fh)
    with open(rep, encoding='utf-8') as fh:
        text = fh.read()
    now = review.round_doc(bundle, check=False)
    if (now['loop'], now['review']) != (asked['loop'], asked['review']):
        raise SystemExit(f'{folder}: this sandbox is for loop {asked["loop"]}, review {asked["review"]}, but the loop is '
                         f'at loop {now["loop"]}, review {now["review"]}; run agent-in again')
    if now['reviewed'] != asked['reviewed']:
        changed = sorted(k for k in set(now['reviewed']) | set(asked['reviewed'])
                         if now['reviewed'].get(k) != asked['reviewed'].get(k))
        raise SystemExit(f'{bundle.map}: {", ".join(changed)} changed in zones/ since agent-in: the review is of an '
                         'older map; run agent-in again')
    unsaid = [n for n in asked['new_notes'] if n.split(':', 1)[1] not in text]
    if unsaid:
        raise SystemExit(f'{rep}: say for each note to check whether the map follows it; not named: '
                         f'{", ".join(unsaid)}')
    rnd = review.take(bundle, findings, asked['reviewed'])
    os.makedirs(bundle.review, exist_ok=True)
    stem = os.path.join(bundle.review, f'loop-{asked["loop"]}-review-{asked["review"]}')
    shutil.copyfile(rep, stem + '.md')
    atomic_write(stem + '.json', json_text(rnd['findings']))
    sent = sorted({f['agent'] for f in rnd['findings']}, key=review.AGENTS.index) if rnd['sent_back'] else []
    bundle.log('agent-out', t0, role=REVIEWER, findings=len(rnd['findings']), sent_back=rnd['sent_back'])
    return [ROLES[a].notes for a in sent]


def _read_findings(folder):
    """The findings in out/findings.json ([] when there is none), checked: a list, each with an id, a text and, if it
    has one, an `applies_to` object (the brief and the sheets read its keys), and no trace of the art outside the `by`
    fields. SystemExit on a problem."""
    from .notes import leaks
    p = os.path.join(folder, 'out', FINDINGS)
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as fh:
        findings = json.load(fh)
    if not isinstance(findings, list) or any(not (isinstance(f, dict) and f.get('id') and f.get('text'))
                                              for f in findings):
        raise SystemExit(f'{p}: want a list of findings, each with an id and a text')
    for f in findings:
        if not isinstance(f.get('applies_to', {}), dict):
            raise SystemExit(f'{p}: {f["id"]}: applies_to must be an object such as {{"box": [u0, v0, u1, v1]}}, '
                             f'{{"sub_area": 456}} or {{"feature": "_6j0"}}')
    bad = leaks(findings)
    if bad:
        raise SystemExit(f'{p}: {bad[0][0]}: "{bad[0][1]}": findings reach later agents and must not draw on the art')
    return findings
