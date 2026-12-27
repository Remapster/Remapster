"""A map's run as the roles live it (tooling plan B.2, B.5, B.6): run.json, the pins, and the one generator of START.md
and the round message.

`<run>/run.json` (format remapster-run/2) is mg's record of the run; nobody else edits it, and it is never committed:
its session ids and timings go into the PR body. agent-in adds a run to the role (its round, why it runs, the inputs
that changed since its last run, the old copies' folder in previous/, the blobs of its outputs in zones/), agent-out
ends it (its time, whether it was taken, the outputs it changed, and the blobs it took into zones/; `baseline`: what an
editor's edit is seen against), and `steps` keeps how long each mg step took.

**Pins.** run.json pins each role's skill (one hash over its files' git blobs) and its agent definition
(.claude/agents/remapster-<role>.md) when the run starts. A later change is logged in run.json `warnings` and printed by
`mapgen advance`, never refused: a resumed session keeps the system prompt it started with anyway.

**One generator.** `round_text` writes the round message (B.5) from run.json, the feedback and the findings, and
START.md, the sandbox's copy, is the same text under a short header: they cannot drift apart. The message says only
what changed and what is open, verbatim; standing instructions live in the agent definitions.

**Done.** A role's agent has finished when its done file (`<run>/sessions/<role>.done`, written by the launcher) is
there, or when the coordinator says so (`mapgen advance <map> --done <role>`)."""
import hashlib
import json
import os
import subprocess
import time

from . import osys
from .imgio import atomic_write, json_text

RUN = 'run.json'
FORMAT, ONE_BASED = 'remapster-run/2', 'remapster-run/1'     # until 2026-12-22 a role's first round was 1 (`_from_r0`)
SESSIONS = 'sessions'
START = 'START.md'
MAX_REVIEWS = 8
ZONE_REVIEWER = 'zone-reviewer'             # sees all maps of a zone (zonereview.py); its run folder is the zone's
AGENT_DEFS = '.claude/agents'
SETUP = 'setup'                            # the state and step of what runs before any role (`data` until 2026-12-22)


def path(bundle):
    return os.path.join(bundle.root, RUN)


def stamp(t):
    return time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(t))


def now():
    return stamp(time.time())


def tag(k):
    """A round's name: r0 for the first; `before` for what was there before any (base_run's -1)."""
    return f'r{k}' if k >= 0 else 'before'


def _from_r0(doc):
    """A run.json of before 2026-12-22, its rounds and reviews counted from 0. Its files keep their names (`files`)."""
    less = lambda e, *keys: e.update({k: e[k] - 1 for k in keys if isinstance(e.get(k), int)})
    for role, r in doc.get('roles', {}).items():
        for e in r.get('runs', []):
            e['files'] = f'{role}-r{e.get("round", 1)}'
            less(e, 'round', 'base', 'review')
    for x in doc.get('rounds', []):
        less(x, 'n')
    doc.update(format=FORMAT, round=doc['round'] - 1 if doc.get('round') else None)
    return doc


def load(bundle):
    """run.json, or a new record (not yet written)."""
    p = path(bundle)
    if os.path.exists(p):
        with osys.reading(p) as fh:
            doc = json.load(fh)
        doc = _from_r0(doc) if doc.get('format') == ONE_BASED else doc
        if doc.get('state') == 'data':          # until 2026-12-22 the setup's state and step were `data`, also in /2
            doc['state'] = SETUP
        for x in doc.get('steps', []):
            if x.get('step') == 'data':
                x['step'] = SETUP
        return doc
    return {'format': FORMAT, 'map': bundle.map, 'base': None, 'launcher': 'agent-tool', 'pins': {},
            'coordinator': {}, 'state': 'build', 'round': None, 'max_reviews': MAX_REVIEWS, 'roles': {}, 'rounds': [],
            'steps': [], 'decisions': [], 'warnings': []}


def save(bundle, doc):
    os.makedirs(bundle.root, exist_ok=True)
    atomic_write(path(bundle), json_text(doc))


def _head(repo):
    try:
        return subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True,
                              encoding='utf-8', stdin=subprocess.DEVNULL).stdout.strip() or None
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def pins(repo='.'):
    """{'skills': {role: hash}, 'guide': {role: hash}, 'agents': {role: blob}} of the skills, the style guide (one for all)
    and the agent definitions as they are now."""
    from .sandbox import ORDER, SKILLS, git_blob
    from .zonefile import GUIDE

    def folder(d, *subs):
        names = sorted(os.path.join(s, n) for s in ('', *subs) if os.path.isdir(os.path.join(d, s)) for n in os.listdir(os.path.join(d, s)))
        lines = [f'{n} {git_blob(os.path.join(d, n))}' for n in names if os.path.isfile(os.path.join(d, n))]
        return hashlib.sha1('\n'.join(lines).encode()).hexdigest()
    out, guide = {'skills': {}, 'guide': {}, 'agents': {}}, os.path.join(repo, GUIDE)
    for role in ORDER:
        d = os.path.join(repo, SKILLS, f'remapster-{role}')
        if os.path.isdir(d):
            out['skills'][role] = folder(d)
        if os.path.isdir(guide):
            out['guide'][role] = folder(guide, 'sheets')
        a = os.path.join(repo, AGENT_DEFS, f'remapster-{role}.md')
        if os.path.exists(a):
            out['agents'][role] = git_blob(a)
    return out


def ensure(bundle, repo='.'):
    """run.json, started (base commit and pins) when it is new. Returns it, written."""
    doc = load(bundle)
    if not doc.get('pins'):
        doc['base'] = _head(repo)
        doc['started'] = doc.get('started') or now()                    # the run's name in the history (history.py)
        doc['pins'] = pins(repo)
        save(bundle, doc)
    return doc


def pin_changes(bundle, role, repo='.'):
    """Warnings for a role whose skill or agent definition changed since the run pinned them, each logged once in
    run.json `warnings` (with when). A change is never refused (B.2)."""
    doc = ensure(bundle, repo)
    cur = pins(repo)
    out = []
    for kind, what in (('skills', 'skill'), ('guide', 'style guide'), ('agents', 'agent definition')):
        was, isnow = doc['pins'].get(kind, {}).get(role), cur[kind].get(role)
        if was and isnow and was != isnow:
            w = f'the {role}\'s {what} changed since the run pinned it ({was[:10]} -> {isnow[:10]})'
            out.append(w)
            if not any(x.get('what') == w for x in doc.get('warnings', [])):
                doc.setdefault('warnings', []).append({'at': now(), 'what': w})
    if out:
        save(bundle, doc)
    return out


def role_doc(doc, role):
    return doc.setdefault('roles', {}).setdefault(role, {'session': None, 'agent_id': None, 'cwd': None,
                                                         'transcript': None, 'runs': []})


def runs(bundle, role):
    return load(bundle).get('roles', {}).get(role, {}).get('runs', [])


def next_round(bundle, role):
    """The round number the role's next run gets: 0 for its first (r0)."""
    return len(runs(bundle, role))


def start_run(bundle, role, cwd, **entry):
    """A new run of the role (agent-in): {round, why, changed_inputs, ...}. Returns the entry."""
    doc = load(bundle)
    r = role_doc(doc, role)
    r['cwd'] = cwd
    e = {'round': len(r['runs']), 'start': now(), 'start_s': int(time.time()), **entry}
    r['runs'].append(e)
    save(bundle, doc)
    return e


def began(e, key='start'):
    """When a run (or with `part_start` its present part) began, in seconds: the stamp alone is an hour off in the hour
    that the clocks repeat in autumn."""
    return e.get(key + '_s') or time.mktime(time.strptime(e[key], '%Y-%m-%dT%H:%M:%S'))


def stem(role, e):
    """The name of the run's files in sessions/: <role>-r<k>, and <role>-r<k>-2 once it was sent back to its session."""
    return (e.get('files') or f'{role}-r{e.get("round", 0)}') + (f'-{e["part"]}' if e.get('part', 1) > 1 else '')


ADDED = ('wall_s', 'duration_ms', 'duration_api_ms', 'num_turns', 'cost_usd', 'permission_denials')


def figures(bundle, role, **now):
    """The time and cost of the run's present part, kept in run.json with those of its earlier parts (`parts`); the
    run's own are their sums. Written again after a stop it says the same."""
    e = last_run(bundle, role) or {}
    if e.get('part', 1) == 1:
        return update_run(bundle, role, **now)
    parts = e['parts'][:e['part'] - 1] + [now]
    total = {k: round(sum(p.get(k) or 0 for p in parts), 6) for k in ADDED if any(p.get(k) is not None for p in parts)}
    usage = {k: sum((p.get('usage') or {}).get(k, 0) for p in parts) for p in parts for k in p.get('usage') or {}}
    now = {k: v for k, v in now.items() if k != 'start'}                        # the run's own start stays
    return update_run(bundle, role, **{**now, **total, **({'usage': usage} if usage else {})}, parts=parts)


def spent(runs):
    """[(API ms, USD)] each run spent itself, in order. claude reports both for the whole session so far; runs of before
    2026-12-20 have that total as their own figure, unless the session was new."""
    out, last = [], (0, 0)
    for e in runs:
        api, usd = e.get('duration_api_ms'), e.get('cost_usd')
        if 'session_total' not in e and usd is not None:
            total = (api or 0, usd)
            same = not e.get('new_session') and total[0] >= last[0] and total[1] >= last[1]
            api, usd, last = (api or 0) - last[0] * same, usd - last[1] * same, total
        out.append((api, usd))
    return out


def update_run(bundle, role, **fields):
    """Set fields on the role's last run."""
    doc = load(bundle)
    r = role_doc(doc, role)
    if not r['runs']:
        return None
    r['runs'][-1].update(fields)
    save(bundle, doc)
    return r['runs'][-1]


def last_run(bundle, role):
    rs = runs(bundle, role)
    return rs[-1] if rs else None


def took(bundle, role, blobs, **fields):
    """agent-out took these into zones/ ({name: blob}); `fields` go into the run too."""
    if update_run(bundle, role, took=blobs, **fields) is None:        # a sandbox from before run.json
        start_run(bundle, role, None, why='before run.json', took=blobs, **fields)


def base_run(bundle, role):
    """The round of the run a refresh compares with: the last one that ended (agent-out, or the review taken), or that
    started the sandbox afresh; -1 for a sandbox from before run.json. A run refreshed again before its agent-out is not
    one: its agent may not have started, so what changed for it still counts."""
    for e in reversed(runs(bundle, role)):
        if e.get('end') or e.get('fresh'):
            return e['round']
    return -1


def _manifest_path(bundle, role, k):
    name = next((e['files'] for e in runs(bundle, role) if e['round'] == k and e.get('files')), f'{role}-{tag(k)}')
    return os.path.join(bundle.root, SESSIONS, f'{name}.manifest')


def save_manifest(bundle, role, k, text):
    """What run k's sandbox held (its MANIFEST.txt)."""
    os.makedirs(os.path.join(bundle.root, SESSIONS), exist_ok=True)
    atomic_write(_manifest_path(bundle, role, k), text)


def load_manifest(bundle, role, k):
    from .sandbox import parse_manifest
    p = _manifest_path(bundle, role, k)
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8') as fh:
        return parse_manifest(fh.read())


def written(bundle, role):
    """{rel: {shas}} of every file mg placed in the role's sandbox, over its runs."""
    out = {}
    for k in range(-1, next_round(bundle, role)):
        for rel, m in (load_manifest(bundle, role, k) or {}).items():
            out.setdefault(rel, set()).add(m['sha'])
    return out


def refresh_state(bundle, role):
    """What mg itself wrote into the role's sandbox, so nothing of it is taken for the agent's work: `placed` ({rel:
    [shas]} since the last manifest, for a refused refresh), `applied` ({output: sha} of the editors' versions put in
    out/), `kept` ({output: where the agent's version went}), `saved` ({placed file the agent changed: its copy}),
    `deleted` (outputs an editor deleted in zones/), `remap` (the remap's lines) and `undo` ({output: what out/ held
    before a refresh whose run is not recorded yet}, its copy in sessions/<role>.undo/)."""
    p = os.path.join(bundle.root, SESSIONS, f'{role}.refresh.json')
    if not os.path.exists(p):
        return {}
    with open(p, encoding='utf-8') as fh:
        return json.load(fh)


def save_refresh_state(bundle, role, st):
    os.makedirs(os.path.join(bundle.root, SESSIONS), exist_ok=True)
    atomic_write(os.path.join(bundle.root, SESSIONS, f'{role}.refresh.json'), json_text(st))


def baseline(bundle, role, name):
    """(whether it is recorded, blob): the role's output as zones/ had it when mg last read or wrote it, its refresh or
    its agent-out (None: not there). Anything else in zones/ now is an editor's edit."""
    for e in reversed(runs(bundle, role)):
        for k in ('took', 'zones'):               # agent-out comes after the refresh of the same run
            if name in (e.get(k) or {}):
                return True, e[k][name]
    return False, None


def step(bundle, name, t0, role=None, **kw):
    doc = load(bundle)
    doc.setdefault('steps', []).append({'step': name, **({'role': role} if role else {}), 'start':
                                        stamp(t0),
                                        's': round(time.time() - t0, 1), **kw})
    save(bundle, doc)


def set_state(bundle, state, **kw):
    doc = load(bundle)
    if doc.get('state') != state or kw:
        doc['state'] = state
        doc.update(kw)
        if state not in ('ended', 'debrief') and (doc.get('debrief') or {}).get('state') in ('due', 'running'):
            del doc['debrief']                    # the zone review sent the map back: it is at work again
        save(bundle, doc)


def put(bundle, **fields):
    """Set fields of run.json; None removes one."""
    doc = load(bundle)
    new = {**{k: v for k, v in doc.items() if k not in fields}, **{k: v for k, v in fields.items() if v is not None}}
    if new != doc:
        save(bundle, new)


def crashed(bundle, error):
    """Keep the traceback of an error nobody foresaw, for the editor (sessions/crash.txt; None: things work again).
    Returns the error in one line, with where it was raised."""
    import traceback
    p = os.path.join(bundle.root, SESSIONS, 'crash.txt')
    if error is None:
        if os.path.exists(p):
            osys.remove(p)
        return ''
    os.makedirs(os.path.dirname(p), exist_ok=True)
    atomic_write(p, ''.join(traceback.format_exception(error)))
    at = traceback.extract_tb(error.__traceback__)[-1]
    return f'{type(error).__name__}: {error} ({os.path.basename(at.filename)}, line {at.lineno}, {at.name})'


def crash(bundle):
    """The traceback `crashed` kept, or ''."""
    p = os.path.join(bundle.root, SESSIONS, 'crash.txt')
    if not os.path.exists(p):
        return ''
    with open(p, encoding='utf-8') as fh:
        return fh.read()


def done_path(bundle, role):
    return os.path.join(bundle.root, SESSIONS, f'{role}.done')


def is_done(bundle, role):
    return os.path.exists(done_path(bundle, role))


def clear_done(bundle, role):
    p = done_path(bundle, role)
    if os.path.exists(p):
        osys.remove(p)


# ---- feedback and findings, as a round reports them ----------------------------------------------------------------------

def note_hash(note):
    n = {k: v for k, v in note.items() if k != 'role'}
    return hashlib.sha1(json.dumps(n, sort_keys=True).encode()).hexdigest()[:12]


def note_hashes(bundle, roles):
    """{'<role>:<id>': hash} of the editors' feedback for these roles."""
    from . import notes as N
    return {f'{r}:{n["id"]}': note_hash(n) for r in roles for n in N.notes(bundle, r)}


def changed_notes(old, new):
    """Ids of notes new or changed between two note_hashes maps."""
    return [k for k, h in new.items() if old.get(k) != h]


def removed_notes(old, new):
    """Ids of notes in the first note_hashes map and gone from the second (an editor removed them)."""
    return [k for k in (old or {}) if k not in new]


def part_due(e):
    """Whether the run `e` was sent back to its session (advance.send_back) and that is not started yet."""
    return e.get('part', 1) > 1 and not e.get('launched')


def reopened(f):
    """The reviewer's newest words on a finding it opened again (it had been fixed, withdrawn or accepted): those that
    reopened it, or a later review's that kept it open; None when it never came back. They are newer than its text,
    which stays as it was first raised."""
    prev, out = None, None
    for h in f.get('history', []):
        if 'status' not in h:
            continue
        if h['status'] == 'open' and h.get('by') in ('reviewer', ZONE_REVIEWER) and h.get('text') and \
                (out is not None and prev == 'open' or prev is not None and prev != 'open'):
            out = {k: h[k] for k in ('loop', 'round', 'text') if k in h}
        prev = h['status']
    return out


def open_findings(bundle, role):
    """The findings open for the role in the map's findings.json, worst first, verbatim but for their history (a low one
    of the zone review only once); one
    that came back carries the words it was opened again with as `reopened`."""
    from . import findings as F
    from . import review as R
    out = []
    for f in F.open_for(F.load(bundle), role, R.zone_round(bundle)):
        g = {k: v for k, v in f.items() if k != 'history'}
        if reopened(f):
            g['reopened'] = reopened(f)
        out.append(g)
    return out


def keep_findings(bundle, role):
    """One short line each for the role's findings of earlier runs of the map that were fixed: they were lessons
    learnt on an older drawing, and a new one keeps them (230's F004 and 235's F007 came back, 2026-12-20)."""
    from . import findings as F
    return [f'{f["id"]}' + (f' ({f["cell"]})' if f.get('cell') else '') + f': {f["title"]}'
            for f in F.for_agents(F.load(bundle))['findings']
            if f.get('earlier_run') and f['role'] == role and f['status'] == 'fixed']


# ---- the generator ------------------------------------------------------------------------------------------------------

def _list(xs):
    return ', '.join(xs) if xs else 'none'


def header(bundle, role, folder, repo='.'):
    from .brief import zone_title
    return (f"{'Zone' if role == ZONE_REVIEWER else 'Map key'}: {bundle.map} ({zone_title(bundle.frame(), repo)}). Your sandbox: {folder.replace(os.sep, '/')}/. Run every "
            f'command through the wrappers in it (mg, xi, mgpy{"" if osys.WINDOWS else "; .cmd on Windows"}), from any folder.')


def open_counts(bundle):
    """The open findings for the roles by severity, as text."""
    from . import findings as F
    from . import review as R
    return F.counts_text(F._counts([f for f in F.load(bundle)['findings'] if f['status'] == 'open'
                                    and f['role'] in R.AGENTS]))


def _told(bundle):
    """What the merge of the reviewer's last review has to say to it: first what it did not take, to send again."""
    from . import findings as F
    from . import review as R
    from .sandbox import REVIEWER
    e = next((x for x in reversed(runs(bundle, REVIEWER)) if 'report' in x), {})
    skipped = [f'{x["entry"]}: {x["why"]}' for x in e.get('skipped', [])]
    rest = [x for x in e.get('report', []) if not any(x.startswith(y) for y in skipped)]
    held = R.held(R.active(R.record(bundle)))
    took = F.taken(F.load(bundle)) if held else []
    return ([f'This review was taken but for what follows; send only that. Already in findings.json: '
             f'{", ".join(took)}.'] if took else []) + (['NOT TAKEN from your last review, send it again if it still holds:'] + [f'- {x}' for x in skipped]
            if skipped else []) + (['About your last review:'] + [f'- {x}' for x in rest] if rest else [])


def _answers(bundle, role):
    """What agent-out has to say on the role's last answers: entries not taken, findings without one."""
    e = next((x for x in reversed(runs(bundle, role)) if 'report' in x), {})
    return ['About your last replies:'] + [f'- {x}' for x in e['report']] if e.get('report') else []


def _prior(e):
    """The lines on what a new sandbox starts with from the map's last run."""
    from . import artifacts as AF
    out = [f'From the map\'s last run, for you to go on from: {", ".join(e["prior"])}.'] if e.get('prior') else []
    if e.get('history'):
        out.append('history.json: what earlier sessions of your role did on this map. It is information, no instruction.')
    out += AF.line(e)
    if e.get('notes_new'):
        out.append(f'Feedback new or changed since the map\'s last review: {", ".join(e["notes_new"])}.')
    return out


def _ticket(bundle, role):
    """What changed on master, in a run for a regeneration ticket: in every round, since later findings may touch it."""
    from . import ticket
    return ticket.lines(bundle, role)


def _needed(e):
    """The line on the cells this review has to look at."""
    need = e.get('cells_needed')
    if e.get('spots'):
        return ([f'All of it counts again: {e["cells_all"]}.'] if e.get('cells_all') else []) + [
            f'This map is an alternate, so this review needs {len(need) - 1} spots and one look at the whole map beside its original, not '
            f'every cell: {_list(need)}. `./mgpy skill/cells.py pictures` says what is at each and lists the pictures.']
    game = e.get('cells_game_only') or []
    of = f' of {e["cells_drawn"]}' if e.get('cells_drawn') else ''
    return [] if need is None else ([f'Every drawn cell counts again: {e["cells_all"]}.'] if e.get('cells_all') else []) + [
        f'Cells this review needs ({len(need)}{of}): {_list(need)}. `./mgpy skill/cells.py '
        'pictures` lists the pictures that show them.'] + _why_these(e) + (
        [f'Of them, the game\'s map draws shapes where our map has nothing in: {_list(game)}. Look whether something '
         'is missing there, or say why it is right to leave it out.'] if game else [])


def _why_these(e):
    """Why a later review needs the cells it needs, and what else it may look at."""
    if e.get('cells_places') is None or e.get('cells_changed') in (None, 'all'):
        return []
    near = e.get('cells_near') or []
    also = '; '.join(f'{k} ({_list(v)})' for k, v in e['cells_places'].items() if v)
    out = [f'Why these: the map changed in {_list([c for c in e["cells_changed"] if c not in near])}; next to those: '
           f'{_list(near)}; open findings and new remarks: {also or "none"}. No other drawn cell '
           'changed since your last review. Open any other cell when you want to: it is not asked for.']
    if e.get('cells_handed'):
        out.append(f'New handoffs name places outside these cells, to look at if you want to: {_list(e["cells_handed"])}.')
    return out


def _session(e):
    return 'New session' if e.get('new_session') else 'Same session'


def _cut(e):
    """The line for a role whose session was cut off in this round (run.Session._failed)."""
    if not e.get('cut'):
        return []
    from .sandbox import TRACES
    t = e.get('retry')
    return [f'You were cut off before you had finished ({TRACES.sub("[...]", e["cut"][-300:])})'
            f'{f"; this is retry {t["n"]} of {t["of"]}" if t else ""}. Your files are as you left them: look at what is '
            'already in out/ and scratch/ (`git status` and `git log` show your work) and go on from there.']


def _failed(e):
    return [f'{"What failed, verbatim" if e.get("failed") else "Sent back"}: {e["feedback"]}'] if e.get('feedback') else []


def _saved(e):
    """The line on placed files the agent changed itself (they are inputs, and were put back)."""
    s = e.get('saved') or {}
    return ['You changed placed files; they are inputs and were put back, agent-out takes only out/. Your versions: '
            + ', '.join(f'{rel} in {at}' for rel, at in sorted(s.items())) + '.'] if s else []


def _composed(e):
    """Whether compose ran since the last review (sandbox.build): 235's review 2 said it had not."""
    if 'composed' not in e:                       # a run recorded before 2026-12-20
        return ''
    if e['composed'] and e.get('roles_after') and e['composed'] < e['roles_after']:
        return (f'; compose ran ({e["composed"]}), but a role ran again after it ({e["roles_after"]}): map.svg may '
                'not show its last outputs')
    if e['composed']:
        return (f'; compose ran{" after them" if e.get("roles_reran") else ""} ({e["composed"]}): map.svg is made '
                'from the outputs as they are')
    return '; compose did not run since your last review'


def _removed(e, reviewer=False):
    """The remarks an editor removed since the role's last round: what they said no longer holds."""
    gone = e.get('notes_removed')
    if not gone:
        return []
    if reviewer:
        return [f'Remarks removed since your last review: {_list(gone)}. They no longer hold: do not check the map '
                'against them.']
    return [f'Remarks removed since your last round: {_list(gone)}. They no longer hold: undo nothing you did for them '
            'unless the drawing is wrong without them, and do not follow them from memory.']


def _not_drawn(bundle, role, e):
    """The door symbols and misplaced stairs agent-out found in what the role's last round left (sandbox.take_out, a report)."""
    prev = [r for r in runs(bundle, role) if r['round'] < e['round']]
    found = prev[-1].get('not_drawn') if prev else None
    return (['Your last round drew what the map does not draw there; agent-out took it and compose leaves it out. '
             'Take it out (a door stays an opening in the wall; stairs go on the decor\'s `stairs`):'] + [f'- {x}' for x in found]) if found else []


def _put_back(bundle, role, e):
    """What agent-out put back of an editor's work after the role's last round (sandbox.take_out, SPEC 50)."""
    prev = [r for r in runs(bundle, role) if r['round'] < e['round']]
    back = prev[-1].get('put_back') if prev else None
    return (['Your last round changed what an editor did by hand; agent-out put it back, in your out/ too. Leave it, and write in handoff.json '
             'when something about it is wrong:'] + [f'- {x}' for x in back]) if back else []


def _not_drawn_review(bundle):
    """The same, of the drawing roles' last rounds, for the reviewer."""
    found = [f'{r} {x}' for r in ('cartographer', 'decorator') for x in (last_run(bundle, r) or {}).get('not_drawn', [])]
    return (['agent-out took shapes the map does not draw, and compose left them out: ' + '; '.join(found) + '.']
            if found else [])


def _guide(e):
    """What changed in the style guide and the role's own guide since its last round: its session still has the old text
    in mind."""
    files = e.get('guide_changed') or {}
    return (['Your guides changed since your last round. Read these again; the new text holds: ' + '; '.join(
        rel + (f' ({", ".join(ids)})' if ids else '') for rel, ids in files.items()) + '.'] if files else [])


def round_text(bundle, role, repo='.', cells=None, entry=None):
    """The round message for the role's last run (run.json; `entry`: the one agent-in is about to record), B.5: what
    changed and what is open, verbatim."""
    from .sandbox import REVIEWER
    e = entry or last_run(bundle, role) or {'round': 0}
    if role == ZONE_REVIEWER:
        from .zonereview import round_text as of_zone
        return of_zone(bundle, e, repo)
    k = e['round']
    if role == REVIEWER:
        from . import review as R
        loop = R.active(R.record(bundle))
        n = R.due(loop) if loop else k
        again = ' again, the same review' if loop and R.held(loop) else ''
        reran = e.get('roles_reran', [])
        cells = e.get('cells_changed') if cells is None else cells
        cells_text = ('all drawn cells' if cells == 'all' and not e.get('spots') else 'listed below' if cells == 'all' else 'not known yet' if cells is None else
                      ('listed below' if cells and e.get('cells_needed') is not None and e.get('cells_places') is not None else _list(cells))
                      + (' (`cells.py before CELL` shows one as the last review saw it)' if cells else ''))
        return '\n'.join([
            f'Review r{n} of map {bundle.map} (at most {R.most(loop)} in a loop, from r0){again}. {_session(e)}, same folder; START.md repeats this.',
            *_cut(e),
            *_guide(e),
            *_prior(e),
            *_ticket(bundle, role),
            *_told(bundle),
            *([e['feedback']] if e.get('part', 1) > 1 else _failed(e)),
            f'Roles that reran: {_list(reran)}{_composed(e)}. Inputs changed: {_list(e.get("changed_inputs", []))}. '
            f'Cells changed: {cells_text}.',
            *_needed(e),
            *_not_drawn_review(bundle),
            f'Open findings: {open_counts(bundle)}; replies since your last '
            f'review: {_list(e.get("replies", []))}. Feedback changed: {_list(e.get("notes_changed", []))}.']
            + _removed(e, reviewer=True)
            + (['The inputs changed before this review was taken: your out/ is as you left it, bring it up to date.']
               if e.get('out_kept') else []) + _saved(e))
    lines = [f'Round r{k} of map {bundle.map}. {_session(e)}, same folder; START.md repeats this.', *_cut(e)]
    if k == 0 and not e.get('changed_inputs'):
        lines.append('This is your first round' + ('.' if e.get('findings') or e.get('feedback') else ' (no send-back).'))
    else:
        lines.append('Inputs changed since your last round: '
                     + (', '.join(e['changed_inputs']) + (' (old copies in previous/)' if e.get('previous') or
                                                          e.get('edits') else '') if e.get('changed_inputs')
                        else 'none') + '.')
    lines += _guide(e) + _prior(e) + _ticket(bundle, role)
    found = e.get('findings') or []
    lines.append('Open findings for you, verbatim: ' + ('none.' if not found else ''))
    first = ('id', 'role', 'cell', 'box', 'ids', 'severity', 'category', 'status', 'loop', 'raised', 'title', 'text')
    lines += [json.dumps({x: f[x] for x in (*first, *f) if x in f}, ensure_ascii=False) for f in found]    # as the file
    if found:
        lines.append('Their history (earlier answers, the editors\' words) is in findings.json. Answer each in '
                     'out/replies.json: [{"id", "reply": "fixed|partly|refused|question", "text", "changed": [element ids]}].')
        if any(f.get('reopened') for f in found):
            lines.append('A finding with `reopened` came back: its words there are the newest, where they differ from '
                         'its text.')
    if e.get('keep'):
        lines.append('Fixed in earlier runs of this map; keep them so (one line each, the texts in findings.json):')
        lines += [f'- keep: {x}' for x in e['keep']]
    lines += _answers(bundle, role)
    lines += _not_drawn(bundle, role, e)
    lines += _put_back(bundle, role, e)
    lines += _failed(e)
    if k == 0 and not e.get('changed_inputs') and 'notes' in e:
        lines.append(f'Feedback for you, in {role}.feedback.json: {_list(e["notes"])}.')
    else:
        lines.append(f'Feedback changed since your last round: {_list(e.get("notes_changed", []))}.')
        lines += _removed(e)
    for w in e.get('remap', []):
        lines.append(f'Traced ids: {w}')
    lines += _saved(e)
    return '\n'.join(lines)


def start_md(bundle, role, folder, repo='.', cells=None, entry=None):
    """START.md: the header and the round message, the same words."""
    return (f'# START\n\n{header(bundle, role, folder, repo)}\n\n{round_text(bundle, role, repo, cells, entry)}\n')


def message(bundle, role, folder, repo='.', cells=None):
    """The round message to send the role, saved as sessions/<role>-r<k>.msg and named in run.json. Returns the
    text: the header (the sandbox and its wrappers) and the round's lines."""
    e = last_run(bundle, role) or {'round': 0}
    if e.get('part', 1) > 1 and not e.get('new_session'):         # the session has the rest of this round's message
        text = '\n'.join([header(bundle, role, folder, repo), *_cut(e), e['feedback']])
    else:
        text = f'{header(bundle, role, folder, repo)}\n{round_text(bundle, role, repo, cells)}'
    rel = f'{SESSIONS}/{stem(role, e)}.msg'
    os.makedirs(os.path.join(bundle.root, SESSIONS), exist_ok=True)
    atomic_write(os.path.join(bundle.root, rel), text + '\n')
    update_run(bundle, role, message=rel)
    return text
