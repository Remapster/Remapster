"""The drawing agent's sandbox (SPEC.md 9.1, 9.2): `agent-in` fills build/mapgen/<map>/agent-in/ with exactly the
files the agent may see, `agent-out` copies its drawing to zones/ once drawcheck passes, and `verify` is criterion
L11 (the agent never saw the art).

agent-in holds:
- CARTOGRAPHER.md (the agent's instructions) and view.py from tools/mapgen/agent/, style/ (style-sheet.md, tokens.json, tokens.css and
  assets/stencils/), and format.md from docs/ornaments/: copies, pinned by their git blob, which must equal the
  committed version;
- frame.json without the check settings (`params.art_style`, `params.client_style`), exits.json (the ornament
  file's entries whose rule starts with `exit.`: no manual entries, no overrides, no agent labels);
- a hardlink to brief.md (generated in build/mapgen/<map>/);
- hardlinks to zones/: cartographer.notes.json (the notes for this map, SPEC 18), features.geojson (RID boxes and
  markers), stairs.geojson (stair boxes found in the texture map), the game map, and the texture and height map of
  each extracted layer (zones/.../extract/, SPEC 16; a map with no extraction gets the level maps of SPEC 7 instead),
  with sidecars. Not walkable.geojson, edges.geojson or extract/floor.geojson: the floor is drawcheck's reference only
  (SPEC 9.1, 18);
- gallery/: the wall-simplification examples of docs/mapgen/gallery (pinned like the style files) and their
  texture-map triples from build/mapgen/gallery, leaving out every spot from the zone being drawn (SPEC 9.5);
- the previous drawing.svg and labels.json from zones/, if any.

Every placed file is read-only (through a hardlink the original in zones/ too; every writer replaces files by
rename, so that is safe). out/, scratch/, views/ and preview/ are the agent's. drawcheck writes drawcheck.json and
drawcheck.md beside them, and appends one line per run to drawcheck.log. MANIFEST.txt lists each placed file with its
hash; `verify` rechecks the hashes and the pins, looks for art files, greps every generated text file for the art's
traces, and enforces the process (SPEC 9.3): at most ROUNDS drawcheck runs, and no scratch script that contours or
vectorises a picture.
"""
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import time

from .imgio import atomic_write, json_text

AGENT_DIR = 'tools/mapgen/agent'
WRITABLE = ('out', 'scratch', 'views', 'preview')
DOCS = [('CARTOGRAPHER.md', f'{AGENT_DIR}/CARTOGRAPHER.md'), ('view.py', f'{AGENT_DIR}/view.py'),
        ('style/style-sheet.md', 'docs/style/style-sheet.md'), ('style/tokens.json', 'docs/style/tokens.json'),
        ('style/tokens.css', 'docs/style/tokens.css'), ('format.md', 'docs/ornaments/format.md')]
STENCILS = 'assets/stencils'
LINKED = ('cartographer.notes.json', 'features.geojson', 'stairs.geojson')
WITHHELD = ('walkable.geojson', 'edges.geojson', 'floor.geojson')     # drawcheck's reference: never in agent-in
GALLERY = 'docs/mapgen/gallery'
GALLERY_BUILD = 'build/mapgen/gallery'
IMAGES = ('heightmap.', 'texturemap.', 'gamemap.')
EXTRACTED = 'extract'                       # zones/.../extract/: the agent-extracted layer maps (SPEC 16)
CHECK_PARAMS = ('art_style', 'client_style')
PREVIOUS = ('drawing.svg', 'labels.json')
CHECK_OUT = ('drawcheck.json', 'drawcheck.md', 'drawcheck.log')
ROUNDS = 3                                  # drawcheck runs the agent may make (CARTOGRAPHER.md, SPEC 9.3)
RUN_LOG = 'drawcheck.log'
# Calls that turn a picture into outlines or polygons. A scratch script may measure a step, never trace one (SPEC 9.1).
TRACING = re.compile(r'find_contours|marching_squares|\bcontourf?\s*\(|findContours|approxPolyDP|approximate_polygon|'
                     r'potrace|rasterio\.features|features\.shapes|vectori[sz]e|skimage\.measure|cv2|'
                     r'subdivide_polygon|\bmeasure\.label|polygonize|trace_outline|douglas|peucker|rdp\b', re.I)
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


def folder_of(bundle):
    return os.path.join(bundle.root, 'agent-in')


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


def build(bundle, repo='.', force=False, pin=True):
    """Fill agent-in. Refuses to replace an agent-in whose out/ holds work, unless `force`. Returns the folder."""
    t0 = time.time()
    folder = folder_of(bundle)
    out = os.path.join(folder, 'out')
    if os.path.isdir(out) and os.listdir(out) and not force:
        raise SystemExit(f'{out} holds work: run agent-out first, or pass --force to discard it')
    if os.path.exists(folder):
        _unlock(folder)
        shutil.rmtree(folder)
    os.makedirs(os.path.join(folder, 'style', 'stencils'))
    placed = {}                                   # relative path -> pinned source (repo path) or None
    for rel, src in DOCS:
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
        if name in LINKED or name.startswith(IMAGES):
            _place_link(os.path.join(bundle.zone, name), os.path.join(folder, name))
            placed[name] = None
        elif name in PREVIOUS:
            shutil.copyfile(os.path.join(bundle.zone, name), os.path.join(folder, name))
            placed[name] = None
    for rel in placed:
        os.chmod(os.path.join(folder, rel), 0o444)
    os.chmod(os.path.join(folder, 'style', 'stencils'), 0o555)
    os.chmod(os.path.join(folder, 'style'), 0o555)
    os.chmod(os.path.join(folder, 'gallery'), 0o555)
    for d in WRITABLE:
        os.makedirs(os.path.join(folder, d), exist_ok=True)
    lines = [f'# agent-in for {bundle.map}, written by `python -m tools.mapgen agent-in`. One line per placed file: '
             'sha256 (first 16 hex), size, path, and for copied documents the git blob of the committed version.']
    for rel in sorted(placed):
        p = os.path.join(folder, rel)
        blob = f'  blob {git_blob(p)}' if placed[rel] else ''
        lines.append(f'{sha(p)}  {os.path.getsize(p)}  {rel}{blob}')
    atomic_write(os.path.join(folder, 'MANIFEST.txt'), '\n'.join(lines) + '\n')
    os.chmod(os.path.join(folder, 'MANIFEST.txt'), 0o444)
    problems = verify(folder, repo, pin=pin)
    bundle.log('agent-in', t0, files=len(placed), problems=len(problems))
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
    writable folders and drawcheck's output; no art file anywhere; and no trace of the art in the generated text
    files (manifest files that are not pinned documents, and drawcheck's output)."""
    problems = []
    man = read_manifest(folder)
    pinned = dict(DOCS)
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
                problems.append(f'{rel}: the walkable area is drawcheck reference only, never in agent-in')
            if rel.startswith('gallery' + os.sep) and name != 'gallery.json':
                from . import gallery as G
                if zone is not None and G.from_zone([name], zone):
                    problems.append(f'{rel}: a gallery example from the zone being drawn ({zone})')
            top = rel.split(os.sep)[0]
            if rel in man or rel == 'MANIFEST.txt' or top in WRITABLE:
                continue
            if rel in CHECK_OUT:
                grep.append(rel)
                continue
            problems.append(f'{rel}: not placed by agent-in')
    for rel in sorted(grep):
        if rel == RUN_LOG:
            continue
        with open(os.path.join(folder, rel), encoding='utf-8', errors='replace') as fh:
            for n, line in enumerate(fh, 1):
                m = TRACES.search(line)
                if m:
                    problems.append(f'{rel}:{n}: "{m.group(0)}" ({line.strip()[:80]})')
    return problems + process_problems(folder)


def rounds_used(folder):
    """drawcheck runs logged in the sandbox (one line each in drawcheck.log)."""
    p = os.path.join(folder, RUN_LOG)
    if not os.path.exists(p):
        return 0
    with open(p) as fh:
        return sum(1 for line in fh if line.strip())


def process_problems(folder):
    """The agent's process (SPEC 9.3): at most ROUNDS drawcheck runs, a drawcheck.json only with its log, and no
    scratch file that contours or vectorises a picture."""
    out = []
    n = rounds_used(folder)
    if n > ROUNDS:
        out.append(f'{RUN_LOG}: {n} drawcheck runs, the limit is {ROUNDS}')
    if os.path.exists(os.path.join(folder, 'drawcheck.json')) and not n:
        out.append(f'drawcheck.json without {RUN_LOG}: the run log was removed')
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
    return out


def take_out(bundle, repo='.'):
    """agent-out: drawcheck on agent-in/out, then (no errors, sandbox clean) drawing.svg and labels.json to zones/."""
    from . import drawcheck
    t0 = time.time()
    folder = folder_of(bundle)
    src = os.path.join(folder, 'out', 'drawing.svg')
    if not os.path.exists(src):
        raise SystemExit(f'{src}: no drawing')
    problems = verify(folder, repo, pin=False)   # before drawcheck's own run writes drawcheck.json
    if problems:
        raise SystemExit(f'{folder}: the sandbox fails L11, nothing copied:\n  ' + '\n  '.join(problems))
    res = drawcheck.run(bundle, folder, repo, count=False)
    if res['errors']:
        raise SystemExit(f'{bundle.map}: drawcheck has {len(res["errors"])} errors, see '
                         f'{os.path.join(folder, "drawcheck.md")}; nothing copied')
    copied = []
    for name in PREVIOUS:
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
    bundle.log('agent-out', t0, copied=','.join(copied), warnings=len(res['warnings']))
    return copied
