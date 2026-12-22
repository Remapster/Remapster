"""python -m tools.mapgen.tests.demo_phases busy|debrief [--port N]: stand-in runs for `mapgen ui` with the setup and the
debrief, written as run.json and zone-run.json have them (PR #166), served by a ui server of its own until stopped. No
agent and no mg run: the sessions at work and the locks held are the scene's, told to the server in this process.

`busy`: zone 900 with 16 maps run as a zone run: three completed whose debrief is the zone's (900/1 debriefed once, in a
zone run before this one that failed), two in setup, four roles at work, one between two roles, six waiting for setup, and
the zone review behind them, its cut over. `debrief`: map 901/0
alone, in its debrief. The temporary checkout stays in /tmp for a look."""
import argparse
import json
import os
import tempfile
import time

from tools.mapgen import session as SN, ui, zonerun as ZR
from tools.mapgen.bundle import Bundle
from tools.mapgen.imgio import atomic_write

ROLES = ('surveyor', 'cartographer', 'decorator', 'reviewer')
FOLDERS = {'surveyor': 'survey-in', 'cartographer': 'agent-in', 'decorator': 'decor-in', 'reviewer': 'review-in'}
PARTS = {'geometry': 20.1, 'floor': 9.8, 'texture': 21.0, 'brief': 3.7}
NOW = time.time()
LIVE, HELD = {}, set()                     # map -> the role whose session is at work; the run.lock files held


def ago(s):
    return SN.stamp(NOW - s)


def put(path, doc):
    atomic_write(path, json.dumps(doc, indent=1) if not isinstance(doc, str) else doc)


def ran(role, k, began, s, why='build'):
    """A role's run that ended: `began` seconds ago, `s` seconds long."""
    return {'round': k, 'why': why, 'start': ago(began), 'end': ago(began - s), 'wall_s': s, 'cost_usd': round(s / 400, 2),
            'num_turns': int(s / 20), 'launched': 'claude-p'}


def at_work(role, k, began, why='build'):
    return {'round': k, 'why': why, 'start': ago(began), 'launched_at': ago(began), 'launched': 'claude-p'}


def setup_step(began):
    return {'step': 'setup', 'start': ago(began), 's': sum(PARTS.values()), 'ok': True, 'parts': PARTS}


def write_map(repo, key, roles=(), state='build', live=None, held=False, log=None, **doc):
    """One map's run folder: run.json, the sandboxes of the roles that ran, a run log saying who is in flight."""
    b = Bundle(key, repo)
    roles = {r: {'runs': runs} for r, runs in roles}
    put(SN.path(b), {'format': SN.FORMAT, 'map': b.map, 'repo': repo, 'state': state, 'roles': roles, 'rounds': [],
                     'steps': [], 'warnings': [], 'decisions': [], **doc})
    for r in roles:
        os.makedirs(os.path.join(b.root, FOLDERS[r]), exist_ok=True)
    if log:
        put(os.path.join(b.root, 'log.txt'), f'{ago(log[1])} agent-in 0.0s role={log[0]}\n')
    if live:
        LIVE[b.map] = live
    if held:
        HELD.add(os.path.join(b.root, 'run.lock'))
    return b


def done_roles(began, fixes=1):
    """The four roles, each once, and the cartographer and the reviewer `fixes` more times, ending `began` - 3000 s ago."""
    t, out = began, {r: [] for r in ROLES}
    for k in range(1, fixes + 2):
        for r in ROLES if k == 1 else ('cartographer', 'reviewer'):
            s = {'surveyor': 540, 'cartographer': 1100, 'decorator': 420, 'reviewer': 380}[r] // k
            out[r].append(ran(r, len(out[r]) + 1, t, s, 'build' if k == 1 else 'review' if r == 'reviewer' else 'findings'))
            t -= s + 30
    return list(out.items())


def checkout(name):
    repo = tempfile.mkdtemp(prefix=f'demo-phases-{name}-')
    put(os.path.join(repo, 'local.settings.json'), {'workDir': 'work', 'agentPlaces': os.path.join(repo, 'agents'),
                                                    'maxAgents': 4})
    return repo


def zone_json(repo, zone, name, ids, names=None):
    put(os.path.join(repo, 'zones', str(zone), 'zone.json'), {'format': 'remapster-zone/1', 'zone': zone, 'name': name,
        'maps': [{'id': i, 'name': (names or {}).get(i), 'remapster': None, 'image': None} for i in ids]})


def busy():
    repo = checkout('busy')
    ids = range(1, 17)
    zone_json(repo, 900, 'Rehearsal Halls', ids, {1: 'Upper hall', 2: 'Lower hall', 4: 'Bell tower', 6: 'East wing'})
    maps = {}
    told = {'step': 'debrief', 'start': ago(9500), 's': 14.0, 'ok': True, 'cost_usd': 0.18, 'sessions': 4, 'from_reports': 0,
            'part': 1}
    for k in (1, 2, 3):                           # completed: the zone's debrief is still to come
        write_map(repo, f'900/{k}', done_roles(9000 - k * 600, k - 1), 'ended',
                  steps=[setup_step(9100), *([told] if k == 1 else [])],
                  debrief={'state': 'due', **({'part': 1, 'start': ago(9500), 'end': ago(9486), 'asked': 4, 'answered': 4}
                                              if k == 1 else {})},
                  rounds=[{'loop': 1, 'round': n} for n in range(k + 1)],
                  end={'at': ago(4000 - k * 600), 'how': 'no open findings'})
        maps[f'900/{k}'] = 'finished'
    write_map(repo, '900/4', (), 'setup', held=True, setup={'at': 'texture', 'since': ago(9), 'start': ago(41),
                                                            'parts': {'geometry': 20.1, 'floor': 9.8}})
    write_map(repo, '900/5', (), 'setup', held=True, setup={'at': 'geometry', 'since': ago(6), 'start': ago(6)})
    first = lambda r: [(r, [ran(r, 1, 4000, 500)])]
    write_map(repo, '900/6', [*first('surveyor'), ('cartographer', [at_work('cartographer', 1, 700)])], held=True,
              live='cartographer', log=('cartographer', 700), steps=[setup_step(4600)])
    write_map(repo, '900/7', [*done_roles(5000, 0)[:3], ('reviewer', [at_work('reviewer', 1, 260, 'review')])], 'review',
              held=True, live='reviewer', log=('reviewer', 260), steps=[setup_step(5100)])
    write_map(repo, '900/8', [('surveyor', [at_work('surveyor', 1, 380)])], held=True, live='surveyor',
              log=('surveyor', 380), steps=[setup_step(450)])
    write_map(repo, '900/9', [*done_roles(6000, 0)[:2], ('decorator', [at_work('decorator', 1, 150)])], held=True,
              live='decorator', log=('decorator', 150), steps=[setup_step(6100)])
    write_map(repo, '900/10', done_roles(3000, 0)[:2], held=True, steps=[setup_step(3100)], queued=10)
    for k in range(11, 17):                       # in line for their setup
        write_map(repo, f'900/{k}', (), None, queued=k)
    for k in range(4, 17):
        maps[f'900/{k}'] = ZR.WAITING if k > 10 else ZR.RUNNING
    z = ZR.ZoneBundle('900', repo)
    put(os.path.join(z.root, ZR.FILE), {'format': ZR.FORMAT, 'zone': 900, 'repo': repo, 'state': 'maps',
                                        'started': ago(9200), 'ended': None, 'cut': {'at': ago(9200), 's': 61.0, 'ok': True},
                                        'maps': {m: {'state': s, 'since': ago(100), 'why': None} for m, s in maps.items()},
                                        'review': None})
    put(SN.path(z), {'format': SN.FORMAT, 'map': '900', 'repo': repo, 'state': 'build', 'roles': {}, 'steps': []})
    HELD.add(os.path.join(z.root, 'run.lock'))
    return repo


def debrief():
    repo = checkout('debrief')
    zone_json(repo, 901, 'Rehearsal Cellars', [0], {0: 'Cellars'})
    write_map(repo, '901/0', done_roles(5000, 2), 'debrief', held=True, steps=[setup_step(5100)],
              rounds=[{'loop': 1, 'round': n} for n in range(1, 4)],
              debrief={'state': 'running', 'part': 1, 'how': 'ended', 'start': ago(9), 'asked': 4, 'answered': 2})
    return repo


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('scene', choices=('busy', 'debrief'))
    p.add_argument('--port', type=int, default=0)
    a = p.parse_args()
    repo = {'busy': busy, 'debrief': debrief}[a.scene]()
    listed = os.path.join(repo, 'ui.repos')
    ui.register(repo, listed)
    ui.session_of = lambda b: LIVE.get(b.map)    # the scene's sessions and locks, for this process's server
    ui.lock_held = lambda path: path in HELD
    server = ui.Server(('127.0.0.1', a.port), listed)
    print(f'http://127.0.0.1:{server.server_address[1]}/\ncheckout: {repo}', flush=True)
    server.serve_forever()


if __name__ == '__main__':
    main()
