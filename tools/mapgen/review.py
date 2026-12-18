"""The reviewer's loop (SPEC.md section 27). Our own code.

After the decorator the map is composed, checked and reviewed. A review whose findings include one of medium severity
or worse sends every finding of it back, as notes for the roles they name (kind `fix`, written through notes.add_note),
and the earliest role named reruns, then every later role, compose, check and the reviewer again. A review with only
low findings, or none, ends the loop as completed; its findings stay in the report for the owner. A loop holds at most
REVIEWS reviews: after the fixes for the last one the loop ends as completed, not rejected, and the run is ready for
the owner. `mapgen review <map>` starts a new loop on a finished map, after people have added notes.

The loop's record is reviewer.status.json in the map's folder, written only here:

    {"format": "remapster-status/1", "role": "reviewer", "state": "review" | "fixing" | "completed",
     "loops": [{"loop": 1, "by": "runner", "at": "2026-12-17", "why": "after the decorator",
                "new_notes": ["cartographer:westgate"],            # notes the reviewer checks first
                "rounds": [{"round": 1, "at": ..., "reviewed": {"map.svg": "<git blob>", ...},
                            "findings": [{"id": "review-1-1-01", "agent": "cartographer", "cell": "H-9/b3",
                                          "severity": "high", "category": "missing", "description": "..."}],
                            "sent_back": true, "redo": ["cartographer", "decorator", "compose", "check"],
                            "done": ["cartographer"]}],
                "end": {"at": ..., "how": "...", "seen": ["cartographer:westgate", ...]}}],
     "history": [{"at": ..., "by": ..., "what": ...}]}

`next_step` tells the runner what comes next, from the roles' records before any loop and from this file during one.

**Failures** (SPEC 22.7): when a stage fails (a role's check at agent-out, compose, the final check) the coordinator,
the agent running the pipeline, decides: rerun the stage or accept the result as it is. `fail` records the failure in
the role's status file (compose and check: in this file), `accept` records the coordinator's accept there (who, when,
why, the errors let through), and `next_step` offers both with their commands while the failure is open. A stage has
at most RERUNS extra runs after failures per review loop (the owner may raise it with `mapgen reruns`); then only an
accept is offered.
"""
import os
import re
import subprocess

from . import notes as N

REVIEWS = 3                                 # reviews per loop (the owner, 2026-12-17)
SEVERITIES = ('critical', 'high', 'med', 'low')
CATEGORIES = ('missing', 'wrong', 'correctness', 'readability', 'design')
AGENTS = ('surveyor', 'cartographer', 'decorator')
# The owner's rule (2026-12-17): a review with any finding of these severities sends all its findings back, low ones
# included; a review with only low findings ends the loop, and they stay in the report.
SENDS_BACK = ('critical', 'high', 'med')
AFTER = ('compose', 'check')                # the steps after the roles, before the next review
ROLE = 'reviewer'
FINDINGS = 'findings.json'
REPORT = 'review.md'
ROUND = 'round.json'                        # what agent-in tells the reviewer about this review
FIX = 'fix'                                 # the kind of the notes a review writes
CELL_RE = re.compile(r'([A-O])-(\d{1,2})(?:/([a-d])([1-4]))?$')
CELL, ORIGIN, CELLS, SUB = 128, 64, 15, 4   # the map's grid in px of the 2048 px map, as ximap draws it
RERUNS = 3                                  # extra runs of a failed stage per review loop (the owner, 2026-12-17)
STAGES = AGENTS + AFTER                     # the stages that can fail, for the coordinator to decide on
CHECKS = {'cover': 'surveyor', 'drawcheck': 'cartographer', 'decorcheck': 'decorator'}   # a role by its check's name
COMPOSED = ('drawing.svg', 'decor.svg', 'labels.json')                                   # compose's inputs


# ---- cells ----------------------------------------------------------------------------------------------------------

def cell_box(cell):
    """[x0, y0, x1, y1] in px of a cell (H-9) or sub-cell (H-9/b3); ValueError for anything else."""
    m = CELL_RE.match(cell or '')
    if not m or not 1 <= int(m.group(2)) <= CELLS:
        raise ValueError(f'{cell!r} is no cell: write a cell from A-1 to O-{CELLS} (H-9) or a sub-cell (H-9/b3)')
    x, y, side = ORIGIN + (ord(m.group(1)) - 65) * CELL, ORIGIN + (int(m.group(2)) - 1) * CELL, CELL
    if m.group(3):
        side = CELL // SUB
        x, y = x + (ord(m.group(3)) - 97) * side, y + (int(m.group(4)) - 1) * side
    return [x, y, x + side, y + side]


# ---- the record -----------------------------------------------------------------------------------------------------

def path(bundle):
    return N.status_path(bundle, ROLE)


def record(bundle):
    return N.status(bundle, ROLE)


def _write(bundle, doc):
    N._write_status(bundle, ROLE, doc)


def _history(doc, by, what):
    doc['history'] = doc.get('history', []) + [{'by': by, 'at': N.today(), 'what': what}]


def active(doc):
    """The loop that has not ended, or None."""
    loops = doc.get('loops', [])
    return loops[-1] if loops and 'end' not in loops[-1] else None


def note_ids(bundle):
    """['<role>:<id>'] of every note of the three roles and the reviewer, in file order."""
    return [f'{n["role"]}:{n["id"]}' for r in N.NOTE_ROLES for n in N.notes(bundle, r)]


def start(bundle, by, why):
    """Open a new loop. Refuses while one is open. Returns it."""
    doc = record(bundle)
    if active(doc):
        raise SystemExit(f'{bundle.map}: review loop {active(doc)["loop"]} is still open; `mapgen next {bundle.map}` '
                         'says what comes next')
    loops = doc.get('loops', [])
    seen = set(loops[-1]['end'].get('seen', [])) if loops else set()
    loop = {'loop': len(loops) + 1, 'by': by, 'at': N.today(), 'why': why,
            'new_notes': [n for n in note_ids(bundle) if n not in seen], 'rounds': []}
    doc.update({'format': N.STATUS_FORMAT, 'role': ROLE, 'state': 'review', 'loops': loops + [loop]})
    _history(doc, by, f'loop {loop["loop"]} started: {why}')
    _write(bundle, doc)
    return loop


def _end(bundle, doc, loop, how):
    """Close the loop. It records the notes seen and each role's inputs as they are: the review vouches for them, so a
    person's note the last review found the map already follows sends no role back (`role_done`)."""
    from .sandbox import ROLES as R
    loop['end'] = {'at': N.today(), 'how': how, 'seen': note_ids(bundle),
                   'inputs': {r: N.blobs(bundle, R[r].reads) for r in AGENTS}}
    doc['state'] = 'completed'
    _history(doc, ROLE, f'loop {loop["loop"]} completed: {how}')


def open_for_review(bundle, by):
    """agent-in --role reviewer: refuse unless a review is what comes next; open a loop when none is open (loop 1 on a
    map never reviewed, or a new one when people's notes changed since the last; `mapgen review` opens one by hand)."""
    nxt = next_step(bundle)
    if nxt['step'] != 'review':
        raise SystemExit(f'{bundle.map}: a review is not what comes next; next: {nxt["step"]} ({nxt["why"]}). '
                         f'`mapgen next {bundle.map}` lists the commands')
    if active(record(bundle)) is None:
        start(bundle, by, 'notes changed since the last loop' if record(bundle).get('loops') else 'after the decorator')


def round_doc(bundle, check=True):
    """round.json, what the reviewer's sandbox says about this review: the loop and review number, the notes to check
    first, the earlier reviews of this loop with their findings, and the git blobs of the files reviewed."""
    from .sandbox import REVIEW_FILES
    loop = active(record(bundle))
    if loop is None:
        raise SystemExit(f'{bundle.map}: no review loop is open; `mapgen next {bundle.map}` says what comes next')
    k = len(loop['rounds']) + 1
    if check and k > REVIEWS:
        raise SystemExit(f'{bundle.map}: loop {loop["loop"]} has had its {REVIEWS} reviews')
    return {'map': bundle.map, 'loop': loop['loop'], 'review': k, 'of': REVIEWS, 'why': loop['why'],
            'new_notes': loop['new_notes'],
            'earlier': [{'review': r['round'], 'sent_back': r['sent_back'], 'findings': r['findings']}
                        for r in loop['rounds']],
            'severities': list(SEVERITIES), 'categories': list(CATEGORIES), 'agents': list(AGENTS),
            'sends_back': list(SENDS_BACK), 'reviewed': N.blobs(bundle, REVIEW_FILES)}


def sends_back(findings):
    """The owner's rule: does this review send its findings back?"""
    return any(f['severity'] in SENDS_BACK for f in findings)


def check_findings(findings, where=FINDINGS):
    """The reviewer's findings, checked and normalised: a list of {agent, cell, severity, category, description}.
    SystemExit on a problem."""
    if not isinstance(findings, list):
        raise SystemExit(f'{where}: want a list of findings')
    out = []
    for i, f in enumerate(findings, 1):
        if not isinstance(f, dict):
            raise SystemExit(f'{where}: finding {i} is not an object')
        f = {k: (v.strip() if isinstance(v, str) else v) for k, v in f.items()}
        want = {'agent': AGENTS, 'severity': SEVERITIES, 'category': CATEGORIES}
        for k, allowed in want.items():
            if f.get(k) not in allowed:
                raise SystemExit(f'{where}: finding {i}: {k} {f.get(k)!r} is not one of {", ".join(allowed)}')
        try:
            cell_box(f.get('cell'))
        except ValueError as e:
            raise SystemExit(f'{where}: finding {i}: {e}') from None
        if not f.get('description'):
            raise SystemExit(f'{where}: finding {i}: no description')
        out.append({k: f[k] for k in ('agent', 'cell', 'severity', 'category', 'description')})
    bad = N.leaks(out)
    if bad:
        raise SystemExit(f'{where}: {bad[0][0][1:]}: "{bad[0][1]}": findings become notes, which reach the roles, and '
                         'must not draw on the art')
    return sorted(out, key=lambda f: SEVERITIES.index(f['severity']))


def take(bundle, findings, reviewed, by=ROLE):
    """Record one review of the open loop: its findings, and when it sends them back, a `fix` note for each in the
    notes of the role it names, and the steps to redo. Ends the loop when it sends nothing back. Returns the round."""
    doc = record(bundle)
    loop = active(doc)
    if loop is None:
        raise SystemExit(f'{bundle.map}: no review loop is open')
    if len(loop['rounds']) >= REVIEWS:
        raise SystemExit(f'{bundle.map}: loop {loop["loop"]} has had its {REVIEWS} reviews')
    k = len(loop['rounds']) + 1
    findings = [{'id': f'review-{loop["loop"]}-{k}-{i:02d}', **f} for i, f in enumerate(findings, 1)]
    back = sends_back(findings)
    rnd = {'round': k, 'at': N.today(), 'reviewed': reviewed, 'findings': findings, 'sent_back': back}
    if back:
        for f in findings:
            N.add_note(bundle, f['agent'], {
                'id': f['id'], 'by': by, 'kind': FIX, 'units': 'px', 'severity': f['severity'],
                'category': f['category'], 'text': f'{f["cell"]}: {f["description"]}',
                'why': f'review loop {loop["loop"]}, round {k}: {f["severity"]} {f["category"]}',
                'applies_to': {'cell': f['cell'], 'box': cell_box(f['cell'])}})
        first = min(AGENTS.index(f['agent']) for f in findings)
        rnd.update({'redo': list(AGENTS[first:]) + list(AFTER), 'done': []})
    loop['rounds'].append(rnd)
    _history(doc, by, f'loop {loop["loop"]} review {k}: {len(findings)} findings' +
             (f', sent back from the {rnd["redo"][0]}' if back else ''))
    if back:
        doc['state'] = 'fixing'
    else:
        _end(bundle, doc, loop, 'no findings' if not findings else
             'only low findings, left in the report for the owner')
    _write(bundle, doc)
    return rnd


def step_done(bundle, step):
    """Note that a step of the open loop's fixes is done (a role's agent-out, compose, check). A step undoes the ones
    after it, which must run again. After the fixes of the loop's last review, the loop ends as completed. Returns
    True when it recorded something."""
    doc = record(bundle)
    loop = active(doc)
    rnd = loop['rounds'][-1] if loop and loop['rounds'] else None
    if not rnd or not rnd.get('sent_back') or step not in rnd['redo']:
        return False
    i = rnd['redo'].index(step)
    rnd['done'] = [s for s in rnd['done'] if rnd['redo'].index(s) < i] + [step]
    if rnd['done'] == rnd['redo']:
        if rnd['round'] >= REVIEWS:
            _end(bundle, doc, loop, f'{REVIEWS} reviews, and the fixes for the last one made')
        else:
            doc['state'] = 'review'
    _write(bundle, doc)
    return True


# ---- failures: the coordinator decides --------------------------------------------------------------------------------

def stage_of(name):
    """A stage by its name or its check's (drawcheck is the cartographer's); SystemExit for anything else."""
    stage = CHECKS.get(name, name)
    if stage not in STAGES:
        raise SystemExit(f'{name!r} is no stage: one of {", ".join(STAGES)} (or drawcheck, decorcheck, cover)')
    return stage


def _doc(bundle, stage):
    return N.status(bundle, stage if stage in AGENTS else ROLE)


def _save(bundle, stage, doc):
    N._write_status(bundle, stage if stage in AGENTS else ROLE, doc)


def loop_number(bundle):
    """The review loop a failure counts against: the open one, else the next one (the run before loop 1 is loop 1's)."""
    doc = record(bundle)
    return active(doc)['loop'] if active(doc) else len(doc.get('loops', [])) + 1


def cap(bundle):
    """Extra runs per stage per loop: RERUNS unless the owner raised it (`mapgen reruns`)."""
    return record(bundle).get('reruns', RERUNS)


def fail(bundle, stage, errors, what, outputs=None):
    """Record a failed stage in its status file: the errors, the loop, and for a role the sha of the outputs in its
    sandbox (an accept takes exactly those), for compose the blobs of its inputs. Returns the failure."""
    doc = _doc(bundle, stage)
    hist = doc.get('history', [])
    f = {'id': f'{stage}-failure-{sum("failed" in h for h in hist) + 1}', 'stage': stage, 'loop': loop_number(bundle),
         'errors': list(errors)}
    if outputs:
        f['outputs'] = outputs
    if stage == 'compose':
        f['inputs'] = N.blobs(bundle, COMPOSED)
    doc['history'] = hist + [{'by': stage if stage in AGENTS else 'pipeline', 'at': N.today(), 'what': what,
                              'failed': f}]
    _save(bundle, stage, doc)
    return f


def passed(bundle, stage):
    """compose or check ran without errors: closes the stage's open failure, if any."""
    if open_failure(bundle, stage):
        doc = _doc(bundle, stage)
        doc['history'] = doc.get('history', []) + [{'by': 'pipeline', 'at': N.today(), 'what': f'{stage} passed',
                                                    'passed': stage}]
        _save(bundle, stage, doc)


def open_failure(bundle, stage):
    """The stage's last failure while nothing has closed it (a role's later run, accept or approval; a later pass or
    accept of compose or check; for compose, a change to what it composes), else None."""
    for h in reversed(_doc(bundle, stage).get('history', [])):
        f = h.get('failed')
        if f and f['stage'] == stage:
            if stage == 'compose' and f.get('inputs') != N.blobs(bundle, COMPOSED):
                return None
            return f
        if stage in AGENTS and ('inputs' in h or 'commit' in h):
            return None
        if h.get('passed') == stage or (h.get('accepted') or {}).get('stage') == stage:
            return None
    return None


def failures(bundle, stage, loop=None):
    """The stage's failures in the loop (default: the current one)."""
    loop = loop or loop_number(bundle)
    return [h['failed'] for h in _doc(bundle, stage).get('history', [])
            if (h.get('failed') or {}).get('stage') == stage and h['failed']['loop'] == loop]


def reruns_left(bundle, stage):
    """Extra runs the stage may still have in this loop: the first run is free, each failure after it used one."""
    return max(0, cap(bundle) - max(0, len(failures(bundle, stage)) - 1))


def may_rerun(bundle, role):
    """agent-in for a role: refuse when the role's open failure, or the final check's, has used this loop's extra
    runs. Only an accept, or the owner raising the cap, goes on from there."""
    for stage in (role, 'check'):
        if open_failure(bundle, stage) and not reruns_left(bundle, stage):
            raise SystemExit(f'{bundle.map}: {stage} failed {len(failures(bundle, stage))} times in review loop '
                             f'{loop_number(bundle)}, its {cap(bundle)} extra runs are used: accept it '
                             f'(mapgen accept {bundle.map} {stage} --by WHO --why ...) or the owner raises the cap '
                             f'(mapgen reruns {bundle.map} --cap N --by OWNER)')


def accept(bundle, name, by, why, repo='.'):
    """`mapgen accept <map> <stage> --by WHO --why WHY`: the coordinator lets the stage's open failure through. A
    role's failed attempt goes to zones/ from its sandbox; a failed check lets the map go on to the review. Recorded
    with who, when, why and the errors, for the report and the PR. Returns the accept."""
    stage = stage_of(name)
    if not (by and why and why.strip()):
        raise SystemExit('accept: say who accepts (--by) and why (--why)')
    f = open_failure(bundle, stage)
    if f is None:
        raise SystemExit(f'{bundle.map}: {stage} has no open failure to accept; `mapgen next {bundle.map}` says what '
                         'comes next')
    if stage == 'compose':
        raise SystemExit(f'{bundle.map}: compose made no map to accept: rerun the role its errors name')
    acc = {'stage': stage, 'failure': f['id'], 'loop': f['loop'], 'by': by, 'at': N.today(), 'why': why.strip(),
           'errors': f['errors']}
    if stage in AGENTS:
        from . import sandbox
        sandbox.accept(bundle, stage, f, acc, repo)
        return acc
    doc = _doc(bundle, stage)
    doc['accepted'] = doc.get('accepted', []) + [acc]
    doc['history'] = doc.get('history', []) + [{'by': by, 'at': acc['at'], 'what': f'{stage} accepted with '
                                                f'{len(f["errors"])} errors ({f["id"]}): {acc["why"]}',
                                                'accepted': acc}]
    _save(bundle, stage, doc)
    step_done(bundle, stage)
    return acc


def set_cap(bundle, n, by):
    """`mapgen reruns <map> --cap N --by OWNER`: the owner raises (or lowers) the extra runs per stage per loop."""
    if n < 0:
        raise SystemExit('reruns: the cap is 0 or more')
    doc = record(bundle)
    doc.update({'format': N.STATUS_FORMAT, 'role': ROLE, 'reruns': n})
    _history(doc, by, f'extra runs per stage per loop set to {n}')
    _write(bundle, doc)


def accepted(bundle):
    """Every accept recorded on the map, in stage order: what the coordinator let through, for the report and the
    PR."""
    return [a for st in STAGES if st != 'compose' for a in _doc(bundle, st).get('accepted', [])]


def accepted_md(bundle):
    """The accepts as markdown lines (none: []), for the report and the PR."""
    return accepted_lines(accepted(bundle))


def accepted_lines(accepts):
    out = []
    for a in accepts:
        out.append(f'- {a["stage"]}, loop {a["loop"]}: accepted by {a["by"]} on {a["at"]} with {len(a["errors"])} '
                   f'errors ({a["failure"]}): {a["why"]}')
        out += [f'  - {e}' for e in a['errors']]
    return out


def check_errors(result):
    """The final check's errors, from check's result: the enforced gates that failed, and drawcheck's and decorcheck's
    errors on zones/. The rows compared with the art stay out: they would reach the roles' feedback."""
    c = result.get('criteria') or {}
    errs = [f'gate: {k} failed' for k in result.get('gate_enforced', []) if not result.get('gate', {}).get(k)]
    errs += [f'drawcheck: {m}' for m in (c.get('drawcheck') or {}).get('errors', [])]
    d = c.get('decor') or {}
    errs += [f'decorcheck: {m}' for m in d.get('errors', []) + d.get('sandbox', [])]
    return errs


def check_done(bundle, result):
    """After `mapgen check`: a check with errors is recorded as a failure for the coordinator; one without closes any
    open failure and counts as the loop's check step. Returns the errors."""
    errs = check_errors(result)
    if errs:
        fail(bundle, 'check', errs, f'check failed with {len(errs)} errors')
    else:
        passed(bundle, 'check')
        step_done(bundle, 'check')
    return errs


# ---- what comes next -------------------------------------------------------------------------------------------------

def _made_at(bundle, p):
    """When a file took its content: its commit time when committed and unchanged, else its mtime. Only for stages
    run before the records of `made` were kept: a commit makes a file newer here, never in `made.holds`."""
    rel = os.path.relpath(p, bundle.zone).replace(os.sep, '/')
    try:
        dirty = N._git(bundle, 'status', '--porcelain', '--', rel)
        if not dirty and N._git(bundle, 'ls-files', '--', rel):
            t = N._git(bundle, 'log', '-1', '--format=%ct', '--', rel)
            if t:
                return int(t)
    except (subprocess.CalledProcessError, OSError):
        pass
    return os.path.getmtime(p)


def role_done(bundle, role):
    """Whether the role's last record (approval, pending entry or agent-out run), or the end of the last review loop,
    holds its inputs as they are now."""
    from .sandbox import ROLES as R
    doc = N.status(bundle, role)
    now = N.blobs(bundle, R[role].reads)
    recs = doc.get('approvals', [])[-1:] + doc.get('pending', [])[-1:] + \
        [h for h in doc.get('history', []) if 'inputs' in h][-1:]
    ends = [lp['end'] for lp in record(bundle).get('loops', []) if 'end' in lp][-1:]
    recs += [{'inputs': e['inputs'][role]} for e in ends if role in e.get('inputs', {})]
    return any('inputs' in r and not N._diff(N._current(r['inputs'], R[role].reads), now) for r in recs)


def notes_only(bundle):
    """Whether, since the last review loop ended, only notes files changed among the roles' inputs (people added
    notes to a finished map): then the map goes back to review, not to the roles (the owner's restart at review)."""
    from .sandbox import ROLES as R
    ends = [lp['end'] for lp in record(bundle).get('loops', []) if 'end' in lp][-1:]
    if not ends or 'inputs' not in ends[0]:
        return False
    changed = []
    for role in AGENTS:
        if not role_done(bundle, role):
            was = N._current(ends[0]['inputs'].get(role, {}), R[role].reads)
            changed += [d.split(' ', 1)[1] for d in N._diff(was, N.blobs(bundle, R[role].reads))]
    return bool(changed) and all(c.endswith('.notes.json') for c in changed)


def composed(bundle):
    """Whether map.svg was composed from the drawing, decor and labels there now."""
    m = os.path.join(bundle.zone, 'map.svg')
    if not os.path.exists(m):
        return False
    with open(m, encoding='utf-8') as fh:
        head = fh.read(4096)
    made = re.search(r'\bdrawing="(\w+)"', head)
    d = os.path.join(bundle.zone, 'drawing.svg')
    if made and os.path.exists(d):
        from .bundle import file_hash
        import hashlib
        with open(d, 'rb') as fh:
            lf = hashlib.sha256(fh.read().replace(b'\r\n', b'\n')).hexdigest()[:16]
        if made.group(1) not in (file_hash(d), lf):
            return False
    from . import made as MADE
    held = MADE.holds(bundle, 'compose', [m])     # the blobs compose recorded: a commit changes none of them
    if held is not None:
        return not held
    when = _made_at(bundle, m)
    return all(_made_at(bundle, p) <= when for p in (os.path.join(bundle.zone, n) for n in ('decor.svg', 'labels.json'))
               if os.path.exists(p))


def checked(bundle):
    """Whether `check` ran on this map.svg: the map.svg blob `check` recorded is the one there now (committing
    map.svg changes no blob). With no record (a check before records were kept), its report in the run folder is
    newer than map.svg. A check with errors is an open failure (`check_done`), for the coordinator to decide on
    before the review."""
    rep, m = os.path.join(bundle.root, 'check', 'report.md'), os.path.join(bundle.zone, 'map.svg')
    if not (os.path.exists(rep) and os.path.exists(m)):
        return False
    from . import made as MADE
    held = MADE.holds(bundle, 'check', [rep])
    if held is not None:
        return not held
    return os.path.getmtime(rep) >= _made_at(bundle, m)


def mapgen(*args):
    return 'mapgen ' + ' '.join(args)


def role_commands(bundle, role, feedback):
    from .sandbox import folder_of
    return [mapgen('agent-in', bundle.map, '--role', role, '--force'),
            f'start a remapster-{role} agent with the map key {bundle.map}, the sandbox {folder_of(bundle, role)}'
            + (f' and the feedback: {feedback}' if feedback else ''),
            mapgen('agent-out', bundle.map, '--role', role),
            mapgen('notes', 'pending', bundle.map, '--role', role, '--by', 'runner', '--what', '"pipeline run"')]


def next_step(bundle):
    """{step, why, commands}: what the runner does next on this map. step is a role, `compose`, `check`, `review`,
    `done`, or `decide` (with `stage` and `errors`) when a stage failed and the coordinator chooses: rerun or accept."""
    doc = record(bundle)
    loop = active(doc)
    for stage in AGENTS:                          # a role's failed agent-out waits for the coordinator, loop or not
        f = open_failure(bundle, stage)
        if f:
            return _decide(bundle, stage, f)
    f = open_failure(bundle, 'compose')
    if f:
        return _decide(bundle, 'compose', f)
    if loop:
        rnd = loop['rounds'][-1] if loop['rounds'] else None
        if rnd and rnd.get('sent_back') and rnd['done'] != rnd['redo']:
            step = next(s for s in rnd['redo'] if s not in rnd['done'])
            if step == 'check' and checked(bundle) and open_failure(bundle, 'check'):
                return _decide(bundle, 'check', open_failure(bundle, 'check'))
            why = (f'review loop {loop["loop"]}, round {rnd["round"]} of {REVIEWS} sent {len(rnd["findings"])} findings '
                   f'back ({", ".join(sorted({f["agent"] for f in rnd["findings"]}, key=AGENTS.index))}); fixes '
                   f'left: {", ".join(s for s in rnd["redo"] if s not in rnd["done"])}')
            return _step(bundle, step, why, rnd)
        k = len(loop['rounds']) + 1
        return _step(bundle, 'review', f'review loop {loop["loop"]}, review {k} of {REVIEWS}', None)
    if notes_only(bundle):
        n = doc['loops'][-1]['loop']
        return {'step': 'review', 'why': f'notes changed since review loop {n} ended: a new loop checks the map against '
                                         'them', 'commands': [mapgen('review', bundle.map, '--by', 'WHO')] +
                _step(bundle, 'review', '', None)['commands']}
    for role in AGENTS:
        if not role_done(bundle, role):
            return _step(bundle, role, f'the {role} has no run, approval or pending record for its inputs as they '
                                       'are now', None)
    if not composed(bundle):
        return _step(bundle, 'compose', 'map.svg is missing or older than the drawing, decor or labels', None)
    if not checked(bundle):
        return _step(bundle, 'check', 'no check of this map.svg in the run folder', None)
    if open_failure(bundle, 'check'):
        return _decide(bundle, 'check', open_failure(bundle, 'check'))
    loops = doc.get('loops', [])
    if not loops:
        return _step(bundle, 'review', 'the map has never been reviewed: loop 1 starts with the first review', None)
    last = loops[-1]
    return {'step': 'done', 'why': f'review loop {last["loop"]} completed ({last["end"]["how"]}); the map is ready for '
                                   'the owner',
            'commands': [f'to review again after people add notes (mapgen notes add {bundle.map} --role R ...): '
                         + mapgen('review', bundle.map, '--by', 'WHO')]}


def _step(bundle, step, why, rnd):
    if step in AGENTS:
        ids = [f['id'] for f in rnd['findings'] if f['agent'] == step] if rnd else []
        feedback = (f'fix the reviewer\'s notes {", ".join(ids)} in {step}.notes.json and name each id in a finding'
                    if ids else ('the earlier role changed; keep the reviewer\'s notes in your notes file' if rnd
                                 else ''))
        cmds = role_commands(bundle, step, feedback)
        return {'step': step, 'why': why, 'commands': cmds, 'feedback': {step: feedback}}
    elif step == 'compose':
        cmds = [mapgen('compose', bundle.map)]
    elif step == 'check':
        cmds = [mapgen('check', bundle.map)]
    else:
        from .sandbox import folder_of
        cmds = [mapgen('agent-in', bundle.map, '--role', ROLE, '--force'),
                f'start a remapster-reviewer agent with the map key {bundle.map} and the sandbox '
                f'{folder_of(bundle, ROLE)}',
                mapgen('agent-out', bundle.map, '--role', ROLE)]
    return {'step': step, 'why': why, 'commands': cmds}


def _decide(bundle, stage, f):
    """The coordinator's choice on a failed stage: rerun it (while reruns are left in this loop) or accept it."""
    n, left, k = len(failures(bundle, stage)), reruns_left(bundle, stage), cap(bundle)
    loop = loop_number(bundle)
    head = {'surveyor': 'agent-out refused the surveyor\'s trim', 'cartographer': 'agent-out refused the '
            'cartographer\'s drawing (drawcheck)', 'decorator': 'agent-out refused the decorator\'s decor and labels '
            '(decorcheck)', 'compose': 'compose failed', 'check': 'the final check failed'}[stage]
    why = (f'{head} with {len(f["errors"])} errors ({f["id"]}); failed runs in review loop {loop}: {n}, extra runs '
           f'left: {left} of {k}. The coordinator decides: ' + ('rerun or accept' if left and stage != 'compose' else
                                                                'rerun' if left else 'accept' if stage != 'compose'
                                                                else 'the owner'))
    cmds, feedback = [], {}
    accept_cmd = mapgen('accept', bundle.map, stage, '--by', 'WHO', '--why', "'...'")
    if stage in AGENTS:
        from .sandbox import ROLES as R
        if left:
            fb = (f'agent-out refused your last attempt; previous/ holds its {R[stage].check} report: fix its errors'
                  if stage != 'surveyor' else 'extract cover failed on your last trim: ' + '; '.join(f['errors']))
            feedback[stage] = fb
            rerun = role_commands(bundle, stage, fb)
            rerun[0] = mapgen('agent-in', bundle.map, '--role', stage, '--from-failed')
            cmds += [f'rerun: {c}' for c in rerun]
        cmds.append(f'or accept the failed attempt as it is: {accept_cmd}')
    else:
        roles = _blamed(f['errors'])
        if left:
            fb = (f'the final check of the map failed: ' if stage == 'check' else 'compose failed: ') + \
                '; '.join(f['errors'][:5]) + (f' (and {len(f["errors"]) - 5} more)' if len(f['errors']) > 5 else '')
            for r in roles:
                feedback[r] = fb
                cmds += [f'rerun the {r}: {c}' for c in role_commands(bundle, r, fb)]
            cmds.append(f'(or rerun another role the same way; compose and check follow, `mapgen next` lists them)')
        if stage == 'check':
            cmds.append(f'or accept the check as it is and go on to the review: {accept_cmd}')
    if not left:
        cmds.append(f'no rerun left: {k} extra runs used in review loop {loop}; the owner may raise the cap: '
                    + mapgen('reruns', bundle.map, '--cap', 'N', '--by', 'OWNER'))
    return {'step': 'decide', 'stage': stage, 'why': why, 'errors': f['errors'], 'commands': cmds,
            'feedback': feedback}


def _blamed(errors):
    """The roles a failed compose or check points at: drawcheck and the gates the cartographer, decorcheck the
    decorator."""
    roles = []
    for e in errors:
        r = 'decorator' if e.startswith('decorcheck') else 'cartographer'
        if r not in roles:
            roles.append(r)
    return sorted(roles, key=AGENTS.index) or ['cartographer']


def summary(bundle):
    """One line on the review loops for `stale` and `notes`, or None when the map has never been reviewed."""
    doc = record(bundle)
    loops = doc.get('loops', [])
    if not loops:
        return None
    last = loops[-1]
    rounds = last['rounds']
    head = f'loop {last["loop"]}, {len(rounds)} of {REVIEWS} reviews'
    if 'end' in last:
        return f'{head}, completed: {last["end"]["how"]}'
    if not rounds:
        return f'{head}, open: the first review is next'
    r = rounds[-1]
    to = ', '.join(f'{a} {sum(f["agent"] == a for f in r["findings"])}' for a in AGENTS
                   if any(f['agent'] == a for f in r['findings']))
    left = [s for s in r.get('redo', []) if s not in r.get('done', [])]
    return f'{head}, open: review {r["round"]} sent findings to {to}; ' + \
        (f'fixes left: {", ".join(left)}' if left else 'the next review is due')


def problems(bundle):
    """Format problems of reviewer.status.json; [] when clean or absent."""
    if not os.path.exists(path(bundle)):
        return []
    doc = record(bundle)
    out = []
    if doc.get('format') != N.STATUS_FORMAT or doc.get('role') != ROLE:
        out.append(f'{ROLE}.status.json: want format {N.STATUS_FORMAT} and role {ROLE}')
    for loop in doc.get('loops', []):
        if len(loop.get('rounds', [])) > REVIEWS:
            out.append(f'{ROLE}.status.json: loop {loop.get("loop")} has {len(loop["rounds"])} reviews, the limit is '
                       f'{REVIEWS}')
    for where, m in N.leaks(doc):
        out.append(f'{ROLE}.status.json: {where[1:]}: "{m}": status files reach agents, they must not draw on the art')
    return out
