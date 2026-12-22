"""The debrief at the end of a run (SPEC.md section 34; Akaden, 2026-12-22). Our own code.

Once a map's last review is through, or for a zone with several maps its zone review, every role's session is asked once
more: what it did, which choices it made, what worked, and what got in its way. The answers go into git: the first three
into the map's history, for the role's next session, and the last, with what only mg knows (crashes, waits, refused outputs,
failed composes), into the zone's debrief.json, for the people who look after the pipeline (history.py has both formats).

**The question goes to a copy.** `claude -p --resume <id> --fork-session --no-session-persistence`, from the role's sandbox
with the flags its session always had, so that its cache is read: on 240 (2026-12-22) 8 to 10 s and $0.03 to $0.06 a role. The
session itself is not touched, and a hook refuses the copy every tool, so it changes nothing in the sandbox. Its cost is in
run.json's step `debrief`, never in the role's own.

**It stops nothing.** A copy that fails is asked once more, not at all when that cannot help (`Lost`); then mg writes the
entry from the role's notes and handoff and says so. An error in here is a line of the run's output, and the run goes on to
its end. An answer is kept in <run>/debrief/<role>.json until it is written, and an entry is written once per run and part:
a run that was stopped in here goes on where it was.

**After it** a run that ended is closed (`closed`). Nothing resumes its sessions: what brings the map back (a note, `mg
review`, changes asked for, the zone review of a later zone run) begins a new run (`renew`), in new sandboxes made from git.
A run that failed (`failed` in run.json) has its debrief when it stops and stays open, as the coordinator's answers need its
sandbox and sessions; what comes after is the next part's. A map of a zone run that is not over has `debrief.state` `due`.

**Within the hour.** claude keeps a session's cache for an hour. In a zone run the sessions of a map that has ended are asked
when they have been idle for EARLY minutes (`early`); asked again only if the zone review sent the map back.
"""
import collections
import contextlib
import json
import logging
import os
import re
import signal
import subprocess
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from . import advance as A
from . import config as C
from . import cost
from . import history as H
from . import limits as L
from . import notes as N
from . import places as PL
from . import review as R
from . import sandbox as S
from . import session as SN
from .imgio import atomic_write, json_text

log = logging.getLogger('mapgen')

FOLDER = 'debrief'                          # in the run folder: the answers
SETTINGS = 'debrief-settings.json'          # in the run folder: the role's settings, with every tool refused
TIMEOUT = 120                               # seconds a copy has to answer
TRIES = 2
EARLY = (50, 58)                            # minutes a session has been idle when a zone run asks it early
SEVERITIES = ('critical', 'high', 'medium', 'low')
LONG_WAIT = 600                             # seconds: a longer wait is more than a nuisance
DUE, RUNNING, DONE = 'due', 'running', 'done'
ENDED, FAILED = 'ended', 'failed'

PROMPT = """The run is over and your work is saved. This is a copy of your session, for a short debrief: use no tools, they are off, and nothing you say here changes the {what}.

Look back on {span}. Answer with one JSON object and nothing else:

{{"summary": "one sentence: what this session did on the {what} and how it ended",
 "happened": ["what you were asked and what you did, in order, one short sentence each"],
 "choices": [{{"what": "a decision someone could question", "why": "your reason then"}}],
 "worked": ["a way of working that paid off and is worth repeating here, with the command or values that matter"],
 "issues": [{{"severity": "critical|high|medium|low", "what": "the problem", "where": "the tool, file, instruction or place on the map", "cost": "what it cost: minutes, turns, or what is wrong on the map for it; null if you don't know"}}]}}

The first four go into this {what}'s history. Your successor in this role reads them, starts from a clean folder and has never seen this session. It does have the {has}, so leave out what those already say.

"issues" goes to the people who keep the pipeline going. Name all that got in your way, also what you worked around: a command that failed, misled you or was slow, an instruction that was unclear or contradicted another, an input that was wrong or missing, something you could not check. Describe the problem only, with no suggestion or fix. critical: the map is wrong or could not be finished because of it. high: it cost much time or probably left a mistake. medium: it cost some time. low: a nuisance. An empty list is a good answer when there were none.

Write only what you saw or did yourself, never a guess. If you are not sure, say so. Plain English, at most 400 words in all. Positions in px and element ids are fine; no paths outside your folder."""


class Bad(Exception):
    """The copy gave no answer; it may when asked again."""


class Lost(Bad):
    """There is no use in asking again."""


# ---- a run that is over ---------------------------------------------------------------------------------------------

def closed(b):
    """Whether the map's run is over for good: it ended and is not waiting for a debrief. One of before 2026-12-22 is."""
    if not os.path.exists(SN.path(b)):
        return False
    doc = SN.load(b)
    return doc.get('state') == 'ended' and (doc.get('debrief') or {}).get('state') not in (DUE, RUNNING)


def renew(b, again=lambda: True):
    """The run is closed and there is something to do on the map: its folder goes into the archive and a new run begins, with
    the launcher it had. `again`: whether there is, asked with the archive's lock held. Returns a line, or None when the run
    goes on as it is; A.Stop when it cannot be archived now. Not under the run's own lock."""
    from . import archive
    if not (closed(b) and again()):
        return None
    with archive._locked(b.repo):
        if not (closed(b) and again()):           # another `mg run` was first
            return None
        had = SN.load(b)
        try:
            path = archive._archive(b, force=True)
        except SystemExit as e:
            raise A.Stop(str(e)) from None
        SN.save(b, {**SN.load(b), **{k: had[k] for k in ('launcher', 'launched_by_run', 'fake', 'queued', 'repo') if k in had}})
    return f'{b.map}: a new run: the last one is over, it is in {os.path.basename(path)}'


def map_again(b):
    """`renew` for a map: when review.next_step has something for it."""
    return renew(b, lambda: R.next_step(b)['step'] != 'done')


def zone_open(b):
    """Whether the map's run belongs to a zone run that is not over: the debrief is that one's."""
    from . import zonerun
    from .bundle import Bundle
    if type(b) is not Bundle or not os.path.exists(os.path.join(os.path.dirname(b.root), zonerun.FOLDER, zonerun.FILE)):
        return False
    try:
        return not zonerun.over(zonerun.load(zonerun.ZoneBundle(b.map.split('/')[0], b.repo)))
    except (ValueError, OSError, SystemExit):
        return False


def run_id(b):
    """When the run began, its name in the history. For one that began before run.json said so: its first agent-in or step."""
    doc = SN.load(b)
    if not doc.get('started'):
        first = [x['runs'][0]['start'] for x in doc.get('roles', {}).values() if x.get('runs')] + \
            [x['start'] for x in doc.get('steps', [])]
        SN.put(b, started=min(first, default=SN.now()))
    return SN.load(b)['started']


# ---- asking -----------------------------------------------------------------------------------------------------------

def mark(b, role):
    """How far the role's session has come: a saved answer or an entry holds while this is the same."""
    rs = SN.runs(b, role)
    return [len(rs), rs[-1].get('part', 1), sum(len(e.get('failed_launches', [])) for e in rs)] if rs else None


def _covered(doc, role):
    return ((doc.get('debriefed') or {}).get('roles') or {}).get(role)


def to_ask(b):
    """The roles that did something no debrief covers yet."""
    from .run import roles_of
    doc = SN.load(b)
    return [r for r in roles_of(b) if mark(b, r) and mark(b, r) != _covered(doc, r)]


def _saved_path(b, role):
    return os.path.join(b.root, FOLDER, f'{role}.json')


def saved(b, role):
    """What was kept of the role's answer, while its session has done nothing since; else None."""
    try:
        with open(_saved_path(b, role), encoding='utf-8') as fh:
            x = json.load(fh)
        return x if x['mark'] == mark(b, role) else None
    except (OSError, ValueError, KeyError, TypeError):
        return None


def prompt(b, role):
    zone = role == S.ZONE_REVIEWER
    was = _covered(SN.load(b), role)
    return PROMPT.format(
        what='zone' if zone else 'map',
        has='maps, your notes and the findings' if zone else 'drawing, your notes and handoff, and the findings',
        span=f'what came after round {was[0]} of it: an earlier debrief had the rounds before' if was else
        'the whole session, all its rounds')


def _text(v):
    v = v.strip() if isinstance(v, str) else json.dumps(v, ensure_ascii=False) if v not in (None, [], {}) else ''
    return None if v.lower() in ('', 'null', 'none', 'n/a') else v


def _texts(v):
    return [t for t in map(_text, v if isinstance(v, list) else [v]) if t]


def _objects(v, key):
    """The dicts of a list, where a role wrote a plain text as {key: text}."""
    return [x if isinstance(x, dict) else {key: x} for x in (v if isinstance(v, list) else [v]) if x]


def read(text):
    """The answer {summary, happened, choices, worked, issues} in a copy's words; Bad when there is none."""
    i, j = (text or '').find('{'), (text or '').rfind('}')
    try:
        x = json.loads(text[i:j + 1], strict=False)
    except (ValueError, TypeError):
        raise Bad('its answer was no JSON') from None
    if not isinstance(x, dict) or not _text(x.get('summary')):
        raise Bad('its answer had no summary')
    issues = []
    for y in _objects(x.get('issues'), 'what'):
        s = str(y.get('severity')).strip().lower()
        if _text(y.get('what')):
            issues.append({'severity': s if s in SEVERITIES else 'medium', 'what': _text(y['what']), 'where': _text(y.get('where')),
                           'cost': _text(y.get('cost'))})
    return {'summary': _text(x['summary']), 'happened': _texts(x.get('happened')),
            'choices': [{'what': _text(y['what']), 'why': _text(y.get('why'))} for y in _objects(x.get('choices'), 'what')
                        if _text(y.get('what'))],
            'worked': _texts(x.get('worked')), 'issues': issues}


def _launcher(b, role):
    """Who started the role's sessions in this run."""
    from .run import LAUNCHERS
    doc = SN.load(b)
    name = next((e['launched'] for e in reversed(SN.runs(b, role)) if e.get('launched')), doc.get('launcher'))
    return LAUNCHERS.get(name, A.ByHand)()


def _own_cost(doc, role, got):
    """(USD, model) of a copy itself: claude's total has all that its session had cost before. The tokens are the copy's
    own, and at list prices they came to the same cent as the difference of the totals."""
    used = got.get('modelUsage') or {}
    model = max(used, key=lambda m: used[m].get('costUSD') or 0, default=None)
    usd = cost._usd(model, got.get('usage') or {}) if got.get('usage') else None
    if usd is None and got.get('total_cost_usd') is not None:
        had = [x['session_total']['usd'] for e in doc['roles'][role]['runs']
               for x in (*(e.get('parts') or []), e, *e.get('failed_launches', []))
               if (x.get('session_total') or {}).get('usd') is not None]
        usd = got['total_cost_usd'] - max(had) if had and got['total_cost_usd'] >= max(had) else None
    return None if usd is None else round(usd, 6), model


def fork(how, b, role, text):
    """Ask a copy of the role's claude -p session. Returns claude's JSON result; Bad or Lost without one."""
    from . import run as U
    r = SN.role_doc(SN.load(b), role)
    if not r['session']:
        raise Lost('it had no session')
    if not U.transcript(r['session']):
        raise Lost('the transcript of its session is gone')
    who = next((e['account'] for e in reversed(r['runs']) if e.get('account')), None)
    if who and who != L.account():
        raise Lost('its session was another claude account\'s')
    hit = L.active(L.load(PL.folder(b.repo)), L.account(), how.model(b, role, b.repo))
    if hit:
        raise Lost(L.text(hit).split(',')[0])
    cmd = how.command(b, role, text, r['session'], False, b.repo)
    i = cmd.index('--settings') + 1
    path = os.path.abspath(os.path.join(b.root, f'{role}-{SETTINGS}'))
    with open(cmd[i], encoding='utf-8') as fh:
        rules = json.load(fh)
    no = {'type': 'command', 'command': "echo 'The run is over: no tools now. Answer with the JSON object.' >&2; exit 2"}
    atomic_write(path, json_text({**rules, 'hooks': {'PreToolUse': [{'matcher': '*', 'hooks': [no]}]}}))
    cmd[i] = path
    cmd[-1:-1] = ['--fork-session', '--no-session-persistence']
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        try:
            p = subprocess.Popen(cmd, cwd=os.path.abspath(S.folder_of(b, role)), stdin=subprocess.DEVNULL, stdout=out,
                                 stderr=err, start_new_session=True)
        except OSError as e:
            raise Lost(f'claude could not be started: {e.strerror}') from None
        try:
            code = p.wait(TIMEOUT)
        except subprocess.TimeoutExpired:
            code = None
        finally:                                  # also when mg is stopped here: no copy stays at work
            if p.poll() is None:
                with contextlib.suppress(OSError):
                    os.killpg(p.pid, signal.SIGKILL)
                p.wait()
        if code is None:
            raise Bad(f'it gave no answer in {TIMEOUT} s')
        out.seek(0), err.seek(0)
        said, last = out.read().decode('utf-8', 'replace'), err.read().decode('utf-8', 'replace').strip()
    try:
        got = json.loads(said)
    except ValueError:
        got = {}
    if code or not isinstance(got, dict) or not got or got.get('is_error'):
        got = got if isinstance(got, dict) else {}
        words = str(got.get('result') or got.get('subtype') or last or 'no result')
        if L.found(got, words):
            raise Lost('a usage limit')
        if U.PERSON.search(words) or 'No conversation found' in words:
            raise Lost(words[:200])
        raise Bad(f'exit {code}: {words[:200]}')
    return got


def ask(b, role):
    """Ask a copy of the role's session, once more when that may help. Keeps and returns {mark, at, s, cost_usd, model,
    answer} or, without an answer, {mark, at, s, cost_usd, model, why}."""
    t0, usd, model, why, answer = time.time(), 0, None, None, None
    at = mark(b, role)
    for _ in range(TRIES):
        try:
            got = _launcher(b, role).fork(b, role, prompt(b, role))
            its, model = _own_cost(SN.load(b), role, got)
            usd = None if its is None or usd is None else usd + its
            answer = read(got.get('result'))
            break
        except Lost as e:
            why = str(e)
            break
        except Bad as e:
            why = str(e)
        except Exception as e:                    # a bug in here, or a disk that is full: no reason for the run to stop
            why = f'{type(e).__name__}: {e}'
    x = {'mark': at, 'at': SN.now(), 's': round(time.time() - t0, 1), 'cost_usd': usd, 'model': model,
         **({'answer': answer} if answer else {'why': why})}
    old = {}
    with contextlib.suppress(OSError, ValueError):
        with open(_saved_path(b, role), encoding='utf-8') as fh:
            old = json.load(fh)
    x['before_usd'] = (old.get('before_usd') or 0) + (old.get('cost_usd') or 0)      # of answers that hold no more
    if answer:
        os.makedirs(os.path.join(b.root, FOLDER), exist_ok=True)
        atomic_write(_saved_path(b, role), json_text(x))
    return x


class Early:
    """Asks the sessions of a zone run's ended maps before claude forgets them, in a thread of its own. It writes only the
    answers' files, so the run's own records have one writer."""
    def __init__(self, maps, every=30, say=lambda text: None):
        self.maps, self.every, self.say, self.over, self.tried = maps, every, say, threading.Event(), set()
        self.thread = threading.Thread(target=self._run, daemon=True)

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *_):
        self.over.set()
        self.thread.join()                        # an answer on its way is waited for: at most TRIES * TIMEOUT

    def _run(self):
        while not self.over.wait(self.every):
            try:
                self.look()
            except Exception as e:                # the debrief itself asks again
                log.warning(f'debrief: not asked early: {type(e).__name__}: {e}')

    def look(self, now=None):
        """One look at every map. Returns the (map, role) asked."""
        out = []
        for b in self.maps:
            doc = SN.load(b)                      # the zone reviewer's is idle while maps are drawn again
            if A.in_flight(b) if '/' not in b.map else \
                    doc.get('state') != 'ended' or (doc.get('debrief') or {}).get('state') != DUE:
                continue
            for role in to_ask(b):
                e = SN.last_run(b, role)
                idle = ((now or time.time()) - SN.began({'finished': e['finished']}, 'finished')) / 60 if e.get('finished') else 0
                key = (b.map, role, str(mark(b, role)))
                if EARLY[0] <= idle and key not in self.tried and idle < 60 and not saved(b, role) and not self.over.is_set():
                    self.tried.add(key)
                    x = ask(b, role)
                    self.say(f'{b.map}: debrief: the {role} was asked early'
                             + ('' if x.get('answer') else f', without an answer ({x["why"]})'))
                    out.append((b.map, role))
        return out


# ---- what only mg knows -------------------------------------------------------------------------------------------------

def _short(text, n=400):
    text = ' '.join(str(text).split())
    return text if len(text) <= n else text[:n - 4] + ' ...'


def _times(n):
    return '' if n == 1 else f' {n} times'


def _counts(c):
    order = {k: i for i, k in enumerate(('critical', 'high', 'med', 'medium', 'low'))}
    return ', '.join(f'{v} {k}' for k, v in sorted(c.items(), key=lambda x: order.get(x[0], 9)) if v) or 'nothing open'


def known(b):
    """The issues mg saw itself since the last debrief: [{severity, map, by: mg, what, where, cost}]."""
    from .run import roles_of
    doc, out = SN.load(b), []
    since = doc.get('debriefed') or {}

    def add(severity, what, where=None, cost=None):
        out.append({'severity': severity, 'map': b.map, 'by': 'mg', 'what': what, 'where': where, 'cost': cost})
    for role in roles_of(b):
        was = _covered(doc, role) or [0, 1, 0]
        rs, tries = SN.runs(b, role), 0
        for e in rs:
            k, new = e['round'], e['round'] > was[0]
            fails = e.get('failed_launches', [])
            mine = [f for i, f in enumerate(fails, tries + 1) if i > was[2] and f['why'] != 'stopped on purpose']
            tries += len(fails)
            for hit in (True, False):
                some = [f for f in mine if bool(f.get('limit')) == hit]
                if some:
                    usd = [f['cost_usd'] for f in some if f.get('cost_usd') is not None]
                    add('medium', f'The {role}\'s session ' + ('met a usage limit' if hit else 'crashed') + f'{_times(len(some))}: '
                        + _short(some[-1]['why']), f'{role}, round {k}', f'{sum(f.get("wall_s", 0) for f in some) / 60:.1f} min'
                        + (f', ${sum(usd):.2f}' if sum(usd) else '') + ' of tries that were cut off')
            if e.get('new_session') and k > 1 and new:
                add('medium', f'The {role}\'s session was gone, a new one took over', f'{role}, round {k}')
            if e.get('refused') and new and not S.is_stale(e['refused']) and e['refused'] != 'a map changed since it began':
                add('high' if e.get('crashed') else 'medium', ('mg crashed on' if e.get('crashed') else 'mg refused') +
                    f' the {role}\'s output: {_short(e["refused"])}', f'agent-out, {role}, round {k}')
            if e.get('why') == 'cover' and e.get('feedback') and new:
                add('medium', _short(e['feedback']), f'extract cover, before the {role}\'s round {k}')
            if e.get('part', 1) > (was[1] if k == was[0] else 1) and k >= was[0]:
                add('low', f'The {role} had not looked at every cell it had to and was sent back to its session', f'{role}, round {k}')
    for x in doc.get('rounds', [])[since.get('rounds', 0):]:
        at = f'review {x.get("loop", 1)}.{x["n"]}'
        if x.get('route'):
            add('low', f'{at[0].upper()}{at[1:]} sent the map back to the {x["route"]["first"]}: {_counts(x["review"]["counts"])}', at)
        if x.get('sends', 1) > 1:
            add('low', 'The reviewer sent its review again: part of it could not be taken the first time', at)
    waits, broken = collections.defaultdict(list), collections.Counter()
    for x in doc.get('steps', [])[since.get('steps', 0):]:
        if x['step'].endswith(' wait'):
            waits[x['step']].append(x['s'])
        elif x.get('ok') is False:
            broken[x['step']] += 1
    for step, s in waits.items():
        what = {'lock wait': 'mg\'s lock for heavy or light steps', 'agent wait': 'a place for an agent',
                'limit wait': 'a usage limit to end'}.get(step, step)
        add('medium' if step == 'limit wait' or sum(s) >= LONG_WAIT else 'low',
            f'Waited for {what}{_times(len(s))}', None, f'{sum(s) / 60:.1f} min')
    if broken['compose']:
        fails = [h['failed'] for h in R._doc(b, 'compose').get('history', []) if h.get('failed')][-broken['compose']:]
        for f in fails:
            add('medium', f'compose failed: {_short("; ".join(f["errors"]))}', 'compose')
    for step, n in broken.items():
        if step not in ('compose', *SN.SETUP):    # setup's failure is why the run stopped
            add('medium', f'mg {step} failed{_times(n)}', step)
    if doc.get('failed'):
        add('critical', f'The run stopped: {_short(doc["failed"], 800)}')
    return out


# ---- the entries ----------------------------------------------------------------------------------------------------------

def _runs_since(doc, role):
    """The role's runs no debrief covers yet: [(the run, its own USD, its failed tries not covered yet)]."""
    was = _covered(doc, role) or [0, 1, 0]
    rs, out, tries = doc['roles'][role]['runs'], [], 0
    for e, (_, usd) in zip(rs, SN.spent(rs)):
        fails = e.get('failed_launches', [])
        new = fails[max(0, was[2] - tries):]
        tries += len(fails)
        if e['round'] > was[0] or new or e['round'] == was[0] and e.get('part', 1) > was[1]:
            out.append((e, usd if e['round'] > was[0] else None, new))
    return out


def _who(repo):
    """{owner, bot} of the settings, null where they say nothing or cannot be read."""
    try:
        return {k: C.value(repo, k) for k in ('owner', 'bot')}
    except C.Bad:
        return {'owner': None, 'bot': None}


def _entry(b, role, x, head):
    """The role's history entry from what `ask` gave."""
    doc = SN.load(b)
    rs = _runs_since(doc, role)
    walls = [e['wall_s'] for e, usd, _ in rs if e.get('wall_s') is not None] + \
        [f['wall_s'] for _, _, fails in rs for f in fails if f.get('wall_s') is not None]
    spent = [usd for _, usd, _ in rs if usd is not None] + \
        [f['cost_usd'] for _, _, fails in rs for f in fails if f.get('cost_usd') is not None]
    out = {**head, 'minutes': round(sum(walls) / 60, 1) if walls else None, 'cost_usd': round(sum(spent), 2) if spent else None,
           **_who(b.repo), 'model': x.get('model') or _model_of(doc, role), 'pipeline': (doc.get('base') or '')[:8] or None,
           'rounds': len(rs)}
    if x.get('answer'):
        return {**out, 'from': 'session', **{k: x['answer'][k] for k in ('summary', 'happened', 'choices', 'worked')}}
    text, note = None, S.checked_in(b, role)
    if os.path.exists(note):
        with open(note, encoding='utf-8') as fh:
            text = fh.read().strip() or None
    said = [e['text'] for e in N.handoff(b, role) if e.get('text')] if role in N.ROLES else []
    return {**out, 'from': 'notes', 'summary': f'mg wrote this from the {role}\'s notes and handoff: its session could not be '
            'asked.', 'happened': [], 'choices': [], 'worked': [], 'why': x.get('why'), 'notes': text, 'handoff': said}


def _model_of(doc, role):
    """The model that wrote the last answer in the session's transcript, or None."""
    from .run import transcript
    path, model = transcript(doc['roles'][role].get('session')), None
    with contextlib.suppress(OSError, TypeError):
        with open(path, encoding='utf-8', errors='replace') as fh:
            for line in fh:
                m = re.search(r'"model": ?"(claude-[\w.-]+)"', line) if '"assistant"' in line else None
                model = m[1] if m else model
    return model


def _commit(main, paths, what):
    from .brief import zone_title
    zone = main.map.split('/')[0]
    try:
        title = zone_title(main.frame(), main.repo)
    except (OSError, ValueError, KeyError):       # setup failed before there was a frame
        title = f'Zone {zone}'
    key = '' if main.map == f'{zone}/0' else f' {main.map}'
    rel = sorted({os.path.relpath(p, main.repo).replace(os.sep, '/') for p in paths if os.path.exists(p)})
    return A.commit_paths(main.repo, rel, f'Map generation: {title}{key} debrief{what}') if rel else None


def issue_text(x, head):
    """(title, text) of a GitHub issue on a critical issue."""
    name = f'zone {x["map"]}' if '/' not in x['map'] else f'map {x["map"]}'
    rows = [f'- Run: {name}, begun {head["run"].replace("T", " ")}, {head["outcome"]}',
            f'- Reported by: {"mg itself" if x["by"] == "mg" else "the " + x["by"]}, in the debrief']
    rows += [f'- {k.capitalize()}: {x[k]}' for k in ('where', 'cost') if x.get(k)]
    rows += [f'- Pipeline: {head["pipeline"]}'] if head.get('pipeline') else []
    return f'{name.capitalize()}: {_short(x["what"], 90)}', '\n'.join([x['what'], '', *rows])


def _tell(main, found, head, out):
    """Name the critical issues for the coordinator, each with the text of a GitHub issue. mg opens none."""
    bad = [x for x in found if x['severity'] == 'critical']
    for n, x in enumerate(bad, 1):
        path = os.path.join(main.root, 'pr', f'issue-{n}.md')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        title, text = issue_text(x, head)
        atomic_write(path, f'{title}\n\n{text}\n')
        out.append(f'CRITICAL ({x["map"]}, {x["by"]}): {_short(x["what"])}; the text for a GitHub issue: {path}')
    if bad:
        out.append('mg opens no issue: ask the owner whether to open one for each critical point')


def _news(b, how):
    """Whether the debrief would have anything to say on the run."""
    doc = SN.load(b)
    return bool(to_ask(b)) or (doc.get('debriefed') or {}).get('how') != how


def debrief(main, units, out, how=ENDED, why=None, run=None):
    """The debrief of a run: `main`, the map or zone whose run it is, and `units` [(bundle, how)], every run folder in it.
    Returns {seconds, cost_usd, sessions, from_notes, part}, or None when there was nothing to do or it failed; it raises
    nothing. `run`: the run's name when main's run.json has another (a zone's)."""
    try:
        return _debrief(main, units, out, how, why, run)
    except (Exception, SystemExit) as e:
        out.append(f'debrief failed, the run goes on without it: {type(e).__name__}: {e}')
        log.info(out[-1])
        for b, _ in units:
            with contextlib.suppress(Exception):
                x = SN.load(b).get('debrief') or {}
                if x.get('state') in (DUE, RUNNING):
                    SN.put(b, debrief={**x, 'state': DONE, 'end': SN.now(), 'error': f'{type(e).__name__}: {e}'})
        return None


def _debrief(main, units, out, how, why, run):
    t0, started = time.time(), SN.now()
    units = [(b, its) for b, its in units if b is main or _news(b, its)]
    if not any(_news(b, its) for b, its in units):
        for b, _ in units:                        # done before, only the end of the run was not written
            SN.put(b, debrief=None if (SN.load(b).get('debrief') or {}).get('state') == DUE else SN.load(b).get('debrief'))
        return None
    parts = {}
    for b, its in units:
        run_id(b)
        parts[b.map] = ((SN.load(b).get('debriefed') or {}).get('part') or 0) + 1
        SN.put(b, debrief={'state': RUNNING, 'part': parts[b.map], 'how': its, 'start': started})
    jobs = [(b, role) for b, _ in units for role in to_ask(b)]
    with ThreadPoolExecutor(max(1, min(len(jobs), C.value(main.repo, 'maxAgents')))) as pool:
        got = list(pool.map(lambda j: saved(*j) or ask(*j), jobs))
    head = {'part': parts[main.map], 'date': N.today()}
    outcome = {'run': run or run_id(main), **head, 'outcome': how}
    found, paths = [], [H.issues_path(main.map.split('/')[0], main.repo)]
    for (b, role), x in zip(jobs, got):
        clean = lambda v: H.clean(v, (S.folder_of(b, role), b.root, b.repo))
        its = dict((c.map, h) for c, h in units)[b.map]
        e = _entry(b, role, x, {'run': run_id(b), 'part': parts[b.map], 'date': N.today(), 'outcome': its})
        x['entry'] = clean(e)
        found += [clean({'severity': i['severity'], 'map': b.map, 'by': role, **{k: i[k] for k in ('what', 'where', 'cost')}})
                  for i in (x.get('answer') or {}).get('issues', [])]
    for b, _ in units:
        found += [H.clean(i, (b.root, b.repo)) for i in known(b)]
    if why and main.map not in {i['map'] for i in found if i['severity'] == 'critical' and i['by'] == 'mg'}:
        found.append(H.clean({'severity': 'critical', 'map': main.map, 'by': 'mg', 'what': f'The run stopped: {_short(why, 800)}',
                              'where': None, 'cost': None}, (main.root, main.repo)))
    found.sort(key=lambda i: SEVERITIES.index(i['severity']))
    asked = sum(x.get('answer') is not None for x in got)
    usd = round(sum((x.get('cost_usd') or 0) + (x.get('before_usd') or 0) for x in got), 6)
    total = {'part': parts[main.map], 'seconds': round(time.time() - t0, 1), 'cost_usd': usd, 'sessions': len(jobs),
             'from_notes': len(jobs) - asked}
    entry = {**outcome, 'why': H.clean(why, (main.root, main.repo)), 'maps': [b.map for b, _ in units if '/' in b.map], **_who(main.repo),
             'pipeline': (SN.load(main).get('base') or '')[:8] or None, **{k: total[k] for k in (
                 'seconds', 'cost_usd', 'sessions', 'from_notes')}, 'issues': found}
    with A._committing(main.repo):                # two maps of one zone may end together
        for (b, role), x in zip(jobs, got):
            H.add(b, role, x['entry'])
            paths.append(H.path(b, role))
        H.add_issues(int(main.map.split('/')[0]), entry, main.repo)
        try:
            h = _commit(main, paths, ' of the failed run' if how == FAILED else '')
            if h:
                out.append(f'committed {h} as the owner: debrief')
        except A.Stop as e:                       # the next commit of the map takes the files along
            out.append(f'the debrief is written, but not committed: {e}')
    for b, its in sorted(units, key=lambda u: u[0] is main):
        mine = [x for (c, _), x in zip(jobs, got) if c is b]
        answered = sum(x.get('answer') is not None for x in mine)
        SN.step(b, 'debrief', t0, ok=True, cost_usd=round(sum((x.get('cost_usd') or 0) + (x.get('before_usd') or 0) for x in mine), 6),
                sessions=len(mine), from_notes=len(mine) - answered, part=parts[b.map],
                **({} if b is main else {'s': max((x['s'] for x in mine), default=0)}))
        doc = SN.load(b)
        from .run import roles_of
        SN.put(b, debriefed={'part': parts[b.map], 'how': its, 'roles': {r: mark(b, r) for r in roles_of(b) if mark(b, r)},
                             'steps': len(doc['steps']), 'rounds': len(doc.get('rounds', []))},
               debrief={'state': DONE, 'part': parts[b.map], 'how': its, 'start': started, 'end': SN.now(), 'asked': len(mine),
                        'answered': answered})
    n = collections.Counter(i['severity'] for i in found)
    out.append(f'debrief: {len(jobs)} sessions in {total["seconds"]:.0f} s, ${usd:.2f}'
               + (f', {len(jobs) - asked} of them from the notes ({"; ".join(sorted({x["why"] for x in got if x.get("why")}))})'
                  if asked < len(jobs) else '') + f'; issues: {_counts({s: n[s] for s in SEVERITIES}) if found else "none"}')
    _tell(main, found, outcome | {'pipeline': entry['pipeline']}, out)
    return total


# ---- where a run calls it -----------------------------------------------------------------------------------------------

def of_map(b, out, repo='.'):
    """The debrief at the end of a map's run (advance.wrap_up), or the word that the zone run's will do it. Returns what
    run.json gets with its `ended`."""
    if zone_open(b):
        zone = b.map.split('/')[0]
        out.append(f'its debrief is the zone run\'s: `mapgen run {zone}`, or `mapgen debrief {zone}` when that will not go on')
        return {'debrief': {'state': DUE}}
    SN.set_state(b, 'debrief')
    debrief(b, [(b, ENDED)], out)
    return {}


def of_failed(b, out):
    """The debrief of a map's run that has just failed. The run stays open, in the state it was in."""
    doc = SN.load(b)
    if not doc.get('failed') or zone_open(b):
        return
    was = doc.get('state')
    SN.set_state(b, 'debrief')
    try:
        debrief(b, [(b, FAILED)], out, FAILED, doc['failed'])
    finally:
        SN.set_state(b, was)


def units_of(maps, close=False):
    """[(bundle, how)] of a zone's maps for its debrief: those that ended and wait for it, and those that failed. `close`:
    every run that is not over, whatever it stopped for."""
    out = []
    for b in maps:
        if not os.path.exists(SN.path(b)) or closed(b):
            continue
        doc = SN.load(b)
        if doc.get('state') == 'ended':
            out.append((b, ENDED))
        elif (doc.get('failed') or close) and _news(b, FAILED):
            out.append((b, FAILED))
    return out


def close(b, out):
    """`mapgen debrief <map>`: debrief a run that stopped and will not go on, and close it."""
    from .run import _flock, working
    if not os.path.exists(SN.path(b)):
        raise SystemExit(f'{b.map} has no run')
    if closed(b):
        out.append(f'{b.map}: its run is over already')
        return
    try:
        with _flock(os.path.join(b.root, 'run.lock'), wait=False):
            if working(b):
                raise SystemExit(f'{b.map}: the {working(b)} is at work; `mapgen stop {b.map}` ends it')
            how = ENDED if SN.load(b).get('state') == 'ended' else FAILED
            debrief(b, [(b, how)], out, how, SN.load(b).get('failed'))
            end_of(b)
    except A.Stop as e:
        raise SystemExit(str(e)) from None


def end_of(b):
    """The run is over, whatever state it was in."""
    doc = SN.load(b)
    SN.put(b, debrief={**(doc.get('debrief') or {}), 'state': DONE})
    if doc.get('state') != 'ended':
        SN.set_state(b, 'ended', end={'at': SN.now(), 'how': 'closed before it was finished'})
