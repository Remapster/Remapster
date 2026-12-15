"""The agents' sandboxes (SPEC.md 9.1, 9.2, 19): `agent-in` fills a role's folder with exactly the files the agent may
see, `agent-out` copies its outputs to zones/ once its check passes, and `verify` is criterion L11 (the agent never
saw the art). Two roles draw (SPEC 18): the cartographer in build/mapgen/<map>/agent-in/, the decorator in
build/mapgen/<map>/decor-in/ (ROLES).

A sandbox holds:
- the role's instructions (CARTOGRAPHER.md or DECORATOR.md) and view.py from tools/mapgen/agent/, style/
  (style-sheet.md, tokens.json, tokens.css and assets/stencils/), and format.md from docs/ornaments/: copies, pinned
  by their git blob, which must equal the committed version;
- frame.json without the check settings (`params.art_style`, `params.client_style`), exits.json (the ornament
  file's entries whose rule starts with `exit.`: no manual entries, no overrides, no agent labels);
- a hardlink to brief.md (generated in build/mapgen/<map>/);
- hardlinks to zones/: the role's notes (<role>.notes.json, SPEC 18), features.geojson (RID boxes and markers),
  stairs.geojson (stair boxes found in the texture map), the game map, and the texture and height map of each
  extracted layer (zones/.../extract/, SPEC 16; a map with no extraction gets the level maps of SPEC 7 instead),
  with sidecars. Not walkable.geojson, edges.geojson or extract/floor.geojson: the floor is the checks' reference
  only (SPEC 9.1, 18);
- gallery/: the wall-simplification examples of docs/mapgen/gallery (pinned like the style files) and their
  texture-map triples from build/mapgen/gallery, leaving out every spot from the zone being drawn (SPEC 9.5);
- the cartographer: its previous drawing.svg and labels.json from zones/, if any;
- the decorator: the approved drawing.svg (its input, never its output), unwalked.json (the floor nobody walks, each
  piece with its reason, box and how much of it the drawing holds, from decorcheck.unwalked_doc), and its previous
  decor.svg and labels.json, if any.

Every placed file is read-only (through a hardlink the original in zones/ too; every writer replaces files by
rename, so that is safe). out/, scratch/, views/ and preview/ are the agent's. The role's check (drawcheck or
decorcheck) writes <check>.json and <check>.md beside them and appends one line per run to <check>.log;
`compose --preview` appends one line per run to preview.log. MANIFEST.txt lists each placed file with its hash;
`verify` rechecks the hashes and the pins, looks for art files, greps every generated text file for the art's
traces, and enforces the process (SPEC 9.3, 19): at most ROUNDS check runs, at most PREVIEWS previews per round, and
no scratch script that contours or vectorises a picture or calls the checks around their logs.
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

from .imgio import atomic_write, json_text

AGENT_DIR = 'tools/mapgen/agent'
WRITABLE = ('out', 'scratch', 'views', 'preview')
STENCILS = 'assets/stencils'
COMMON_DOCS = [('view.py', f'{AGENT_DIR}/view.py'),
               ('style/style-sheet.md', 'docs/style/style-sheet.md'), ('style/tokens.json', 'docs/style/tokens.json'),
               ('style/tokens.css', 'docs/style/tokens.css'), ('format.md', 'docs/ornaments/format.md')]
LINKED = ('features.geojson', 'stairs.geojson')
WITHHELD = ('walkable.geojson', 'edges.geojson', 'floor.geojson')     # the checks' reference: never in a sandbox
GALLERY = 'docs/mapgen/gallery'
GALLERY_BUILD = 'build/mapgen/gallery'
IMAGES = ('heightmap.', 'texturemap.', 'gamemap.')
EXTRACTED = 'extract'                       # zones/.../extract/: the agent-extracted layer maps (SPEC 16)
CHECK_PARAMS = ('art_style', 'client_style')
ROUNDS = 3                                  # check runs the agent may make (CARTOGRAPHER.md, DECORATOR.md, SPEC 9.3)
PREVIEWS = 3                                # `compose --preview` runs per round (SPEC 19)
PREVIEW_LOG = 'preview.log'


@dataclass(frozen=True)
class Role:
    """A drawing agent (SPEC 18): its sandbox folder under build/mapgen/<map>/, its instructions, its check (whose
    runs are its rounds), the outputs agent-out copies to zones/ and what it gets from zones/ besides the common files:
    `previous` (copied, its earlier outputs) and `inputs` (hardlinked, required)."""
    name: str
    folder: str
    doc: str
    check: str
    outputs: tuple
    inputs: tuple = ()

    @property
    def docs(self):
        return [(self.doc, f'{AGENT_DIR}/{self.doc}')] + COMMON_DOCS

    @property
    def notes(self):
        return f'{self.name}.notes.json'

    @property
    def log(self):
        return f'{self.check}.log'

    @property
    def check_out(self):
        return (f'{self.check}.json', f'{self.check}.md', self.log, PREVIEW_LOG)


ROLES = {'cartographer': Role('cartographer', 'agent-in', 'CARTOGRAPHER.md', 'drawcheck', ('drawing.svg', 'labels.json')),
         'decorator': Role('decorator', 'decor-in', 'DECORATOR.md', 'decorcheck', ('decor.svg', 'labels.json'),
                           inputs=('drawing.svg',))}
# Calls that turn a picture into outlines or polygons. A scratch script may measure a step, never trace one (SPEC 9.1).
TRACING = re.compile(r'find_contours|marching_squares|\bcontourf?\s*\(|findContours|approxPolyDP|approximate_polygon|'
                     r'potrace|rasterio\.features|features\.shapes|vectori[sz]e|skimage\.measure|cv2|'
                     r'subdivide_polygon|\bmeasure\.label|polygonize|trace_outline|douglas|peucker|rdp\b', re.I)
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
    """The git blob id of a file's bytes (`git hash-object`)."""
    with open(path, 'rb') as fh:
        data = fh.read()
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def committed_blob(path):
    """The blob id of the file at HEAD in the repository that holds it, or None."""
    real = os.path.realpath(path)
    try:
        top = subprocess.run(['git', '-C', os.path.dirname(real), 'rev-parse', '--show-toplevel'],
                             capture_output=True, text=True, check=True).stdout.strip()
        rel = os.path.relpath(real, top)
        return subprocess.run(['git', '-C', top, 'rev-parse', f'HEAD:{rel}'], capture_output=True, text=True,
                              check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def folder_of(bundle, role='cartographer'):
    return os.path.join(bundle.root, ROLES[role].folder)


def role_of(folder):
    """The role whose sandbox this is, from the instructions MANIFEST.txt lists."""
    man = read_manifest(folder) if os.path.exists(os.path.join(folder, 'MANIFEST.txt')) else {}
    return next((r for r in ROLES.values() if r.doc in man), ROLES['cartographer'])


def _unlock(folder):
    for d, dirs, files in os.walk(folder):
        os.chmod(d, 0o755)
        for name in dirs:
            os.chmod(os.path.join(d, name), 0o755)


def _place_link(src, dst):
    try:
        os.link(src, dst)
    except OSError:
        shutil.copyfile(src, dst)


def exits_doc(bundle, repo='.'):
    """The exit ornaments only (rule `exit.*`) from the map's ornament file, or its bundle copy."""
    from .features import ORNAMENTS_DIR
    path = os.path.join(repo, ORNAMENTS_DIR, f'{bundle.map}.json')
    if os.path.exists(path):
        with open(path) as fh:
            doc = json.load(fh)
    elif bundle.exists('ornaments.json'):
        doc = bundle.read_json('ornaments.json')
    else:
        doc = {'generated': []}
    keep = [o for o in doc.get('generated', []) if str(o.get('source', {}).get('rule', '')).startswith('exit.')]
    return {'about': 'the generated exit and passage-stub ornaments of this map; format.md describes the fields',
            'zone': doc.get('zone'), 'map': doc.get('map'), 'exits': keep}


def build(bundle, repo='.', force=False, pin=True, role='cartographer'):
    """Fill the role's sandbox. Refuses to replace one whose out/ holds work, unless `force`. Returns the folder."""
    t0 = time.time()
    R = ROLES[role]
    folder = folder_of(bundle, role)
    out = os.path.join(folder, 'out')
    if os.path.isdir(out) and os.listdir(out) and not force:
        raise SystemExit(f'{out} holds work: run agent-out first, or pass --force to discard it')
    for name in R.inputs:
        if not os.path.exists(os.path.join(bundle.zone, name)):
            raise SystemExit(f'{os.path.join(bundle.zone, name)}: the {R.name} needs it; run the step before')
    if os.path.exists(folder):
        _unlock(folder)
        shutil.rmtree(folder)
    os.makedirs(os.path.join(folder, 'style', 'stencils'))
    placed = {}                                   # relative path -> pinned source (repo path) or None
    for rel, src in R.docs:
        shutil.copyfile(os.path.join(repo, src), os.path.join(folder, rel))
        placed[rel] = src
    stencils = os.path.join(repo, STENCILS)
    for name in sorted(os.listdir(stencils)):
        if os.path.isfile(os.path.join(stencils, name)):
            shutil.copyfile(os.path.join(stencils, name), os.path.join(folder, 'style', 'stencils', name))
            placed[f'style/stencils/{name}'] = f'{STENCILS}/{name}'
    os.makedirs(os.path.join(folder, 'gallery'))
    for rel, src in gallery_files(bundle.frame()['zone'], repo):
        shutil.copyfile(os.path.join(repo, src), os.path.join(folder, rel))
        placed[rel] = src if src.startswith(GALLERY) else None
    frame = bundle.frame()
    frame['params'] = {k: v for k, v in frame['params'].items() if k not in CHECK_PARAMS}
    atomic_write(os.path.join(folder, 'frame.json'), json_text(frame))
    placed['frame.json'] = None
    atomic_write(os.path.join(folder, 'exits.json'), json_text(exits_doc(bundle, repo)))
    placed['exits.json'] = None
    from . import brief
    if not os.path.exists(brief.path(bundle)):
        raise SystemExit(f'{brief.path(bundle)}: no brief, run the brief stage first')
    _place_link(brief.path(bundle), os.path.join(folder, 'brief.md'))
    placed['brief.md'] = None
    if role == 'decorator':
        from . import decorcheck
        atomic_write(os.path.join(folder, 'unwalked.json'), json_text(decorcheck.unwalked_doc(bundle, repo)))
        placed['unwalked.json'] = None
    extracted = os.path.join(bundle.zone, EXTRACTED)
    has_layers = os.path.isdir(extracted) and any(n.startswith('heightmap.') for n in os.listdir(extracted))
    if has_layers:
        for name in sorted(os.listdir(extracted)):
            if name.startswith(IMAGES):
                _place_link(os.path.join(extracted, name), os.path.join(folder, name))
                placed[name] = None
    for name in sorted(os.listdir(bundle.zone)):
        if has_layers and name.startswith(('heightmap.', 'texturemap.')):
            continue                              # the level maps of SPEC 7 give way to the extracted layers
        if name in LINKED + (R.notes,) + R.inputs or name.startswith(IMAGES):
            _place_link(os.path.join(bundle.zone, name), os.path.join(folder, name))
            placed[name] = None
        elif name in R.outputs:
            shutil.copyfile(os.path.join(bundle.zone, name), os.path.join(folder, name))
            placed[name] = None
    for rel in placed:
        os.chmod(os.path.join(folder, rel), 0o444)
    os.chmod(os.path.join(folder, 'style', 'stencils'), 0o555)
    os.chmod(os.path.join(folder, 'style'), 0o555)
    os.chmod(os.path.join(folder, 'gallery'), 0o555)
    for d in WRITABLE:
        os.makedirs(os.path.join(folder, d), exist_ok=True)
    lines = [f'# {R.folder} for {bundle.map} ({R.name}), written by `python -m tools.mapgen agent-in`. One line per '
             'placed file: sha256 (first 16 hex), size, path, and for copied documents the git blob of the committed '
             'version.']
    for rel in sorted(placed):
        p = os.path.join(folder, rel)
        blob = f'  blob {git_blob(p)}' if placed[rel] else ''
        lines.append(f'{sha(p)}  {os.path.getsize(p)}  {rel}{blob}')
    atomic_write(os.path.join(folder, 'MANIFEST.txt'), '\n'.join(lines) + '\n')
    os.chmod(os.path.join(folder, 'MANIFEST.txt'), 0o444)
    problems = verify(folder, repo, pin=pin)
    bundle.log('agent-in', t0, role=role, files=len(placed), problems=len(problems))
    if problems:
        raise SystemExit(f'{folder}: the sandbox fails L11:\n  ' + '\n  '.join(problems))
    return folder


def gallery_files(zone, repo='.'):
    """[(rel in agent-in, repo path)]: gallery.json, each spot's pair and, when built, its texture triple; none from
    `zone`."""
    from . import gallery as G
    if not os.path.exists(os.path.join(repo, G.INDEX)):
        return []
    out = [('gallery/gallery.json', G.INDEX)]
    for spot in G.load(repo)['spots']:
        if G.zone_of(spot['map']) == zone:
            continue
        n = G.name_of(spot)
        out.append((f'gallery/{n}.webp', f'{GALLERY}/{n}.webp'))
        if os.path.exists(os.path.join(repo, GALLERY_BUILD, f'{n}.texture.png')):
            out.append((f'gallery/{n}.texture.png', f'{GALLERY_BUILD}/{n}.texture.png'))
    return out


def read_manifest(folder):
    out = {}
    with open(os.path.join(folder, 'MANIFEST.txt')) as fh:
        for line in fh:
            if line.startswith('#') or not line.strip():
                continue
            parts = line.split()
            out[parts[2]] = {'sha': parts[0], 'size': int(parts[1]), 'blob': parts[4] if len(parts) > 4 else None}
    return out


def verify(folder, repo='.', pin=True):
    """L11 (SPEC 9.1, 13): problems with the sandbox, [] when clean. Checks every manifest file is unchanged; copied
    documents match their pinned blob and, with `pin`, the committed version; no file outside the manifest, the
    writable folders and the check's output; no art file anywhere; and no trace of the art in the generated text
    files (manifest files that are not pinned documents, and the check's output)."""
    problems = []
    R = role_of(folder)
    man = read_manifest(folder)
    pinned = dict(R.docs)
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
            src = pinned.get(rel) or (f'{STENCILS}/{rel[len("style/stencils/"):]}'
                                      if rel.startswith('style/stencils/') else
                                      f'{GALLERY}/{rel[len("gallery/"):]}' if rel.startswith('gallery/') else None)
            if pin and src is not None:
                repo_file = os.path.join(repo, src)
                c = committed_blob(repo_file) if os.path.exists(repo_file) else None
                if c != m['blob']:
                    problems.append(f'{rel}: not the committed version of {src} (commit it, then rerun agent-in)')
    grep = [rel for rel, m in man.items() if not m['blob'] and rel.endswith(TEXT)]
    zone = None
    if os.path.exists(os.path.join(folder, 'frame.json')):
        with open(os.path.join(folder, 'frame.json')) as fh:
            zone = json.load(fh).get('zone')
    for d, dirs, files in os.walk(folder):
        dirs[:] = [x for x in dirs if x != '__pycache__']   # Python's bytecode of view.py, imported by a scratch script
        for name in files:
            rel = os.path.relpath(os.path.join(d, name), folder)
            if name == 'art.png' or 'img/maps' in rel.replace(os.sep, '/') or name.startswith('art.'):
                problems.append(f'{rel}: an art file in the sandbox')
            if name in WITHHELD:
                problems.append(f'{rel}: the floor is the checks\' reference only, never in a sandbox')
            if rel.startswith('gallery' + os.sep) and name != 'gallery.json':
                from . import gallery as G
                if zone is not None and G.from_zone([name], zone):
                    problems.append(f'{rel}: a gallery example from the zone being drawn ({zone})')
            top = rel.split(os.sep)[0]
            if rel in man or rel == 'MANIFEST.txt' or top in WRITABLE:
                continue
            if rel in R.check_out:
                grep.append(rel)
                continue
            problems.append(f'{rel}: not placed by agent-in')
    for rel in sorted(grep):
        if rel in (R.log, PREVIEW_LOG):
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
    with open(p) as fh:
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
    with open(os.path.join(folder, R.log), 'a') as fh:
        fh.write(f'{time.strftime("%Y-%m-%dT%H:%M:%S")} round {used + 1} of {ROUNDS}\n')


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
    with open(os.path.join(folder, PREVIEW_LOG), 'a') as fh:
        fh.write(f'{time.strftime("%Y-%m-%dT%H:%M:%S")} preview {used + 1} of {PREVIEWS} before round {k}\n')


def process_problems(folder, role=None):
    """The agent's process (SPEC 9.3, 19): at most ROUNDS check runs and PREVIEWS previews per round, a check result
    and a preview only with their logs, and no scratch file that contours or vectorises a picture or runs a check
    around its log."""
    R = role or role_of(folder)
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
                m = TRACING.search(line)
                if m:
                    out.append(f'{rel}:{i}: "{m.group(0)}" contours or vectorises a picture, which the drawing must '
                               f'not do ({line.strip()[:80]})')
                m = BYPASS.search(line)
                if m:
                    out.append(f'{rel}:{i}: "{m.group(0)}" runs the pipeline code directly; run its checks through '
                               f'the CLI, which logs them ({line.strip()[:80]})')
    return out


def take_out(bundle, repo='.', role='cartographer'):
    """agent-out: the role's check on its sandbox, then (no errors, sandbox clean) its outputs to zones/."""
    t0 = time.time()
    R = ROLES[role]
    folder = folder_of(bundle, role)
    main = os.path.join(folder, 'out', R.outputs[0])
    if not os.path.exists(main):
        raise SystemExit(f'{main}: nothing to take out')
    problems = verify(folder, repo, pin=False)   # before the check's own run writes its json
    if problems:
        raise SystemExit(f'{folder}: the sandbox fails L11, nothing copied:\n  ' + '\n  '.join(problems))
    if role == 'decorator':
        from . import decorcheck as check
    else:
        from . import drawcheck as check
    res = check.run(bundle, folder, repo, count=False)
    if res['errors']:
        raise SystemExit(f'{bundle.map}: {R.check} has {len(res["errors"])} errors, see '
                         f'{os.path.join(folder, R.check + ".md")}; nothing copied')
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
    bundle.log('agent-out', t0, role=role, copied=','.join(copied), warnings=len(res['warnings']))
    return copied
