"""`mapgen run <zone>` for a zone with several maps (SPEC.md section 33): the zone is cut once, every map that needs drawing
runs as `mapgen wait` runs one, then the zone review (zonereview.py), then one pull request's text. Our own code.

The maps run side by side, each step in a process of its own; how many agents work at once is `maxAgents`, and their order
that of the tickets (places.py). A map that fails or is stopped holds up no other. What is finished stays finished: a map
runs only while review.next_step has something for it, so the same command goes on after any stop.

**<work root>/runs/<zone>/zone/** is the zone's own run folder. Its run.json, log.txt, sessions/ and review-in/ are the zone
reviewer's, as a map's are its roles'. `zone-run.json` is the zone run's own record, written only here:

    {"format": "remapster-zone-run/1", "zone": 9, "repo": "...", "pid": 123, "state": "maps",
     "started": "...", "ended": null, "cut": {"at": "...", "s": 61.0, "ok": true},
     "debrief": {"part": 1, "start": "...", "s": 38.0, "cost_usd": 1.48, "sessions": 29, "from_notes": 0},
     "maps": {"9/1": {"state": "running", "since": "...", "why": null}}, "review": {"loop": 1, "round": 2, "of": 8}}

`state` of the zone: cut, maps, review, debrief (debrief.py), then ended (with or without failed maps), stopped or failed (`why`). `state` of a map: waiting (its
setup comes later), running, finished, failed, stopped, or `no run` (zone.json's marks), with `why`. `review`: the
round at work or the last one, and `end`, why no other follows. What a running map waits for is where it is for every map:
its ticket and its run.json.
"""
import collections
import contextlib
import json
import os
import re
import subprocess
import sys
import threading
import time

from . import advance as A
from . import config as C
from . import debrief as DB
from . import findings as F
from . import places as PL
from . import review as R
from . import run as U
from . import session as SN
from . import zonefile
from . import zonereview as Z
from .brief import zone_title
from .bundle import ZONES_DIR, Bundle, work_root
from .imgio import atomic_write, json_text

FORMAT, FILE = 'remapster-zone-run/1', 'zone-run.json'
FOLDER = 'zone'                             # runs/<zone>/zone/
WAITING, RUNNING, FINISHED, FAILED, STOPPED, NONE = 'waiting', 'running', 'finished', 'failed', 'stopped', 'no run'
BUSY = 'stop: another `mapgen run` is at work on this map'
BODY = 60_000                               # characters of a pull request's text; GitHub takes 65,536


class ZoneBundle(Bundle):
    """The zone as the bundle of its reviewer's run: the run folder, the cache and zones/<zone>/ of the zone itself."""
    roles = (Z.ROLE,)
    findings = 'review.json'

    def __init__(self, zone, repo='.'):
        self.map, self.repo = str(int(zone)), repo
        self.zone = os.path.join(repo, ZONES_DIR, self.map)
        self.root = os.path.join(work_root(repo), 'runs', self.map, FOLDER)
        self.cache = os.path.join(work_root(repo), 'cache', self.map)
        self.extract, self.review = os.path.join(self.cache, 'extract'), os.path.join(self.root, 'review')
        self.doc = zonefile.load(zone, repo)

    def frame(self):
        return {'zone': int(self.map), 'map': self.map}


def is_zone(text, repo='.'):
    """Whether the key names a zone with several maps to draw, not one map."""
    return text.isdigit() and zonefile.several(text, repo)


def maps_of(zone, repo='.'):
    """The bundles of the zone's maps that are drawn, in the order of their numbers."""
    return [Bundle(f'{zone}/{m["id"]}', repo) for m in zonefile.to_draw(zonefile.load(zone, repo))]


def finished(b):
    """Whether the map needs no run: its last review loop has ended, nothing it was made from changed, and its run, if
    there is one here, ended too."""
    try:
        return SN.load(b).get('state') == 'ended' or not os.path.exists(SN.path(b)) if A.next_step(b)['step'] == 'done' \
            else False
    except (SystemExit, ValueError):
        return False


def load(z):
    try:
        with open(os.path.join(z.root, FILE), encoding='utf-8') as fh:
            return json.load(fh)
    except FileNotFoundError:
        return {'format': FORMAT, 'zone': int(z.map), 'state': None, 'started': None, 'ended': None, 'maps': {}}


def over(doc):
    """Whether the zone run is over: it ended, with every map finished. Else the next `mapgen run <zone>` goes on with it, and
    its maps keep their sessions."""
    return bool(doc.get('closed')) or doc.get('state') in (None, 'ended') and \
        all(x.get('state') in (FINISHED, NONE) for x in doc.get('maps', {}).values())


# ---- the cut ------------------------------------------------------------------------------------------------------------

def cut(zone, repo='.', heavy=contextlib.nullcontext):
    """`mapgen cut <zone>`: decode the zone once and give each map its part, in a process of its own. Returns a line."""
    with heavy():
        t0 = time.time()
        r = subprocess.run([sys.executable, '-m', 'tools.mapgen', 'cut', str(zone)], cwd=repo, capture_output=True, text=True,
                           stdin=subprocess.DEVNULL)
    if r.returncode:
        raise A.Stop(f'the cut of zone {zone} failed:\n  ' + '\n  '.join((r.stderr or r.stdout).strip().splitlines()[-12:]))
    look = re.search(r'^for a person to look at \((\d+)\)', r.stdout, re.M)
    return f'zone {zone}: cut in {time.time() - t0:.0f} s' + (
        f'; {look[1]} objects for a person to look at, `mapgen cut {zone}` lists them' if look else '')


# ---- the run ------------------------------------------------------------------------------------------------------------

class ZoneRun:
    """One `mapgen run <zone>`. `step(bundle, say)`: one step of a map, its exit code (default: a process of its own)."""

    def __init__(self, zone, repo='.', by=None, step=None, launcher=None, pin=True, poll=U.POLL, say=print):
        self.z, self.repo, self.by, self.pin, self.poll = ZoneBundle(zone, repo), repo, by, pin, poll
        self.step, self.launcher = step or self._process, launcher
        self.maps = maps_of(zone, repo)
        self.lock = threading.Lock()
        self.data = threading.Semaphore(C.value(repo, 'maxHeavyJobs'))     # setup: no more processes than may work
        self.say = lambda text: say(text, flush=True)
        self.doc = load(self.z)
        self.out = set()                          # the maps that failed or were stopped: this run leaves them alone

    def put(self, **fields):
        with self.lock:
            self.doc.update(fields)
            os.makedirs(self.z.root, exist_ok=True)
            atomic_write(os.path.join(self.z.root, FILE), json_text(self.doc))

    def mark(self, b, state, why=None):
        had = self.doc['maps'].get(b.map, {})
        if (had.get('state'), had.get('why')) != (state, why):
            self.put(maps={**self.doc['maps'], b.map: {'state': state, 'since': SN.now(), 'why': why}})

    def stopped(self):
        return os.path.exists(U._stopped(self.z))

    def _process(self, b, say):
        """One step of the map as `mapgen wait` takes it; `--lean`: what waits for a place is a small process."""
        cmd = [sys.executable, '-m', 'tools.mapgen', 'run', b.map, '--step', '--lean', *(['--by', self.by] if self.by else [])]
        with subprocess.Popen(cmd, cwd=self.repo, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              text=True, errors='replace') as p:
            for line in p.stdout:
                say(line.rstrip())
        return p.returncode

    def _map(self, b):
        """Run one map to its end."""
        last = collections.deque(maxlen=30)

        def say(text, **kw):
            last.append(text)
            self.say(f'{b.map}: {text}')

        def step():
            first = U.data_due(b)
            with self.data if first else contextlib.nullcontext():
                while not self.stopped():
                    self.mark(b, RUNNING)
                    code = self.step(b, say)
                    if not (code and last and last[-1].startswith(BUSY)):
                        return code
                    time.sleep(5 * self.poll)     # one that a killed zone run left waiting for its place, say: after it
                return 1
        try:
            U.wait(b, step, self.poll, say)
        except Exception as e:                    # of this map: the others go on
            say(f'stop: {type(e).__name__}: {e}')
        flight = A.in_flight(b)
        self.out.discard(b.map) if finished(b) else self.out.add(b.map)
        if finished(b):
            self.mark(b, FINISHED)
        elif flight and (SN.last_run(b, flight[0]) or {}).get('launched') == A.ByHand.name:
            self.mark(b, RUNNING, f'its {flight[0]} is started by hand')
        elif self.stopped() or os.path.exists(U._stopped(b)):
            self.mark(b, STOPPED)
        else:
            why = next((x for x in reversed(last) if x.startswith('stop:')), last[-1] if last else 'it ended')
            self.mark(b, FAILED, why.removeprefix('stop: ')[:500])
        self.say(f'{b.map}: {self.doc["maps"][b.map]["state"]}')

    def due(self):
        return [b for b in self.maps if b.map not in self.out and not finished(b)]

    def run_maps(self, todo):
        """Run these maps, side by side. A map that stopped is taken up again when a person starts it
        (`mapgen run 9/3`) while others are at work."""
        t0, threads = time.time_ns(), {}

        def begin(b):
            threads[b.map] = threading.Thread(target=self._map, args=(b,), daemon=True)
            threads[b.map].start()
        for i, b in enumerate(todo):              # all in line now, before any map's second role
            of = SN.load(self.z)
            if not os.path.exists(SN.path(b)) and of.get('launched_by_run'):         # the launcher asked for the zone
                fake = of.get('fake') and os.path.join(os.path.dirname(of['fake']), os.path.basename(b.root))
                U.launcher_of(b, of['launcher'], fake, self.repo)
            SN.ensure(b, self.repo)
            if not any(x.get('runs') for x in SN.load(b).get('roles', {}).values()):
                SN.put(b, queued=SN.load(b).get('queued') or t0 + i)
            self.mark(b, WAITING if U.data_due(b) else RUNNING)
        for b in todo:
            begin(b)
        while any(t.is_alive() for t in threads.values()):
            time.sleep(self.poll)
            for b in todo:
                if not threads[b.map].is_alive() and not self.stopped() and U.working(b):
                    begin(b)

    def finished_maps(self):
        """The finished ones, their states written down."""
        out = [b for b in self.maps if finished(b)]
        for b in out:
            self.mark(b, FINISHED)
        return out

    def _review(self, at, done):
        self.put(state='review', review={'loop': at[0], 'round': at[1], 'of': Z.ROUNDS})
        self.say(f'zone {self.z.map}: zone review {at[0]}.{at[1]} of {", ".join(b.map for b in done)}')
        out = []
        launcher = self.launcher or U.launcher_of(self.z, repo=self.repo)
        try:
            Z.review(self.z, done, [b.map for b in self.maps if b not in done], at, launcher, self.repo, self.pin,
                     self.poll, out)
        finally:
            for line in out:
                self.say(f'zone {self.z.map}: {line}')

    def work(self):
        """Whether there is anything to do: a map that is not finished, or a zone review."""
        return bool(self.due()) or Z.next_step(F.load(self.z), [b for b in self.maps if finished(b)])[0] != 'done'

    def debrief(self, why, left):
        """The debrief of the zone run: every map of it that is over, and the zone reviewer (debrief.py)."""
        z, how = self.z, DB.FAILED if why or left else DB.ENDED
        self.put(state='debrief')
        SN.put(z, failed=why)
        start, out = SN.now(), []
        self.ask(start, DB.units_of(self.maps), out, how, why)
        if how == DB.ENDED:
            SN.set_state(z, 'ended', end={'at': SN.now(), 'how': (self.doc.get('review') or {}).get('end') or 'done'})
        for line in out:
            self.say(f'zone {z.map}: {line}')

    def ask(self, start, units, out, how, why, wait=None):
        """debrief.debrief for the zone; zone-run.json's `debrief` counts the answers of all its sessions as they come."""
        had = self.doc.get('debrief')
        got = DB.debrief(self.z, [*units, (self.z, how)], out, how, why, self.doc['started'],
                         lambda asked, answered: self.put(debrief={'start': start, 'asked': asked, 'answered': answered}), wait)
        error = (SN.load(self.z).get('debrief') or {}).get('error')
        self.put(debrief=_told(start, got) if got else {'start': start, 'error': error} if error else had)

    def go(self):
        """The whole run. Returns the exit code: 0 when every map is finished and the zone review has ended."""
        z = self.z
        idle = bool(self.doc.get('started')) and over(self.doc) and not self.work()           # only the text again
        going = idle or bool(self.doc.get('started')) and not over(self.doc)                  # else a new run
        SN.ensure(z, self.repo)
        U.go_on(z)
        marked = {f'{z.map}/{m["id"]}': {'state': NONE, 'since': None, 'why': zonefile._mark(m)}
                  for m in z.doc['maps'] if not any(b.map == f'{z.map}/{m["id"]}' for b in self.maps)}
        self.put(repo=os.path.abspath(self.repo), pid=os.getpid(), state='maps', ended=None, why=None,
                 maps={**{b.map: self.doc['maps'].get(b.map, {'state': WAITING}) for b in self.maps}, **marked},
                 **({} if going else {'started': SN.now(), 'cut': None, 'review': None}))
        with DB.Early([*self.maps, z], say=lambda text: self.say(f'zone {z.map}: {text}')):
            why = self.reviews()
        left = [b.map for b in self.maps if self.doc['maps'].get(b.map, {}).get('state') != FINISHED]
        state = STOPPED if self.stopped() else 'ended' if why is None else FAILED
        if state != STOPPED and not (idle and not why):
            try:
                self.debrief(why, left)
            except A.Stop as e:                   # `mapgen stop` while it waited for a place: the next run goes on with it
                state, why = STOPPED, str(e)
        self.put(state=state, why=why, pid=None, ended=SN.now())
        if state != STOPPED:
            self.say(f'zone {z.map}: the PR\'s text: {write_pr(z, self.maps, self.doc)}')
        if why:
            self.say(f'zone {z.map}: stop: {why}')
        if left:
            self.say(f'zone {z.map}: not finished: {", ".join(left)}')
        if why or left:
            self.say(f'`mapgen run {z.map}` goes on')
        return 1 if why or left else 0

    def reviews(self):
        """The maps and the zone reviews, round after round. Returns why it stopped, or None."""
        z = self.z
        try:
            while True:
                todo = self.due()
                if todo:
                    if not (self.doc.get('cut') or {}).get('ok'):
                        self.put(state='cut')
                        t0 = time.time()
                        self.say(cut(z.map, self.repo, U.unless_stopped(z, U.heavy_lock(self.repo, z))))
                        self.put(cut={'at': SN.stamp(t0), 's': round(time.time() - t0, 1), 'ok': True}, state='maps')
                    self.put(state='maps')
                    self.run_maps(todo)
                if self.stopped():
                    raise A.Stop('the run was stopped on purpose')
                done = self.finished_maps()
                if not A.in_flight(z) and Z.people_first(z, self.maps):
                    Z.commit(z, 'what people said on the maps', self.repo)
                what, how = Z.next_step(F.load(z), done)
                if what == 'done':
                    if not F.load(z)['rounds']:
                        self.put(review={'end': f'no zone review: {how}'})
                    break
                if what == 'end':
                    Z.end(z, how, self.repo)
                    self.put(review={**(self.doc.get('review') or {}), 'end': how})
                    self.say(f'zone {z.map}: the zone review ended: {how}')
                    break
                if what == 'send':
                    sent = Z.send_back(z, done, self.repo)
                    for b in done:
                        if b.map in sent:
                            self.mark(b, WAITING, 'sent back by the zone review')
                    self.say(f'zone {z.map}: the zone review sends back {", ".join(sent)}')
                else:
                    self._review(how, done)
        except A.Stop as e:
            return str(e)
        except (SystemExit, Exception) as e:      # the maps are done; what they are goes in the pull request all the same
            return SN.crashed(z, e) if isinstance(e, Exception) else str(e)
        return None

def _told(start, got):
    """zone-run.json's `debrief`."""
    return {'start': start, 's': got['seconds'], **{k: v for k, v in got.items() if k != 'seconds'},
            'asked': got['sessions'], 'answered': got['sessions'] - got['from_notes']}


def _renew(zone, repo):
    """A zone run that is over, and something to do in the zone: its folder is archived and a new one begins."""
    z = ZoneBundle(zone, repo)
    doc = load(z)
    if not doc.get('started') or not over(doc) or not os.path.exists(SN.path(z)) or \
            (SN.load(z).get('debrief') or {}).get('state') == DB.RUNNING:
        return None
    if SN.load(z).get('state') != 'ended':        # one of before 2026-12-22 does not say so in its run.json
        SN.set_state(z, 'ended')

    def retry(z, out):                            # with the maps whose runs are over with it
        r = ZoneRun(zone, repo)
        r.ask(SN.now(), [(b, SN.load(b)['debrief'].get('how') or DB.ENDED) for b in r.maps if DB.broken(b)], out,
              SN.load(z)['debrief'].get('how') or DB.ENDED, r.doc.get('why'), DB.AGAIN_WAIT)
    return DB.renew(z, lambda: over(load(z)) and ZoneRun(zone, repo).work(), retry)


def close(zone, repo='.'):
    """`mapgen debrief <zone>`: debrief a zone run that stopped and will not go on, and close it and its maps' runs. Returns
    the lines."""
    z, out, start = ZoneBundle(zone, repo), [], SN.now()
    if not os.path.exists(os.path.join(z.root, FILE)):
        raise SystemExit(f'zone {zone} has no run')
    lock = lambda b: U._flock(os.path.join(b.root, 'run.lock'), wait=False)
    try:
        with lock(z):                             # of the maps' runs only for a moment: the answers take minutes
            r = ZoneRun(zone, repo)
            runs = [b for b in r.maps if os.path.exists(SN.path(b))]
            for b in runs:
                with lock(b):                     # a step of a map at work: not now
                    pass
            busy = [b.map for b in [*runs, z] if os.path.exists(SN.path(b)) and U.working(b)]
            if busy:
                raise SystemExit(f'zone {zone}: agents are at work on {", ".join(busy)}; `mapgen stop {zone}` ends them')
            SN.ensure(z, repo)
            DB._commit_ready(z, out)
            was, left = r.doc.get('state'), [b.map for b in r.maps if not finished(b)]
            how = DB.broken(z) and SN.load(z)['debrief'].get('how') or (DB.FAILED if left or was != 'ended' else DB.ENDED)
            had = {b.map: DB.marks(b) for b in runs}
            r.put(state='debrief')
            try:
                r.ask(start, DB.units_of(r.maps, close=True), out, how, r.doc.get('why'))
            except BaseException:
                r.put(state=was)
                raise
            for b in runs:
                DB.end_unit(b, z, had[b.map], out)
            DB.end_of(z)
            r.put(state='ended', ended=SN.now(), closed=True)
    except A.Stop as e:
        raise SystemExit(str(e)) from None
    return out + [f'zone {zone}: its run is closed; `mapgen run {zone}` begins a new one']


def run(zone, repo='.', person=True, **kw):
    """`mapgen run <zone>` and `mapgen wait <zone>`. One at a time: a second one only hurries a wait for a usage limit
    (`person`), as `mapgen run <map>` does."""
    z = ZoneBundle(zone, repo)
    try:
        for said in (DB.commit_left(z), _renew(zone, repo)):
            if said:
                print(said, flush=True)
        os.makedirs(z.root, exist_ok=True)
        with U._flock(os.path.join(z.root, 'run.lock'), wait=False):
            return ZoneRun(zone, repo, **kw).go()
    except A.Stop as e:                           # held: every stop of the run itself ends in go
        hurried = [x for x in PL.look(repo)[PL.WAITING] if person and x.get('usage') and
                   os.path.dirname(x.get('root') or '') == os.path.abspath(os.path.dirname(z.root))]
        for x in hurried:
            atomic_write(os.path.join(x['root'], U.HURRY), SN.now() + '\n')
        print(f'{len(hurried)} agents waited for a usage limit; they try now' if hurried else f'stop: {e}')
        return 0 if hurried else 1


def stop(zone, repo='.'):
    """`mapgen stop <zone>`: the zone run and every map of it stop, as `mapgen stop <map>`. Returns the lines."""
    z = ZoneBundle(zone, repo)
    if not os.path.exists(os.path.join(z.root, FILE)):
        raise SystemExit(f'zone {zone} has no run')
    atomic_write(U._stopped(z), SN.now() + '\n')              # first: nothing new starts
    out = [U.stop(b) for b in maps_of(zone, repo) if os.path.exists(SN.path(b)) and not finished(b)]
    if os.path.exists(SN.path(z)):
        U.stop(z)
    return out + [f'zone {zone}: stopped; `mapgen run {zone}` goes on']


def status(zone, repo='.'):
    """`mapgen next <zone>`: a line per map and one on the zone review."""
    z, out = ZoneBundle(zone, repo), []
    doc = load(z)
    for b in maps_of(zone, repo):
        x = doc['maps'].get(b.map, {})
        n = A.next_step(b)
        out.append(f'{b.map}: ' + (FINISHED if finished(b) else f'{x.get("state") or "not started"}, next: {n["step"]}') +
                   (f' ({x["why"]})' if x.get('why') and not finished(b) else ''))
    found = F.load(z)
    last = found['rounds'][-1] if found['rounds'] else None
    said = 'none yet' if not last else f'{last["loop"]}.{last["round"]}, ' + (
        last.get('end') or (f'sent back {", ".join(last["sent"])}' if last.get('sent') else 'open'))
    return out + [f'zone review: {said}; open findings: {F.counts_text(F._counts(Z.problems_left(z)))}',
                  f'`mapgen run {zone}` goes on']


# ---- the pull request -----------------------------------------------------------------------------------------------------

def write_pr(z, maps, state):
    """pr/body.md in the zone's run folder: the maps, those that failed first, the zone review and what it left open, then
    each map's own section. Returns its path."""
    names = {f'{z.map}/{m["id"]}': m.get('name') for m in z.doc['maps']}
    told = lambda m: m + (f' ({names[m]})' if names.get(m) else '')
    of = lambda b: state['maps'].get(b.map, {})
    bad = [b for b in maps if of(b).get('state') != FINISHED]
    title = zone_title(z.frame(), z.repo)
    out = [f'{title}{"" if title == f"Zone {z.map}" else f" (zone {z.map})"}: {len(maps) - len(bad)} of {len(maps)} maps finished.']
    if bad:
        out += ['', '### Not finished', '', 'What is there of these maps is a draft; `mapgen run` goes on with them.', '']
        out += [f'- **{told(b.map)}**: {of(b).get("state", "not started")}' + (
            f': {" ".join(of(b)["why"].split())}' if of(b).get('why') else '') for b in bad]
    out += ['', '### Maps', '', '| Map | State | Reviews | Open findings |', '|---|---|---|---|']
    for b in maps:
        loops = R.record(b).get('loops', [])
        left = [f for f in F.load(b)['findings'] if f['status'] == 'open']
        out.append(f'| {told(b.map)} | {of(b).get("state", "not started")} | {sum(len(x["rounds"]) for x in loops)} | '
                   f'{F.counts_text(F._counts(left))} |')
    out += [f'| {told(m)} | not drawn: {x["why"]} | | |' for m, x in state['maps'].items() if x['state'] == NONE]
    found = F.load(z)
    out += ['', '### Zone review', '']
    if found['rounds']:
        last = found['rounds'][-1]
        out.append(f'Review {last["loop"]}.{last["round"]} of at most {Z.ROUNDS}: {last.get("summary", "")} It ended: '
                   f'{last.get("end") or state.get("why") or "not yet"}.')
        left = Z.problems_left(z)
        if left:
            out += ['', 'Open:', '', '| Id | Severity | Map | For | Cell | Finding |', '|---|---|---|---|---|---|']
            out += [f'| {f["id"]} | {f["severity"]} | {f["map"]} | {f["agent"]} | {f.get("cell", "")} | {F._cell(f["title"])} |'
                    for f in left]
    else:
        out.append(f'None: {state.get("why") or (state.get("review") or {}).get("end") or "not yet"}.')
    parts = []
    for b in maps:
        if os.path.exists(SN.path(b)) and SN.load(b).get('roles'):
            with open(U.write_pr(b), encoding='utf-8') as fh:
                parts.append(f'<details><summary>{told(b.map)}</summary>\n\n{fh.read().rstrip()}\n\n</details>')
    if os.path.exists(SN.path(z)) and SN.runs(z, Z.ROLE):
        parts.append(f'<details><summary>The zone review\'s time</summary>\n\n{U.timings_md(z).rstrip()}\n\n</details>')
    text = '\n'.join(out)
    for i, x in enumerate(parts):
        if len(text) + len(x) > BODY:
            text += f'\n\nLeft out for length: the sections of {len(parts) - i} more, in `pr/body.md` of each run folder.'
            break
        text += '\n\n' + x
    path = os.path.join(z.root, 'pr', 'body.md')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    atomic_write(path, text + '\n')
    return path
