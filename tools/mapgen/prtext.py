"""The text of a pull request (SPEC 29, 33): `<run>/pr/body.md` of a map, or of a zone with several. Our own code.

It is for the owner, who decides on it: the picture of each map that changed against the base, the open findings, what the
coordinator let through or decided, the time and the cost. Figures of single steps stay in the run folder (`mapgen
timings`).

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

from . import findings as F
from . import notes as N
from . import picture
from . import progress as P
from . import review as R
from . import sandbox as S
from . import session as SN
from .imgio import atomic_write

BODY = 60_000                               # characters of a text; GitHub takes 65,536, and a signature is added
KEEP = None                                 # the rank of what always stays
LEAST_FIRST = {'time': 'times of single maps', 'history': 'history', 'roles': 'remarks of the roles',
               'low': 'low findings', 'failures': 'failures', 'decided': 'decisions', 'open': 'open findings'}
SETUP, REST = 'setup', 'rest'
PHASES = {SETUP: 'Setup', 'surveyor': 'Surveyor', 'cartographer': 'Cartographer', 'decorator': 'Decorator',
          'reviewer': 'Reviewer', SN.ZONE_REVIEWER: 'Zone reviewer', REST: 'Compose, commits, notes'}
STEPS = {'data': SETUP, 'setup': SETUP}     # mg's steps that are a phase; those for a role count as the role's
WAIT = 'lock wait'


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
    return f'![{alt}](../blob/{at}/{folder}{picture.FILE}?raw=true)'


# ---- time and cost ----------------------------------------------------------------------------------------------------

class Work(NamedTuple):
    phase: str
    start: float                            # seconds since the epoch
    end: float
    cost: float
    session: bool                           # a role's, not a step of mg


def _epoch(stamp):
    try:
        return datetime.datetime.fromisoformat(stamp).timestamp()
    except (TypeError, ValueError):
        return None


def works(bundle):
    """([Work], [(start, end) of a wait for a lock]) of a run."""
    from .run import timing_rows
    out, waits = [], []
    for start, what, round_, _, wall, _, _, _, cost in timing_rows(bundle):
        t = _epoch(start)
        if t is None:
            continue
        span = (t, t + (wall or 0))
        step, _, role = what.removeprefix('mg ').partition(' (')
        if not what.startswith('mg '):
            out.append(Work(step, *span, cost or 0, not role and 'sent back' not in str(round_)))
        elif step == WAIT:
            waits.append(span)
        else:
            out.append(Work(role.rstrip(')') or STEPS.get(step, REST), *span, 0, False))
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
    idle: float                             # of them, after the run had ended and before it was taken up again
    waiting: float                          # of the rest, when nothing worked
    cost: float
    notes: list                             # what to know of the cost


def times(bundles, more=(), ends=()):
    """The Times of runs together, or None. `more`: Work besides theirs; `ends`: when the whole had ended."""
    phases, busy = {}, []
    runs = [works(b) for b in bundles] + [(list(more), [])]
    for b, (work, waits) in zip([*bundles, None], runs):
        holes = union(waits)
        for w in work:
            spans = less((w.start, w.end), holes)
            busy += spans or [(w.start, w.start)]
            p = phases.setdefault(w.phase if w.phase in PHASES else REST, [0, 0, 0])
            p[0], p[1], p[2] = p[0] + w.session, p[1] + length(spans), p[2] + w.cost
        said = b and P.totals(b.root)             # the progress notes: beside the roles, so no time of their own
        if said:
            phases.setdefault(REST, [0, 0, 0])[2] += said['cost_usd']
    if not busy:
        return None
    busy = union(busy)
    gaps = [(a[1], b[0]) for a, b in zip(busy, busy[1:])]
    idle = length({g for g in gaps for t in ends if t is not None and g[0] - 1 <= t <= g[1]})
    total = busy[-1][1] - busy[0][0]
    return Times(phases, total, idle, max(0, total - idle - length(busy)), sum(p[2] for p in phases.values()),
                 cost_notes(bundles))


def cost_notes(bundles):
    dead = [f for b in bundles for x in SN.load(b).get('roles', {}).values() for e in x.get('runs', [])
            for f in e.get('failed_launches', []) if f.get('cost_estimated')]
    known = sum(f['cost_usd'] for f in dead if f.get('cost_usd') is not None)
    unknown = sum(sum(f['usage'].values()) for f in dead if f.get('cost_usd') is None)
    return ([f'${known:.2f} of the cost is an estimate, for sessions that were cut off.'] if known else []) + \
        ([f'Not in the cost: {unknown:,} tokens of sessions that were cut off, at a price mg does not know.'] if unknown else [])


def ended(doc):
    """When a run had ended, each time (run.json or zone-run.json)."""
    return [_epoch(x) for x in doc.get('ends', [])]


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
    out += ['', f'Total from start to end: **{span_text(t.total)}**, of it waiting {span_text(t.waiting)}' + (
        f' and {span_text(t.idle)} after it had ended, before it went on' if t.idle else '') +
        f'. Total cost: **${t.cost:.2f}**.']
    if side_by_side:
        out[-1] += ' The minutes are those of all maps added up; the maps run side by side.'
    return '\n'.join(out + t.notes)


def times_line(t):
    """The same on one line, for a map of a zone."""
    phases = ', '.join(f'{PHASES[k].lower()} {t.phases[k][1] / 60:.0f}' for k in PHASES if k in t.phases and k != REST)
    return (f'Minutes: {phases}. From start to end {span_text(t.total)}, waiting {span_text(t.waiting)}' + (
        f', ended in between {span_text(t.idle)}' if t.idle else '') + f'. ${t.cost:.2f}.')


# ---- what it says of a run ----------------------------------------------------------------------------------------------

def failures(bundle):
    """**Failures**: the lines of what went wrong in the run, from its debrief. A place for them: nothing writes them
    yet."""
    return []


def history(bundle):
    """**History**: a sentence per role, from the session history. A place for them: nothing writes it yet."""
    return []


def decided(bundle):
    """What the coordinator let through or decided, as lines."""
    out = [f'- Let through: {a["stage"]}, {a["failure"]} with {len(a["errors"])} errors. {flat(a["why"])} '
           f'({a["by"]}, {a["at"][:10]})' for a in R.accepted(bundle)]
    out += R.raised_md(bundle)
    return out + [f'- {flat(d["what"])} ({flat(d["why"])}) {d["by"]}, {d["at"][:10]}'
                  for d in SN.load(bundle).get('decisions', [])]


def remarks(bundle):
    """What the roles say to the owner, as lines."""
    return [f'- {r}: {flat(e["text"])}' for r in N.ROLES for e in N.handoff(bundle, r) if N.OWNER in e.get('for', [])]


def sections(bundle, head):
    """The Parts on a map's run that a map's text and a zone's share; `head(title)`: a heading, at the right depth."""
    said, worse, low = F.pr_open(F.load(bundle))
    ran = bool(SN.load(bundle).get('roles'))
    out = [Part(KEEP, f'{head("Open findings")}\n\n{said}'), Part('open', '\n'.join(worse)), Part('low', '\n'.join(low))]
    for rank, title, lines in (('decided', 'Let through and decided', decided(bundle) if ran else []),
                               ('roles', 'From the roles, for the owner', remarks(bundle) if ran else []),
                               ('failures', 'Failures', failures(bundle)), ('history', 'History', history(bundle))):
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
             Part(KEEP, picture_md(bundle, name) if changed(bundle) else 'The map did not change.')]
    parts += sections(bundle, lambda title: f'### {title}')
    t = times([bundle], ends=ended(doc))
    return _write(bundle, parts + ([Part(KEEP, times_md(t))] if t else []))


def write_zone(z, maps, state):
    """pr/body.md in the zone's run folder: the maps that are not finished, the zone review and what it left open, a
    section for each map that changed or has something to say, the time and the cost. Returns its path."""
    from . import zonereview as Z
    from .brief import zone_title
    from .run import write_timings
    from .zonerun import FINISHED, NONE
    names = {f'{z.map}/{m["id"]}': m.get('name') for m in z.doc['maps']}
    told = lambda m: m + (f' ({names[m]})' if names.get(m) else '')
    of = lambda b: state['maps'].get(b.map, {})
    bad = [b for b in maps if of(b).get('state') != FINISHED]
    title = zone_title(z.frame(), z.repo)
    parts = [Part(KEEP, f'{title}{"" if title == f"Zone {z.map}" else f" (zone {z.map})"}: {len(maps) - len(bad)} of '
                        f'{len(maps)} maps finished.')]
    if bad:
        parts.append(Part(KEEP, '\n'.join(
            ['### Not finished', '', 'What is there of these maps is a draft; `mapgen run` goes on with them.', ''] +
            [f'- **{told(b.map)}**: {of(b).get("state", "not started")}' +
             (f': {flat(of(b)["why"], 500)}' if of(b).get('why') else '') for b in bad])))
    found = F.load(z)
    if found['rounds']:
        last = found['rounds'][-1]
        said, worse, low = F.pr_open(found)
        parts += [Part(KEEP, f'### Zone review\n\nReview {last["loop"]}.{last["round"]} of at most {Z.ROUNDS}: '
                             f'{flat(last.get("summary", ""), 1000)} It ended: '
                             f'{flat(last.get("end") or state.get("why") or "not yet", 500)}.\n\n{said}'),
                  Part('open', '\n'.join(worse)), Part('low', '\n'.join(low))]
    else:
        parts.append(Part(KEEP, '### Zone review\n\nNone: '
                                f'{flat(state.get("why") or (state.get("review") or {}).get("end") or "not yet", 500)}.'))
    ran, same = [], []
    for b in maps:
        its = [b] if os.path.exists(SN.path(b)) and SN.load(b).get('roles') else []
        ran += its
        for x in its:
            write_timings(x)
        new = changed(b)
        body = sections(b, lambda title: f'**{title}**')
        if not new and not any(p.rank in ('decided', 'roles', 'failures', 'history') for p in body):
            left = sum(f['status'] == 'open' for f in F.load(b)['findings'])
            same.append(told(b.map) + (f', {left} open' if left else ''))
            continue
        parts += [Part(KEEP, f'### {told(b.map)}'),
                  Part(KEEP, picture_md(b, f'{title}, {told(b.map)}') if new else 'It did not change.'),
                  Part(KEEP, f'State: {of(b).get("state", "not started")}, {reviews(b)}.'), *body]
        t = times(its, ends=ended(SN.load(b)))
        parts += [Part('time', times_line(t))] if t else []
    if same:
        parts.append(Part(KEEP, '### Not changed\n\n' + '; '.join(same) + '.'))
    none = [f'- {told(m)}: {flat(x["why"], 300)}' for m, x in state['maps'].items() if x['state'] == NONE]
    if none:
        parts.append(Part(KEEP, '\n'.join(['### Not drawn', '', *none])))
    ran += [z] if os.path.exists(SN.path(z)) and SN.runs(z, S.ZONE_REVIEWER) else []
    cut = state.get('cut') or {}
    t0 = _epoch(cut.get('at'))
    t = times(ran, [Work(SETUP, t0, t0 + cut['s'], 0, False)] if t0 is not None and cut.get('s') else [], ended(state))
    return _write(z, parts + ([Part(KEEP, times_md(t, True))] if t else []))
