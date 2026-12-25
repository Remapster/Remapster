"""The text of a pull request (SPEC 29, 33): `<run>/pr/body.md` of a map, or of a zone with several. Our own code.

It is for the editor, who decides on it: the picture of each map that changed against the base, the open findings, what the
coordinator let through or decided, what went wrong and what each role did, the time and the cost. Figures of single steps
stay in the run folder (`mapgen timings`).

**Issues and role history** are this run's entries in zones/<zone>/debrief.json and <role>.history.json (debrief.py, history.py;
SPEC 34), joined by the run's start. They are short here; the files have the rest.

**The pictures** are zones/<zone>/<id>/renders/map.webp (picture.py) at the commit that made them, in the form GitHub's
documentation gives for issues and pull requests, `../blob/<commit>/<path>?raw=true`. In a private repository it shows to
signed-in people who may read it. The commit has to be pushed; it stays when the branch goes, so the text holds after the
merge too.

**Length**: GitHub takes 65,536 characters. What does not fit goes in the order of LEAST_FIRST, from the last map on; a
picture never does.
"""
import datetime
import os
import subprocess
from typing import NamedTuple

from . import alternate as AL
from . import compare
from . import findings as F
from . import history as H
from . import notes as N
from . import picture
from . import progress as P
from . import review as R
from . import session as SN
from .imgio import atomic_write

BODY = 60_000                               # characters of a text; GitHub takes 65,536, and a signature is added
KEEP = None                                 # the rank of what always stays
LEAST_FIRST = {'time': 'times of single maps', 'history': 'role history', 'roles': 'remarks of the roles',
               'low': 'low findings', 'changes': 'changes against the original', 'failures': 'issues', 'decided': 'decisions', 'open': 'open findings'}
SETUP, DEBRIEF, REST = 'setup', 'debrief', 'rest'
PHASES = {SETUP: 'Setup', 'surveyor': 'Surveyor', 'cartographer': 'Cartographer', 'decorator': 'Decorator',
          'reviewer': 'Reviewer', SN.ZONE_REVIEWER: 'Zone reviewer',
          DEBRIEF: 'Debrief', REST: 'Compose, commits, progress notes'}
STEPS = {'setup': SETUP}                    # mg's steps that are a phase; those for a role count as the role's
WAITS = ('lock wait', 'agent wait', 'limit wait')          # mg's steps that are no work
SEVERITIES = ('critical', 'high', 'medium', 'low')
STILL = 60                                  # seconds without work: less is a moment between two steps
MOST_OF_MAP, MOST_OF_ZONE = 8, 15           # lines of Issues; a critical one always has its line


class Part(NamedTuple):
    rank: str | None
    text: str


def flat(text, most=None):
    """The text on one line, cut at a word's end when it is longer than `most`."""
    text = ' '.join(str(text).split())
    return text if not most or len(text) <= most else (text[:most].rsplit(None, 1) or [''])[0] + ' …'


def fit(parts, most=BODY):
    """The parts as one text of at most `most` characters, as far as KEEP allows."""
    parts, gone = [p for p in parts if p.text], {}

    def text():
        note = 'Left out for length: ' + ', '.join(f'{LEAST_FIRST[r]} ({n})' for r, n in gone.items()) + '.' if gone else ''
        return '\n\n'.join([p.text for p in parts] + [note] * bool(note)) + '\n'
    for rank in LEAST_FIRST:
        while len(text()) > most and any(p.rank == rank for p in parts):
            del parts[max(i for i, p in enumerate(parts) if p.rank == rank)]
            gone[rank] = gone.get(rank, 0) + 1
    return text()


# ---- the picture ----------------------------------------------------------------------------------------------------

def _git(bundle, *args):
    """git in the map's folder: what it says, or None."""
    p = subprocess.run(['git', '-C', bundle.zone, *args], capture_output=True, text=True, encoding='utf-8',
                       stdin=subprocess.DEVNULL)
    return p.stdout.strip() or None if not p.returncode else None


def base(bundle):
    """The commit the pull request is against: where the branch left origin/master; once that has the branch, where the
    run began."""
    fork = _git(bundle, 'merge-base', N.MAIN, 'HEAD')
    return fork if fork and fork != _git(bundle, 'rev-parse', 'HEAD') else SN.load(bundle).get('base') or fork


def changed(bundle):
    """Whether the map is another than at the base."""
    was = base(bundle)
    old, new = (_git(bundle, 'rev-parse', '--verify', '-q', f'{at}:./map.svg') if at else None for at in (was, 'HEAD'))
    return new is not None and old != new


def picture_md(bundle, name):
    """The picture of a map that changed, or why there is none."""
    if SN.load(bundle).get('roles') and SN.load(bundle).get('state') != 'ended':
        return 'No picture: the map is not finished.'
    made = [x for x in SN.load(bundle).get('steps', []) if x['step'] == 'picture']
    at = _git(bundle, 'log', '-1', '--format=%H', '--diff-filter=AM', '--', picture.FILE)
    if made and not made[-1].get('ok') or not at or not _git(bundle, 'rev-parse', '-q', '--verify', f'HEAD:./{picture.FILE}'):
        return f'No picture: it could not be made. `mapgen picture {bundle.map}` tries again.'
    was = base(bundle)
    old, new = (_git(bundle, 'rev-parse', '-q', '--verify', f'{c}:./{picture.FILE}') if c else None for c in (was, 'HEAD'))
    if old == new:
        return 'It looks the same as before.'
    folder = _git(bundle, 'rev-parse', '--show-prefix') or ''
    alt = name.replace('[', '(').replace(']', ')')
    both = SN.load(bundle).get('compare') or {}      # of a run for a regeneration ticket (compare.py)
    shown = f'![{alt}](../blob/{at}/{folder}{picture.FILE}?raw=true)' if (both.get('old'), both.get('new')) != (old, new) else \
        f'![{alt}, before and after](../blob/{both["commit"]}/{folder}{compare.FILE}?raw=true)'
    if not AL.is_one(bundle):
        return shown
    of = AL.read(os.path.join(bundle.zone, AL.PATCH))[0]
    its = f'zones/{of}/{picture.FILE}'
    at = _git(bundle, 'log', '-1', '--format=%H', '--diff-filter=AM', '--', f':/{its}')
    return shown if not at else (f'| This map | Its original, {of} |\n|---|---|\n| {shown} | ![{of}](../blob/{at}/{its}?raw=true) |')


def closes(bundles):
    """The line that closes the regeneration tickets claimed for these maps when the pull request is merged, or ''."""
    from . import ticket
    numbers = [n for n in (ticket.number(b) for b in bundles) if n]
    return ', '.join(f'{"c" if i else "C"}loses #{n}' for i, n in enumerate(numbers)) + '.' * bool(numbers)


def against_original(bundle):
    """What an alternate has otherwise than its original, as lines by cell; [] for any other map."""
    from . import differs
    if not AL.is_one(bundle):
        return []
    found, still = differs.changes(bundle)
    out, by = [], {}
    for f in found:
        by.setdefault((f['places'][0] if f['places'] else 0, f['cell']), []).append(f)
    for (at, cell), fs in sorted(by.items(), key=lambda x: (not x[0][0], x[0])):
        n = [f'{sum(f["what"] == w for f in fs)} {w}' for w in ('new', 'changed', 'gone') if any(f['what'] == w for f in fs)]
        out.append(f'- {cell}{f", listed place {at}" if at else ""}: {", ".join(n)}. ' + flat(', '.join(f'`{f["id"]}`' for f in fs), 200))
    beside = sorted({f['cell'] for f in found if f['beside']})
    listed = len((differs.read(bundle) or {'places': []})['places'])
    return out + [f'- Of {listed} places where the game differs, {len(still)} have no change on the map.',
                  f'- Changes away from the listed places and the exits: {", ".join(beside) or "none"}.']


# ---- time and cost ----------------------------------------------------------------------------------------------------

class Work(NamedTuple):
    phase: str
    start: float                            # seconds since the epoch
    end: float
    cost: float
    sessions: int                           # of a role; the debrief's are the copies it asked


def _epoch(stamp):
    try:
        return datetime.datetime.fromisoformat(stamp).timestamp()
    except (TypeError, ValueError):
        return None


def works(bundle):
    """([Work], [(start, end) of a wait for a lock, a slot or a usage limit]) of a run."""
    from .run import timing_rows
    out, waits = [], []
    for start, what, round_, _, wall, _, _, _, cost in timing_rows(bundle):
        t = _epoch(start)
        if t is None:
            continue
        span = (t, t + (wall or 0))
        step, _, role = what.removeprefix('mg ').partition(' (')
        if what == f'mg {DEBRIEF}':               # below: its row lacks the sessions
            continue
        if not what.startswith('mg '):
            out.append(Work(step, *span, cost or 0, int(not role and 'sent back' not in str(round_))))
        elif step in WAITS:
            waits.append(span)
        else:
            out.append(Work(role.rstrip(')') or STEPS.get(step, REST), *span, 0, 0))
    for x in SN.load(bundle).get('steps', []):
        t = _epoch(x['start']) if x['step'] == DEBRIEF else None
        if t is not None:
            out.append(Work(DEBRIEF, t, t + x['s'], x.get('cost_usd') or 0, x.get('sessions') or 0))
    return out, waits


def union(spans):
    """The spans as [[start, end]] in order, none touching another."""
    out = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def length(spans):
    return sum(b - a for a, b in spans)


def less(span, holes):
    """The parts of a span outside the holes (a union)."""
    out, a = [], span[0]
    for x, y in holes:
        if y > a and x < span[1]:
            out += [(a, x)] * (x > a)
            a = max(a, y)
    return out + [(a, span[1])] * (span[1] > a)


class Times(NamedTuple):
    phases: dict                            # phase: [sessions, seconds, dollars]
    total: float                            # seconds from the first start to the last end
    waiting: float                          # of them, waiting for a lock, a slot or a usage limit while nothing worked
    still: float                            # of them, when nothing worked and nothing was waited for: nobody went on with it
    cost: float
    notes: list                             # what to know of the cost


def times(bundles, more=(), alone=True):
    """The Times of runs together, or None. `more`: Work besides theirs. `alone`: not one map of a zone
    run, whose debrief comes hours later with the zone's: that costs, but takes none of the map's time."""
    phases, busy, asked, waited = {}, [], [], []
    runs = [works(b) for b in bundles] + [(list(more), [])]
    for b, (work, waits) in zip([*bundles, None], runs):
        holes = union(waits)
        waited += waits
        for w in work:
            spans = less((w.start, w.end), holes) if alone or w.phase != DEBRIEF else []
            busy += spans or [(w.start, w.start)] * (alone or w.phase != DEBRIEF)
            asked += spans if w.phase == DEBRIEF else []
            p = phases.setdefault(w.phase if w.phase in PHASES else REST, [0, 0, 0])
            p[0], p[1], p[2] = p[0] + w.sessions, p[1] + length(spans), p[2] + w.cost
        said = b and P.totals(b.root)             # the progress notes: beside the roles, so no time of their own
        if said:
            phases.setdefault(REST, [0, 0, 0])[2] += said['cost_usd']
    if not busy:
        return None
    if DEBRIEF in phases:                         # one for all maps of a zone: each map's step lies within the zone's
        phases[DEBRIEF][1] = length(union(asked))
    busy = union(busy)
    waiting = sum(length(less(w, busy)) for w in union(waited))
    known = union([*map(tuple, busy), *waited])
    still = sum(b[0] - a[1] for a, b in zip(known, known[1:]) if b[0] - a[1] >= STILL)
    return Times(phases, known[-1][1] - known[0][0], waiting, still, sum(p[2] for p in phases.values()),
                 cost_notes(bundles))


def cost_notes(bundles):
    dead = [f for b in bundles for x in SN.load(b).get('roles', {}).values() for e in x.get('runs', [])
            for f in e.get('failed_launches', []) if f.get('cost_estimated')]
    known = sum(f['cost_usd'] for f in dead if f.get('cost_usd') is not None)
    unknown = sum(sum(f['usage'].values()) for f in dead if f.get('cost_usd') is None)
    return ([f'${known:.2f} of the cost is an estimate, for sessions that were cut off.'] if known else []) + \
        ([f'Not in the cost: {unknown:,} tokens of sessions that were cut off, at a price mg does not know.'] if unknown else [])


def span_text(s):
    m = round(s / 60)
    return f'{m} min' if m < 90 else f'{m // 60} h {m % 60:02d} min'


def times_md(t, side_by_side=False):
    """The table of the phases, and the totals."""
    out = ['### Time and cost', '', '| Phase | Sessions | Minutes | Cost (USD) |', '|---|---|---|---|']
    for key, title in PHASES.items():
        if key in t.phases:
            n, s, usd = t.phases[key]
            out.append(f'| {title} | {n or ""} | {s / 60:.1f} | {f"{usd:.2f}" if usd else ""} |')
    out += ['', f'Total from start to end: **{span_text(t.total)}**. Total cost: **${t.cost:.2f}**.' + (
        ' The minutes in the table are those of all maps added up; the maps run side by side.' if side_by_side else '')]
    out += ['', f'- Waiting for a lock, a slot or a usage limit: {span_text(t.waiting)}.']
    if t.still:
        out.append(f'- Standing still: {span_text(t.still)}. The run had ended or stopped, and nothing was done until somebody went '
                   'on with it, for example after asking for changes.')
    return '\n'.join(out + [''] * bool(t.notes) + t.notes)


def times_line(t):
    """The same on one line, for a map of a zone."""
    phases = ', '.join(f'{PHASES[k].lower()} {t.phases[k][1] / 60:.0f}' for k in PHASES
                       if k in t.phases and k not in (DEBRIEF, REST))
    return (f'Minutes: {phases}. From start to end {span_text(t.total)}, waiting {span_text(t.waiting)}' + (
        f', standing still between its rounds {span_text(t.still)}' if t.still else '') + f'. ${t.cost:.2f}.')


# ---- what it says of a run ----------------------------------------------------------------------------------------------

def quoted(text, most=None):
    """A role's words on one line, as they were: no tag of theirs is taken for HTML, and a code span that was cut ends."""
    parts = flat(text, most).split('`')
    parts += [''] * (len(parts) % 2 == 0)
    return '`'.join(p if i % 2 else p.replace('<', '&lt;') for i, p in enumerate(parts))


def _stop(text):
    return text if text.endswith(('.', '!', '?', '…')) else text + '.'


def _entries(read, name):
    """(the entries, None), or ([], a line) for a file that cannot be read: it stops no text."""
    try:
        return [x for x in read() if x.get('run')], None
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return [], f'- `{name}` cannot be read ({type(e).__name__}).'


def failures(bundle, maps=(), run=None):
    """**Issues**: those of the run from the zone's debrief.json as lines, the worst first. Of a zone run: `bundle` the
    zone, `run` its start, and `maps`, where one's own last run may have been before the zone's."""
    zone = bundle.map.split('/')[0]
    name = f'zones/{zone}/{H.ISSUES}'
    entries, bad = _entries(lambda: H.issues(zone, bundle.repo), name)
    started = {b.map: SN.load(b).get('started') for b in maps or [bundle] if os.path.exists(SN.path(b))}
    try:
        its = [x for x in entries if run and x['run'] == run or any(started.get(m) == x['run'] for m in x['maps'])]
        found = sorted((i for x in its for i in x['issues']), key=lambda i: SEVERITIES.index(i['severity']))
        lines = []
        for i in found:
            where = ', '.join([i['map']] * bool(maps) + [i['by']])
            lines.append(f'- **{i["severity"]}** ({where}): {_stop(quoted(i["what"], 260))}' + ''.join(
                f' {k.capitalize()}: {_stop(quoted(i[k], 100))}' for k in ('where', 'cost') if i.get(k)))
        most = max(MOST_OF_ZONE if maps else MOST_OF_MAP, sum(i['severity'] == SEVERITIES[0] for i in found))
        rest = [i['severity'] for i in found[most:]]
        asked, silent = (sum(x.get(k) or 0 for x in its) for k in ('sessions', 'from_reports'))
    except (KeyError, TypeError, ValueError, AttributeError) as e:
        return [f'- `{name}` cannot be read ({type(e).__name__}).']
    out = [bad] * bool(bad) + lines[:most]
    broke = {(SN.load(b).get('debrief') or {}).get('error') for b in [bundle, *maps] if os.path.exists(SN.path(b))} - {None}
    out += [f'- The debrief itself failed: {_stop(quoted(H.clean(e, (bundle.repo,)), 260))} `mapgen debrief {bundle.map}` tries again.' for e in sorted(broke)]
    if rest:
        out += ['', f'Left out, the least severe: {", ".join(f"{rest.count(s)} {s}" for s in SEVERITIES if s in rest)}. '
                    f'`{name}` has them all.']
    if silent:
        out += ['', f'{silent} of the {asked} sessions could not be asked: what got in their way is missing here.']
    return out


def _from_notes(x):
    """What stands for the summary of an entry mg made from the role's report and handoff."""
    note = [s.strip().lstrip('-* ') for s in (x.get('report') or '').splitlines() if s.strip() and not s.lstrip().startswith('#')]
    return next((quoted(t, 200) for t in [*note, *(x.get('handoff') or [])] if t), 'it left none')


def history(bundle):
    """**Role history**: the sentence of each role's session of this run, from its history, as lines."""
    from .run import roles_of
    out, run = [], SN.load(bundle).get('started') if os.path.exists(SN.path(bundle)) else None
    for role in roles_of(bundle) if run else ():
        entries, bad = _entries(lambda: H.entries(bundle, role), f'{role}.{H.PLACED}')
        out += [bad] * bool(bad)
        for x in entries:
            if x['run'] != run:
                continue
            marks = ['until the run stopped'] * (x.get('outcome') == 'failed')
            if x.get('from') == 'report':
                marks.append('from its report, as its session could not be asked'
                             + (f': {quoted(x["why"], 100)}' if x.get('why') else ''))
            out.append(f'- {PHASES[role]}{f" ({"; ".join(marks)})" if marks else ""}: '
                       + (_from_notes(x) if x.get('from') == 'report' else quoted(x.get('summary') or 'nothing', 300)))
    return out


def decided(bundle):
    """What the coordinator let through or decided, as lines."""
    out = [f'- Let through: {a["stage"]}, {a["failure"]} with {len(a["errors"])} errors. {flat(a["why"])} '
           f'({a["by"]}, {a["at"][:10]})' for a in R.accepted(bundle)]
    out += R.raised_md(bundle)
    return out + [f'- {flat(d["what"])} ({flat(d["why"])}) {d["by"]}, {d["at"][:10]}'
                  for d in SN.load(bundle).get('decisions', [])]


def remarks(bundle):
    """What the roles say to the editor, as lines."""
    return [f'- {r}: {flat(e["text"])}' for r in N.ROLES for e in N.handoff(bundle, r) if N.EDITOR in e.get('for', [])]


def sections(bundle, head, alone=True):
    """The Parts on a map's run that a map's text and a zone's share; `head(title)`: a heading, at the right depth. Not
    `alone`: in a zone's text, which has the issues of all maps in one list."""
    said, worse, low = F.pr_open(F.load(bundle))
    ran = bool(SN.load(bundle).get('roles'))
    out = [Part(KEEP, f'{head("Open findings")}\n\n{said}'), Part('open', '\n'.join(worse)), Part('low', '\n'.join(low))]
    for rank, title, lines in (('changes', 'Changes against the original', against_original(bundle) if ran else []),
                               ('decided', 'Let through and decided', decided(bundle) if ran else []),
                               ('roles', 'From the roles, for the editors', remarks(bundle) if ran else []),
                               ('failures', 'Issues', failures(bundle) if alone else []),
                               ('history', 'Role history', history(bundle))):
        if lines:
            out.append(Part(rank, '\n'.join([head(title), '', *lines])))
    return out


def reviews(bundle):
    n = sum(len(x['rounds']) for x in R.record(bundle).get('loops', []) if x.get('rounds'))
    return f'{n} review{"" if n == 1 else "s"}'


def _write(bundle, parts):
    path = os.path.join(bundle.root, 'pr', 'body.md')
    atomic_write(path, fit(parts))
    return path


def write_map(bundle):
    """pr/body.md of a map. Returns its path."""
    from .brief import zone_title
    from .run import write_timings
    write_timings(bundle)
    doc = SN.load(bundle)
    name = f'{zone_title(bundle.frame(), bundle.repo)} ({bundle.map})'
    parts = [Part(KEEP, f'The run ended: {flat((doc.get("end") or {}).get("how", "not yet"), 1000)}.'),
             Part(KEEP, closes([bundle])),
             Part(KEEP, picture_md(bundle, name) if changed(bundle) else 'The map did not change.')]
    parts += sections(bundle, lambda title: f'### {title}')
    t = times([bundle])
    return _write(bundle, parts + ([Part(KEEP, times_md(t))] if t else []))


def write_zone(z, maps, state):
    """pr/body.md in the zone's run folder: the maps that are not finished, the zone review and what it left open, a
    section for each map that changed or has something to say, the issues of all, the time and the cost. Returns its path."""
    from . import zonereview as Z
    from .brief import zone_title
    from .run import write_timings
    from .zonerun import FINISHED, NONE
    names = {f'{z.map}/{m["id"]}': m.get('name') for m in z.doc['maps']}
    told = lambda m: m + (f' ({names[m]})' if names.get(m) else '')
    of = lambda b: state['maps'].get(b.map, {})
    undecided = lambda b: os.path.exists(SN.path(b)) and SN.load(b).get('decision')           # no stage failed
    bad = [b for b in maps if of(b).get('state') != FINISHED]
    title = zone_title(z.frame(), z.repo)
    parts = [Part(KEEP, f'{title}{"" if title == f"Zone {z.map}" else f" (zone {z.map})"}: {len(maps) - len(bad)} of '
                        f'{len(maps)} maps finished.'),
             Part(KEEP, closes([b for b in maps if b not in bad and changed(b)]))]
    if bad:
        parts.append(Part(KEEP, '\n'.join(
            ['### Not finished', '', 'What is there of these maps is a draft; `mapgen run` goes on with them.', ''] +
            [f'- **{told(b.map)}**: {"waits for the coordinator to decide" if undecided(b) else of(b).get("state", "not started")}' +
             (f': {flat(of(b)["why"], 500)}' if of(b).get('why') else '') for b in bad])))
    found = F.load(z)
    if found['rounds']:
        last = found['rounds'][-1]
        said, worse, low = F.pr_open(found)
        parts += [Part(KEEP, f'### Zone review\n\nReview {R.name(last["loop"], last["round"])} (at most {Z.ROUNDS} in a loop): '
                             f'{flat(last.get("summary", ""), 1000)} It ended: '
                             f'{flat(last.get("end") or state.get("why") or "not yet", 500)}.\n\n{said}'),
                  Part('open', '\n'.join(worse)), Part('low', '\n'.join(low))]
    else:
        parts.append(Part(KEEP, '### Zone review\n\nNone: '
                                f'{flat(state.get("why") or (state.get("review") or {}).get("end") or "not yet", 500)}.'))
    told_of = history(z)
    parts += [Part('history', '\n'.join(['**Role history**', '', *told_of]))] if told_of else []
    ran, same = [], []
    for b in maps:
        its = [b] if os.path.exists(SN.path(b)) and SN.load(b).get('roles') else []
        ran += its
        for x in its:
            write_timings(x)
        new = changed(b)
        body = sections(b, lambda title: f'**{title}**', alone=False)
        if not new and not any(p.rank in ('decided', 'roles', 'history') for p in body):
            left = sum(f['status'] == 'open' for f in F.load(b)['findings'])
            same.append(told(b.map) + (f', {left} open' if left else ''))
            continue
        parts += [Part(KEEP, f'### {told(b.map)}'),
                  Part(KEEP, picture_md(b, f'{title}, {told(b.map)}') if new else 'It did not change.'),
                  Part(KEEP, f'State: {of(b).get("state", "not started")}, {reviews(b)}.'), *body]
        t = times(its, alone=False)
        parts += [Part('time', times_line(t))] if t else []
    if same:
        parts.append(Part(KEEP, '### Not changed\n\n' + '; '.join(same) + '.'))
    none = [f'- {told(m)}: {flat(x["why"], 300)}' for m, x in state['maps'].items() if x['state'] == NONE]
    if none:
        parts.append(Part(KEEP, '\n'.join(['### Not drawn', '', *none])))
    wrong = failures(z, maps, state.get('started'))
    parts += [Part('failures', '\n'.join(['### Issues', '', *wrong]))] if wrong else []
    ran += [z] if os.path.exists(SN.path(z)) else []
    cut = state.get('cut') or {}
    t0 = _epoch(cut.get('at'))
    t = times(ran, [Work(SETUP, t0, t0 + cut['s'], 0, 0)] if t0 is not None and cut.get('s') else [])
    return _write(z, parts + ([Part(KEEP, times_md(t, True))] if t else []))
