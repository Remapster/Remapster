"""The reviewer's loop and the order of a run's steps (SPEC.md section 27, tooling plan B.4). Our own code.

After the decorator the map is composed and reviewed. The reviewer's round (out/review-delta.json) is merged into the
map's findings.json (findings.py), and the findings open after it decide: none of medium severity or worse for a role
ends the loop as completed; otherwise every open finding, low ones too, goes out with the round messages, from the
earliest role with one through the decorator, then compose and the reviewer again. A loop holds at most REVIEWS reviews:
after the fixes for the last one it ends, with those fixes unreviewed. `mapgen review <map>` starts a new loop on a
finished map, after the editors have added feedback.

A review that was taken but may have lost a medium+ finding on the way in (findings.loop_done False with no role to rerun)
is `held`: the reviewer sends it again, as the same review, which uses up none of the REVIEWS.

The loop's record is reviewer.status.json in the map's folder, written only here:

    {"format": "remapster-status/2", "role": "reviewer", "state": "review" | "fixing" | "completed",
     "loops": [{"loop": 1, "by": "coordinator", "at": "2026-12-17", "why": "after the decorator",
                "new_remarks": ["cartographer:westgate"],          # what the reviewer checks first
                "rounds": [{"round": 0, "at": ..., "reviewed": {"map.svg": "<git blob>", ...},
                            "findings": [{"id": "F001", "role": "cartographer", "cell": "H-9/b3",     # open after it
                                          "severity": "high", "category": "missing", "title": "..."}],
                            "sent_back": true, "redo": ["cartographer", "decorator", "compose"],
                            "done": ["cartographer"]}],             # or "held": true and how many "sends"
                "end": {"at": ..., "how": "...", "seen": ["cartographer:westgate", ...], "remarks": {id: hash}}}],
     "history": [{"at": ..., "by": ..., "what": ...}]}

`next_step` says what comes next, from the roles' records before any loop and from this file during one.

**Failures** (SPEC 22.7): two stages can fail. The surveyor's trim fails its cover check at agent-out: the surveyor runs
again with cover's output. compose fails on a file it cannot read: the role whose file that is runs again with the error,
then every later role, then compose. `fail` records the failure in the role's status file (compose: in this file). A
stage has at most RERUNS extra rounds after failures per review loop; then the run stops for the coordinator, who raises the cap
(`mapgen reruns`) or lets the surveyor's trim through (`mapgen accept`, recorded with who, when, why and the errors).
"""
import os
import re
import subprocess

from . import notes as N
from . import osys

REVIEWS = 8                                 # reviews per loop (the owner, 2026-12-19; 3 before)
FULL_REVIEWS = (0, REVIEWS - 1)             # r0 and the last: those that look at every drawn cell (looked.py)
SEVERITIES = ('critical', 'high', 'medium', 'low')
CATEGORIES = ('missing', 'wrong', 'correctness', 'readability', 'design')
AGENTS = ('surveyor', 'cartographer', 'decorator')
# The owner's rule (2026-12-17, 2026-12-19): while a finding of these severities is open for a role, every open finding
# goes back, low ones included; with only low ones open the loop ends, and they stay for the editor (findings.py).
SENDS_BACK = ('critical', 'high', 'medium')
AFTER = ('compose',)                        # the steps after the roles, before the next review
ROLE = 'reviewer'
ROUND = 'round.json'                        # what agent-in tells the reviewer about this review
CELL_RE = re.compile(r'([A-O])-(\d{1,2})(?:/([a-d])([1-4]))?$')
CELL, ORIGIN, CELLS, SUB = 128, 64, 15, 4   # the map's grid in px of the 2048 px map, as ximap draws it
CAP_SET = 'extra rounds per role or step and review loop set to'
RERUNS = 3                                  # extra rounds of a failed stage per review loop (the owner, 2026-12-17)
STAGES = AGENTS + AFTER                     # the stages that can fail, for the coordinator to decide on
CHECKS = {'cover': 'surveyor'}                            # a role by its check's name: the only role check left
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


def most(loop):
    """How many reviews the loop may have: REVIEWS, or what it was opened with (one after a zone review)."""
    return (loop or {}).get('reviews', REVIEWS)


def zone_round(bundle):
    """The zone review ([loop, round]) whose fixes run on the map now, or None."""
    return (active(record(bundle)) or {}).get('zone')


def note_ids(bundle):
    """['<role>:<id>'] of every note of the three roles and the reviewer, in file order."""
    return [f'{n["role"]}:{n["id"]}' for r in N.NOTE_ROLES for n in N.notes(bundle, r)]


def _next_loop(bundle, doc):
    """The number of the next loop: past every loop of this record and of findings.json, which outlives it."""
    from . import findings as F
    return max([len(doc.get('loops', []))] + [x.get('loop', 0) for x in F.load(bundle)['rounds']]) + 1


def named_roles(new_notes):
    """The roles the new remarks are for, in their order: those that rerun before the loop's first review."""
    return [r for r in AGENTS if any(n.split(':', 1)[0] == r for n in new_notes)]


def start(bundle, by, why):
    """Open a new loop. Refuses while one is open. When its new remarks name a role, the loop starts with the earliest
    one named, every later role after it and compose (`redo`, done as a round's are), then the review; notes for the
    reviewer alone start with the review. Returns the loop."""
    doc = record(bundle)
    if active(doc):
        raise SystemExit(f'{bundle.map}: review loop {active(doc)["loop"]} is still open; `mapgen next {bundle.map}` '
                         'says what comes next')
    loops = doc.get('loops', [])
    loop = {'loop': _next_loop(bundle, doc), 'by': by, 'at': N.today(), 'why': why,
            'new_remarks': _unseen(bundle, loops), 'rounds': []}
    named = named_roles(loop['new_remarks']) if loops else []          # loop 1 follows the roles' first runs
    if named:
        loop.update(redo=list(AGENTS[AGENTS.index(named[0]):] + AFTER), done=[])
    doc.update({'format': N.STATUS_FORMAT, 'role': ROLE, 'state': 'review', 'loops': loops + [loop]})
    _history(doc, by, f'loop {loop["loop"]} started: {why}' + (f'; first the {named[0]}' if named else ''))
    _write(bundle, doc)
    return loop


def open_for_zone(bundle, first, at):
    """The zone review sends the finished map back (zonereview.send_back): a loop of one round of fixes, from the role
    `first` or an earlier one the editors wrote a new note for, and one review. `at`: the zone review's [loop, round], so that a
    send-back that was stopped is not done twice. Returns the loop."""
    doc = record(bundle)
    loops = doc.get('loops', [])
    if loops and loops[-1].get('zone') == at:
        return loops[-1]
    if active(doc):
        raise SystemExit(f'{bundle.map}: review loop {active(doc)["loop"]} is still open')
    new = _unseen(bundle, loops)
    first = min([first, *named_roles(new)], key=AGENTS.index)
    loop = {'loop': _next_loop(bundle, doc), 'by': 'zone-reviewer', 'at': N.today(), 'why': f'zone review {name(*at)}',
            'new_remarks': new, 'rounds': [], 'reviews': 1, 'zone': at, 'redo': list(AGENTS[AGENTS.index(first):] + AFTER),
            'done': []}
    doc.update({'format': N.STATUS_FORMAT, 'role': ROLE, 'state': 'review', 'loops': loops + [loop]})
    _history(doc, 'zone-reviewer', f'loop {loop["loop"]} started: {loop["why"]}; first the {first}')
    _write(bundle, doc)
    return loop


def open_for_remarks(bundle, role, by):
    """agent-in for a role: when the editors' feedback for it is why it runs (next_step), the new loop opens now."""
    if active(record(bundle)) is None and next_step(bundle).get('opens') and next_step(bundle)['step'] == role:
        start(bundle, by, 'feedback changed since the last loop')


def begin(bundle, by, why):
    """`mapgen review`: a new loop on a finished map. A run that is over stays so, the next `mapgen run` begins a new one
    (debrief.renew). One of a zone run that still goes on is at work again. Returns the loop."""
    from . import advance, debrief, run
    from . import session as SN
    if not os.path.exists(SN.path(bundle)) or debrief.closed(bundle):
        return start(bundle, by, why)
    try:
        with run._flock(osys.run_lock(bundle.root), wait=False):      # not while the sweep packs it
            loop = start(bundle, by, why)
            SN.set_state(bundle, 'review', end=None)
            return loop
    except advance.Stop as e:
        raise SystemExit(str(e)) from None


def _unseen(bundle, loops):
    """The notes new or changed since the last loop that ended (one from before 2026-12-20 kept no hashes: the new)."""
    from . import session as SN
    end = next((x['end'] for x in reversed(loops) if 'end' in x), {})
    seen = set(end.get('seen', []))
    changed = SN.changed_notes(end['remarks'], SN.note_hashes(bundle, N.NOTE_ROLES)) if 'remarks' in end else []
    return [n for n in note_ids(bundle) if n not in seen or n in changed]


def late_notes(bundle, rnd):
    """The editors' remarks added or changed since the round's reviewer was given them (round.json's hashes)."""
    from . import session as SN
    return SN.changed_notes(rnd['remarks'], SN.note_hashes(bundle, N.NOTE_ROLES)) if 'remarks' in rnd else []


def _end(bundle, doc, loop, how):
    """Close the loop. It records the remarks seen and each role's inputs as they are: the review vouches for them, so an
    editor's note the last review found the map already follows sends no role back (`role_done`). Notes that came too
    late for the loop's last review are named, and are the first to check in the next loop."""
    from .sandbox import ROLES as R
    late = late_notes(bundle, loop['rounds'][-1]) if loop['rounds'] else []
    if late:
        how += f'; not reviewed, written after that review began: the remarks {", ".join(late)}'
    from . import session as SN
    loop['end'] = {'at': N.today(), 'how': how, 'seen': [n for n in note_ids(bundle) if n not in late],
                   'remarks': {n: h for n, h in SN.note_hashes(bundle, N.NOTE_ROLES).items() if n not in late},
                   'inputs': {r: N.blobs(bundle, R[r].reads) for r in AGENTS}}
    doc['state'] = 'completed'
    _history(doc, ROLE, f'loop {loop["loop"]} completed: {how}')


def open_for_review(bundle, by):
    """agent-in --role reviewer: refuse unless a review is what comes next; open a loop when none is open (loop 1 on a
    map never reviewed, or a new one when the editors' feedback changed since the last; `mapgen review` opens one by hand)."""
    nxt = next_step(bundle)
    if nxt['step'] != 'review':
        raise SystemExit(f'{bundle.map}: a review is not what comes next; next: {nxt["step"]} ({nxt["why"]}). '
                         f'`mapgen next {bundle.map}` lists the commands')
    if active(record(bundle)) is None:
        start(bundle, by, 'feedback changed since the last loop' if record(bundle).get('loops') else 'after the decorator')


def round_doc(bundle, check=True):
    """round.json, what the reviewer's sandbox says about this review: the loop and review number, the remarks to check
    first, the earlier reviews of this loop with their findings, and the git blobs of the files reviewed. It is made
    afresh at every refresh: the remarks to check are, for the loop's first review, every note not seen when the last
    loop ended, and for a later one every note added or changed since the last review; `remarks` keeps their hashes for
    the next review. `handoffs` is what the roles hand the reviewer, a word on an earlier role's work included: only
    the reviewer makes it a finding."""
    from .sandbox import REVIEW_FILES
    loop = active(record(bundle))
    if loop is None:
        raise SystemExit(f'{bundle.map}: no review loop is open; `mapgen next {bundle.map}` says what comes next')
    k = due(loop)
    if check and k >= most(loop):
        raise SystemExit(f'{bundle.map}: loop {loop["loop"]} has had its {most(loop)} reviews')
    from . import session as SN
    hashes = SN.note_hashes(bundle, N.NOTE_ROLES)
    last = loop['rounds'][-1] if loop['rounds'] else None
    seen = last or next((lp['rounds'][-1] for lp in reversed(record(bundle).get('loops', []))
                         if lp is not loop and lp.get('rounds') and lp['loop'] < loop['loop']), None)
    gone = SN.removed_notes(seen['remarks'], hashes) if seen and 'remarks' in seen else []    # since the last review
    if last is not None and 'remarks' in last:
        new = SN.changed_notes(last['remarks'], hashes)
    elif last is not None:                        # a review recorded before round.json kept the notes
        new = []
    else:
        new = list(dict.fromkeys(loop['new_remarks'] + [n for n in _unseen(bundle, record(bundle).get('loops', []))
                                                      if n in hashes]))
    return {'map': bundle.map, 'loop': loop['loop'], 'review': k, 'of': most(loop), 'full': k in FULL_REVIEWS and not loop.get('zone'), 'why': loop['why'],
            'new_remarks': new, 'removed_remarks': gone, 'remarks': hashes,
            'again': bool(held(loop)), 'sends': (held(loop) or {}).get('sends', 1 if held(loop) else 0),
             'handoffs': N.handoffs_to_reviewer(bundle),
            'earlier': [{'review': r['round'], 'sent_back': r['sent_back'], 'findings': r['findings']}
                        for r in loop['rounds']],
            'severities': list(SEVERITIES), 'categories': list(CATEGORIES), 'agents': list(AGENTS),
            'sends_back': list(SENDS_BACK), 'reviewed': N.blobs(bundle, REVIEW_FILES)}


def held(loop):
    """The open loop's last round while the reviewer has to send it again (nothing for a role to do), else None."""
    rnd = loop['rounds'][-1] if loop and loop.get('rounds') else None
    return rnd if rnd and rnd.get('held') else None


def name(loop, k):
    """How a review is called: r2, or in a later loop `loop 2 r0`."""
    return f'loop {loop} r{k}' if loop > 1 else f'r{k}'


def due(loop):
    """The round of the review that is due in the loop, from 0: a held one's own, else the next."""
    return held(loop)['round'] if held(loop) else len(loop['rounds'])


def take(bundle, delta, reviewed, by=ROLE, notes=None, told=None):
    """Record one review of the open loop: its delta merged into findings.json, and from what is open then, the steps to
    redo, or the loop's end, or the round held for the reviewer to send again. `notes` (round.json's) are the editors'
    feedback as this review saw them, so the next review is asked about those changed since. `told` (a dict) gets the
    merge's `report` and `skipped`, for the reviewer. Returns the round. SystemExit, with nothing written, on a delta
    with nothing in it that is known."""
    from . import findings as F
    doc = record(bundle)
    loop = active(doc)
    if loop is None:
        raise SystemExit(f'{bundle.map}: no review loop is open')
    again = held(loop)
    k = due(loop)
    if k >= most(loop):
        raise SystemExit(f'{bundle.map}: loop {loop["loop"]} has had its {most(loop)} reviews')
    found = F.load(bundle)
    if isinstance(delta, dict) and reviewed and any(delta.get(x) is not None for x in F.CONTENT):
        delta = {**delta, 'reviewed': reviewed}   # mg's own record of the files, not the agent's
    last = found['rounds'][-1] if found['rounds'] else {}
    sent = again.get('sends', 1) if again else 0
    from . import session as SN
    # merged, but stopped before this record was written
    if (last.get('loop'), last.get('round')) == (loop['loop'], k) and last.get('sends', 1) > sent \
            and last.get('reviewed') == reviewed:
        got = F.Merged((SN.last_run(bundle, ROLE) or {}).get('report', []), last.get('skipped', []))
    else:
        got = F.merge_delta(found, delta, loop['loop'], k, resend=bool(again))
    if told is not None:
        told.update(report=got.report, skipped=got.skipped)
    roles = F.route(found)
    over = bool(roles and loop.get('zone'))       # its one review: what is still open is the zone review's to send again
    roles = [] if over else roles
    still = [f for f in found['findings'] if f['status'] == 'open']
    rnd = {'round': k, 'at': N.today(), 'reviewed': reviewed, 'sent_back': bool(roles), 'findings': [
        {x: f[x] for x in ('id', 'role', 'cell', 'severity', 'category', 'title') if x in f} for f in still]}
    if notes is not None:
        rnd['remarks'] = notes
    if roles:
        rnd.update({'redo': roles + list(AFTER), 'done': []})
    elif not over and not F.loop_done(found):
        rnd['held'] = True
    if again:
        rnd['sends'] = sent + 1
        loop['rounds'][-1] = rnd
    else:
        loop['rounds'].append(rnd)
    c = F.counts_text(F._counts([f for f in still if f['role'] in AGENTS]))
    _history(doc, by, f'loop {loop["loop"]} r{k}: open for the roles: {c}' +
             (f', sent back from the {roles[0]}' if roles else ', to be sent again' if rnd.get('held') else ''))
    late = late_notes(bundle, rnd) if not roles and not rnd.get('held') and k + 1 < most(loop) else []
    if late:                                      # an editor's remark is never passed over: another review
        rnd['late_remarks'] = late
        doc['state'] = 'review'
        _history(doc, by, f'another review: {", ".join(late)} written while the reviewer worked')
    elif not roles and not rnd.get('held'):
        _end(bundle, doc, loop, f'the one review after {loop["why"]}, open: {c}' if over else f'r{k}: no open medium+')
    else:
        doc['state'] = 'fixing' if roles else 'review'
    SN.update_run(bundle, ROLE, report=got.report, skipped=got.skipped)     # before the files: a stop loses no word of it
    F.save(bundle, found)                         # first: the loop's record alone would claim a review nobody can read
    _write(bundle, doc)
    return rnd


def taken(bundle, asked):
    """The round recorded for the review round.json (`asked`) asks for, when it was taken already: agent-out was stopped
    after it wrote the record. None otherwise."""
    for loop in record(bundle).get('loops', []):
        if loop['loop'] == asked['loop'] and 'sends' in asked:
            return next((r for r in loop['rounds'] if r['round'] == asked['review']
                         and r.get('sends', 1) == asked['sends'] + 1), None)
    return None


def redo(rnd):
    """A round's steps to redo, without `check`, which left the loop (2026-12-19) but older rounds still list."""
    return [s for s in rnd.get('redo', []) if s in STAGES]


def done_of(rnd):
    """A round's steps done, without `check` (as `redo`): a round saved before 2026-12-19 may list it in both."""
    return [s for s in rnd.get('done', []) if s in STAGES]


def step_done(bundle, step):
    """Note that a step of the open loop's fixes is done (a role's agent-out, compose). A step undoes the ones
    after it, which must run again. After the fixes of the loop's last review, the loop ends as completed. A role's
    run also counts for the reruns a failed compose asked for. Returns True when it recorded something in the loop."""
    doc = record(bundle)
    f = _compose_failure(doc)
    if f and step in again_of(f) and again_of(f).index(step) <= len(f.get('done', [])):      # in its turn
        f.update(again=again_of(f), done=f.get('done', [])[:again_of(f).index(step)] + [step])
        _write(bundle, doc)
    loop = active(doc)
    rnd = loop['rounds'][-1] if loop and loop['rounds'] else loop if loop and loop.get('redo') else None
    if not rnd or not (rnd.get('sent_back') or rnd is loop) or step not in redo(rnd):
        return False
    i = rnd['redo'].index(step)
    rnd['done'] = [s for s in done_of(rnd) if rnd['redo'].index(s) < i] + [step]
    if rnd['done'] == redo(rnd):
        if rnd is not loop and rnd['round'] + 1 >= most(loop):
            _end(bundle, doc, loop, f'{REVIEWS} reviews; the fixes after r{REVIEWS - 1} are not reviewed')
        else:
            doc['state'] = 'review'
    _write(bundle, doc)
    return True


# ---- failures --------------------------------------------------------------------------------

def stage_of(name):
    """A stage by its name or its check's (cover is the surveyor's); SystemExit for anything else."""
    stage = CHECKS.get(name, name)
    if stage not in STAGES:
        raise SystemExit(f'{name!r} is no role or step: one of {", ".join(STAGES)} (or cover)')
    return stage


def _doc(bundle, stage):
    return N.status(bundle, stage if stage in AGENTS else ROLE)


def _save(bundle, stage, doc):
    N._write_status(bundle, stage if stage in AGENTS else ROLE, doc)


def loop_number(bundle):
    """The review loop a failure counts against: the open one, else the next one (the run before loop 1 is loop 1's)."""
    doc = record(bundle)
    return active(doc)['loop'] if active(doc) else _next_loop(bundle, doc)


def cap(bundle):
    """Extra rounds per stage per loop: RERUNS unless the editor raised it (`mapgen reruns`)."""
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
        f.update(inputs=N.blobs(bundle, COMPOSED), again=list(AGENTS[AGENTS.index(whose(errors)):]), done=[])
    doc['history'] = hist + [{'by': stage if stage in AGENTS else 'pipeline', 'at': N.today(), 'what': what,
                              'failed': f}]
    _save(bundle, stage, doc)
    return f


def passed(bundle, stage):
    """compose ran without errors: closes its open failure, if any."""
    if open_failure(bundle, stage):
        doc = _doc(bundle, stage)
        doc['history'] = doc.get('history', []) + [{'by': 'pipeline', 'at': N.today(), 'what': f'{stage} passed',
                                                    'passed': stage}]
        _save(bundle, stage, doc)


def open_failure(bundle, stage):
    """The stage's last failure while nothing has closed it (a role's later run, accept or approval; a later pass of
    compose, or an editor's change to what it composes before any role ran again), else None."""
    for h in reversed(_doc(bundle, stage).get('history', [])):
        f = h.get('failed')
        if f and f['stage'] == stage:
            if stage == 'compose' and not f.get('done') and f.get('inputs') != N.blobs(bundle, COMPOSED):
                return None
            return f
        if stage in AGENTS and ('inputs' in h or 'commit' in h):
            return None
        if h.get('passed') == stage or (h.get('accepted') or {}).get('stage') == stage:
            return None
    return None


def _compose_failure(doc):
    """compose's last failure in the loop's record, unless compose passed since."""
    for h in reversed(doc.get('history', [])):
        if (h.get('failed') or {}).get('stage') == 'compose':
            return h['failed']
        if h.get('passed') == 'compose':
            return None
    return None


def whose(errors):
    """The role whose file a failed compose could not read: the earliest of those its errors name."""
    return _blamed(errors) or 'cartographer'


def _blamed(errors):
    """The role whose file the errors name, or None."""
    text = ' '.join(errors)
    for role, names in (('surveyor', ('trim.json',)), ('cartographer', ('drawing.svg',)),
                        ('decorator', ('decor.svg', 'labels.json'))):
        if any(n in text for n in names):
            return role
    return None


def again_of(f):
    """The roles a failed compose sends round again: the one whose file it could not read and every later one."""
    return f.get('again') or list(AGENTS[AGENTS.index(whose(f['errors'])):])


def failures(bundle, stage, loop=None):
    """The stage's failures in the loop (default: the current one)."""
    loop = loop or loop_number(bundle)
    return [h['failed'] for h in _doc(bundle, stage).get('history', [])
            if (h.get('failed') or {}).get('stage') == stage and h['failed']['loop'] == loop]


def reruns_left(bundle, stage):
    """Extra rounds the stage may still have in this loop: the first run is free, each failure after it used one."""
    return max(0, cap(bundle) - max(0, len(failures(bundle, stage)) - 1))


def may_rerun(bundle, role):
    """agent-in for a role: refuse when the role's open failure has used this loop's extra rounds. Only an accept,
    or a higher cap, goes on from there."""
    for stage in (role,):
        if open_failure(bundle, stage) and not reruns_left(bundle, stage):
            raise SystemExit(f'{bundle.map}: {stage} failed {len(failures(bundle, stage))} times in review loop '
                             f'{loop_number(bundle)}, its {cap(bundle)} extra rounds are used: accept it '
                             f'(mapgen accept {bundle.map} {stage} --by WHO --why ...) or raise the cap '
                             f'(mapgen reruns {bundle.map} --cap N --by WHO)')


def accept(bundle, name, by, why, repo='.'):
    """`mapgen accept <map> <stage> --by WHO --why WHY`: the coordinator lets the stage's open failure through: the
    role's failed attempt goes to zones/ from its sandbox. Recorded with who, when, why and the errors, for the report
    and the PR. Returns the accept."""
    if not (by and why and why.strip()):
        raise SystemExit('accept: say who accepts (--by) and why (--why)')
    if name == ROLE:
        return _accept_cells(bundle, by, why.strip())
    stage = stage_of(name)
    f = open_failure(bundle, stage)
    if f is None:
        raise SystemExit(f'{bundle.map}: {stage} has no open failure to accept; `mapgen next {bundle.map}` says what '
                         'comes next')
    if stage == 'compose':
        raise SystemExit(f'{bundle.map}: compose made no map to accept: rerun the role its errors name')
    acc = {'stage': stage, 'failure': f['id'], 'loop': f['loop'], 'by': by, 'at': N.today(), 'why': why.strip(),
           'errors': f['errors']}
    from . import sandbox
    sandbox.accept(bundle, stage, f, acc, repo)
    return acc


def _accept_cells(bundle, by, why):
    """The coordinator takes a review whose reviewer did not look at enough cells (looked.py): the next step goes on with
    its agent-out. Returns the accept."""
    from . import looked
    from . import session as SN
    held_back = looked.why_stopped(bundle)
    if not held_back:
        raise SystemExit(f'{bundle.map}: no review waits for an accept; `mapgen next {bundle.map}` says what comes next')
    e = SN.last_run(bundle, ROLE)
    acc = {'stage': ROLE, 'failure': f'loop-{e["loop"]}-r{e["review"]}-cells', 'loop': e['loop'], 'by': by, 'at': N.today(),
           'why': why, 'errors': [looked.said(e['looked'])]}
    doc = record(bundle)
    if not any(a['failure'] == acc['failure'] for a in doc.get('accepted', [])):      # stopped between the two writes
        doc['accepted'] = doc.get('accepted', []) + [acc]
        _history(doc, by, f'loop {e["loop"]} r{e["review"]} accepted with cells not looked at: {why}')
        _write(bundle, doc)
    SN.update_run(bundle, ROLE, cells_accepted=acc['failure'])
    return acc


def once_more(bundle, by):
    """`mapgen review --again`: the coordinator sends a review that stopped for its cells back once more."""
    from . import looked
    from . import session as SN
    if not looked.why_stopped(bundle):
        raise SystemExit(f'{bundle.map}: no review stopped for its cells; `mapgen next {bundle.map}` says what comes next')
    doc = record(bundle)
    _history(doc, by, 'the review is sent back once more for its cells')
    _write(bundle, doc)
    SN.update_run(bundle, ROLE, once_more=looked.sent(bundle) + 1)


def set_cap(bundle, n, by):
    """`mapgen reruns <map> --cap N --by WHO`: the coordinator sets how many extra rounds a stage has per loop. The run
    notes it, for the PR (`raised_md`)."""
    from . import session as SN
    if n < 0:
        raise SystemExit('reruns: the cap is 0 or more')
    doc = record(bundle)
    doc.update({'format': N.STATUS_FORMAT, 'role': ROLE, 'reruns': n})
    _history(doc, by, f'{CAP_SET} {n}')
    _write(bundle, doc)
    if os.path.exists(SN.path(bundle)):
        SN.put(bundle, caps=SN.load(bundle).get('caps', []) + [{'n': n, 'by': by, 'at': N.today()}])


def accepted(bundle):
    """Every accept recorded on the map, in stage order: what the coordinator let through, for the report and the
    PR."""
    return [a for st in AGENTS + (ROLE,) for a in N.status(bundle, st).get('accepted', [])]


def accepted_md(bundle):
    """The accepts as markdown lines (none: []), for the report and the PR."""
    return accepted_lines(accepted(bundle))


def raised_md(bundle):
    """The changes of the cap on extra rounds during this run as markdown lines (none: []), for the PR."""
    from . import session as SN
    return [f'- {CAP_SET} {c["n"]}, by {c["by"]} on {c["at"]}' for c in SN.load(bundle).get('caps', [])]


def accepted_lines(accepts):
    out = []
    for a in accepts:
        out.append(f'- {a["stage"]}, loop {a["loop"]}: accepted by {a["by"]} on {a["at"]} with {len(a["errors"])} '
                   f'errors ({a["failure"]}): {a["why"]}')
        out += [f'  - {e}' for e in a['errors']]
    return out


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


def records(bundle, role):
    """The role's last approval, pending entry and agent-out run, and the end of the last review loop: those that hold
    its `inputs`."""
    doc = N.status(bundle, role)
    recs = doc.get('approvals', [])[-1:] + doc.get('pending', [])[-1:] + \
        [h for h in doc.get('history', []) if 'inputs' in h][-1:]
    ends = [lp['end'] for lp in record(bundle).get('loops', []) if 'end' in lp][-1:]
    recs += [{'inputs': e['inputs'][role]} for e in ends if role in e.get('inputs', {})]
    return [r for r in recs if 'inputs' in r]


def role_done(bundle, role):
    """Whether one of the role's last records holds its inputs as they are now."""
    from .sandbox import ROLES as R
    now = N.blobs(bundle, R[role].reads)
    return any(not N._diff(N._current(r['inputs'], R[role].reads), now) for r in records(bundle, role))


def notes_only(bundle):
    """Whether, since the last review loop ended, only feedback files changed among the roles' inputs (the editors added
    feedback to a finished map): then the map goes back to review, not to the roles (the editor's restart at review)."""
    from .sandbox import ROLES as R
    ends = [lp['end'] for lp in record(bundle).get('loops', []) if 'end' in lp][-1:]
    if not ends or 'inputs' not in ends[0]:
        return False
    changed = []
    for role in AGENTS:
        if not role_done(bundle, role):
            was = N._current(ends[0]['inputs'].get(role, {}), R[role].reads)
            changed += [d.split(' ', 1)[1] for d in N._diff(was, N.blobs(bundle, R[role].reads))]
    return bool(changed) and all(c.endswith('.feedback.json') for c in changed)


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


def mapgen(*args):
    return 'mapgen ' + ' '.join(args)


def next_step(bundle):
    """What comes next on this map: {step, why, commands}, with step a role, `compose`, `review`, `done`, or `coordinator` when
    a stage has used its extra rounds and the coordinator decides. `done` has `left`: lines on the medium+ findings still open.
    After a failure also `cause` (cover, compose: the failed stage itself, upstream: a later role after it, resend), and
    for the failed stage's role `errors`."""
    doc = record(bundle)
    loop = active(doc)
    for stage in AGENTS:
        f = open_failure(bundle, stage)
        if f:
            cause = next((c for c, r in CHECKS.items() if r == stage), 'failed')
            return _again(bundle, stage, stage, f, f'the {stage} runs again after {f["id"]}', cause)
    f = open_failure(bundle, 'compose')
    if f:
        left = [r for r in again_of(f) if r not in f.get('done', [])]
        if left:
            first = left[0] == again_of(f)[0]
            if not _blamed(f['errors']):          # everyone who reruns may be the one: each gets the errors
                got = _again(bundle, 'compose', left[0], f, f'compose failed ({f["id"]}) and its errors name no file: the '
                             f'{left[0]} runs again', 'compose')
                return got if got['step'] == 'coordinator' else {**got, 'errors': got['errors'] + [
                    'no file could be named as the cause: look whether something in yours is']}
            return _again(bundle, 'compose', left[0], f, f'compose failed ({f["id"]}): '
                          + (f'the {left[0]}, whose file it could not read, runs again' if first else
                             f'the {left[0]} runs again after the {again_of(f)[0]}'), 'compose' if first else 'upstream')
        return _step(bundle, 'compose', f'the roles ran again after {f["id"]}')
    if loop:
        rnd = loop['rounds'][-1] if loop['rounds'] else None
        if rnd and rnd.get('sent_back') and done_of(rnd) != redo(rnd):
            step = next(s for s in redo(rnd) if s not in done_of(rnd))
            return _step(bundle, step, f'review loop {loop["loop"]}, r{rnd["round"]} (at most {most(loop)} reviews) left '
                         f'{len(rnd["findings"])} findings open '
                         f'({", ".join(sorted({f["role"] for f in rnd["findings"]}, key=_agent))}); fixes left: '
                         f'{", ".join(s for s in redo(rnd) if s not in done_of(rnd))}')
        if not rnd and done_of(loop) != redo(loop):                   # the editors' feedback named a role
            step = next(s for s in redo(loop) if s not in done_of(loop))
            return _step(bundle, step, f'review loop {loop["loop"]} began with ' + (
                loop['why'] if loop.get('zone') else f'feedback for the {redo(loop)[0]}') + f'; before '
                         f'its first review: {", ".join(s for s in redo(loop) if s not in done_of(loop))}')
        why = f'review loop {loop["loop"]}, r{due(loop)} (at most {most(loop)} reviews)'
        if rnd and rnd.get('late_remarks'):
            why += f': feedback written while the reviewer worked ({", ".join(rnd["late_remarks"])})'
        if held(loop):
            n = rnd.get('sends', 1)
            why += ': a finding may have been lost on the way in, so the reviewer sends it again'
            if n > cap(bundle):
                return _owner(bundle, why + f'; it was sent {n} times', [])
            return {**_step(bundle, 'review', why), 'cause': 'resend'}
        return _step(bundle, 'review', why)
    if notes_only(bundle):
        n, named = doc['loops'][-1]['loop'], named_roles(_unseen(bundle, doc['loops']))
        if named:
            return {**_step(bundle, named[0], f'feedback for the {" and the ".join(named)} changed since review loop {n} '
                                              f'ended: a new loop starts with the {named[0]}'), 'opens': True}
        return _step(bundle, 'review', f'feedback changed since review loop {n} ended: a new loop checks the map against '
                                       'them')
    for role in AGENTS:
        if not role_done(bundle, role):
            return _step(bundle, role, f'the {role} has no run, approval or pending record for its inputs as they '
                                       'are now')
    if not composed(bundle):
        return _step(bundle, 'compose', 'map.svg is missing or older than the drawing, decor or labels')
    loops = doc.get('loops', [])
    if not loops:
        return _step(bundle, 'review', 'the map has never been reviewed: loop 1 starts with the first review')
    last = loops[-1]
    return {'step': 'done', 'why': f'review loop {last["loop"]} completed ({last["end"]["how"]}); the map is ready for '
                                   'the editors',
            'left': _left(bundle),
            'commands': [f'to review again after the editors add feedback (mapgen feedback add {bundle.map} --role R ...): '
                         + mapgen('review', bundle.map, '--by', 'WHO') + ', then ' + mapgen('run', bundle.map)]}


def _left(bundle):
    """Lines on the open critical, high and medium findings of a map whose loop has ended: nobody reviewed the last fixes."""
    from . import findings as F
    left = F.open_medplus(F.load(bundle))
    if not left:
        return []
    return [f'still open, the last fixes were not reviewed ({len(left)}):'] + [
        f'  {f["id"]} {f["severity"]} {f["cell"]} ({f["role"]}): {f["title"]}' for f in left]


def _agent(a):
    """Sort key: the roles in their order, then data and compose."""
    return AGENTS.index(a) if a in AGENTS else len(AGENTS)


def _step(bundle, step, why):
    return {'step': step, 'why': why, 'commands': [mapgen('run', bundle.map)]}


def _owner(bundle, why, commands):
    return {'step': 'coordinator', 'why': why + ': the coordinator decides', 'commands': commands + [
        f'allow more extra rounds (N is the total, now {cap(bundle)}): ' + mapgen('reruns', bundle.map, '--cap', 'N', '--by', 'WHO')
        + ', then ' + mapgen('run', bundle.map)]}


def _again(bundle, stage, role, f, why, cause):
    """The role to run again for a failed stage, with the errors verbatim; the coordinator's once its extra rounds are used."""
    let = [f'or let the failed trim through: {mapgen("accept", bundle.map, stage, "--by", "WHO", "--why")} \'...\''] \
        if stage in AGENTS else []
    if not reruns_left(bundle, stage):
        return {**_owner(bundle, f'{stage} failed {len(failures(bundle, stage))} times in review loop '
                         f'{loop_number(bundle)} and has used its {cap(bundle)} extra rounds', let), 'errors': f['errors']}
    out = _step(bundle, role, why)
    out['commands'] += let
    out['cause'] = cause
    if cause != 'upstream':
        out['errors'] = f['errors']
    return out


def summary(bundle):
    """One line on the review loops for `stale` and `feedback`, or None when the map has never been reviewed."""
    doc = record(bundle)
    loops = doc.get('loops', [])
    if not loops:
        return None
    last = loops[-1]
    rounds = last['rounds']
    head = f'loop {last["loop"]}, {len(rounds)} of {most(last)} reviews'
    if 'end' in last:
        return f'{head}, completed: {last["end"]["how"]}'
    if not rounds:
        left = [s for s in last.get('redo', []) if s not in last.get('done', [])]
        return f'{head}, open: ' + (f'{"the zone review is" if last.get("zone") else "the feedback is"} for {", ".join(left)} first, then the review' if left
                                    else 'the first review is next')
    r = rounds[-1]
    if held(last):
        return f'{head}, open: the reviewer sends r{r["round"]} again'
    if r.get('late_remarks'):
        return f'{head}, open: the next review is due, for feedback written during r{r["round"]}'
    to = ', '.join(f'{a} {sum(f["role"] == a for f in r["findings"])}' for a in AGENTS
                   if any(f['role'] == a for f in r['findings']))
    left = [s for s in redo(r) if s not in done_of(r)]
    return f'{head}, open: r{r["round"]} sent findings to {to}; ' + \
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
        if len(loop.get('rounds', [])) > most(loop):
            out.append(f'{ROLE}.status.json: loop {loop.get("loop")} has {len(loop["rounds"])} reviews, the limit is '
                       f'{most(loop)}')
    for where, m in N.leaks(doc):
        out.append(f'{ROLE}.status.json: {where[1:]}: "{m}": status files reach the roles, they must not draw on the art')
    return out
