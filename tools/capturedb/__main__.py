"""python -m tools.capturedb fetch | report | export FILE

Run from the repo root. See tools/capturedb/README.md.
"""
import argparse
import json
import os
from collections import Counter, defaultdict

from tools import zonedata
from tools.gatherers import dat

from . import agree, rcap
from .game import Game
from .store import REPO, Store, fetch

SETTING = 'captureData'
MARKS = 20                     # of one account in the report
ROWS = 200                     # of a section, so that one bad file cannot bury the rest


def data_folder(given):
    """The folder from --data or local.settings.json. Never in a git checkout: the files are the players'."""
    if not given and os.path.exists(dat.LOCAL_SETTINGS):
        with open(dat.LOCAL_SETTINGS, encoding='utf-8-sig') as fh:
            given = json.load(fh).get(SETTING)
    if not given:
        raise SystemExit(f'where is the database? Give --data FOLDER, or "{SETTING}" in {dat.LOCAL_SETTINGS}')
    top = folder = os.path.realpath(os.path.expanduser(given))
    while top != os.path.dirname(top):
        if os.path.exists(os.path.join(top, '.git')):
            raise SystemExit(f'the database must not be in a git checkout: {folder}')
        top = os.path.dirname(top)
    return folder


def place(r):
    return f'({r.x:.1f}, {r.y:.1f}, {r.z:.1f})'


def report(store, game, rules, zone_names):
    """The report as text. Everything of the players in it is ASCII without control characters (rcap.record)."""
    run = store.last_run()
    found, passed = agree.things(store, game, rules)
    before, _ = agree.things(store, game, rules, run - 1)
    known = [(t.zone, t.id, s.centre) for t in before for s in t.spots if s.status == 'accepted']
    names = {r['account_id']: r['account'] for r in store.rows('select account_id, account from file order by id')}
    spots, waiting, unclear, helped = defaultdict(list), defaultdict(Counter), [], Counter()
    zone = lambda z: f'{zone_names.get(z, "zone")} ({z})'
    who = lambda ids: ', '.join(sorted(names[i] for i in ids))
    for t in found:
        what, notes = f'{t.name or "(no name)"}, {zone(t.zone)}', ''.join(f'; {n}' for n in sorted(t.notes))
        if not t.id:
            unclear.append(f'{what}, id {t.seen[0].record.id}: {who({s.account for s in t.seen})}{notes}')
        for s in t.spots:
            if s.status == 'waiting':
                waiting[t.zone]['monsters' if t.monster else t.name or '(no name)'] += 1
                continue
            new = ''
            if s.status == 'accepted':
                helped.update(s.accounts)
                near = rules.monsters_within if t.monster else rules.within
                new = '' if any(k[:2] == (t.zone, t.id) and agree.distance(k[2], s.centre) <= near for k in known) else 'NEW '
            around = f', {s.radius:.0f} yalms around' if t.monster else ''
            spots[s.status].append(f'{new}{what}, id {t.id}: {place(s.centre)}{around}, by {who(s.accounts)}{notes}')
    files = store.rows('select * from file order by issue, id')
    left = defaultdict(list)
    for r in store.rows('select * from left_out'):
        left[r['file']].append(f'{r["lines"]} x {r["why"]}')
    counts = Counter(r['file'] for r in store.rows('select file from position'))
    marks = defaultdict(list)
    for r in store.rows("select f.account_id, f.issue, p.* from position p join file f on f.id = p.file where kind = 'mark' order by f.id"):
        marks[r['account_id']].append(f'{zone(r["zone"])} ({r["x"]:.1f}, {r["y"]:.1f}, {r["z"]:.1f}), {names[r["account_id"]]}, '
                                      f'issue {r["issue"]}: {r["name"]}')
    sections = [
        ('Files of the last fetch', [
            f'issue {f["issue"]}, {f["account"]}, {f["sent"][:10]}: ' + (f'REFUSED, {f["refused"]}' if f['refused'] else
            '; '.join([f'{counts[f["id"]]} positions', *left[f['id']]])) for f in files if f['run'] == run]),
        ('In conflict: accounts have it in different places', spots['conflict']),
        ('Doubtful: not on floor that we know', spots['doubtful']),
        ('Monsters far from where others saw them, left out', spots['outlier']),
        ('Not counted: id and name do not fit the game', unclear),
        ('Not counted: for another reason', [f'{names[a]}: {n} x {why}' for (a, why), n in sorted(passed.items())]),
        (f'Waiting for {rules.accounts} accounts', [f'{zone(z)}: ' + ', '.join(f'{n} x {k}' for k, n in sorted(c.items()))
                                                   for z, c in sorted(waiting.items())]),
        ('Marks, the players\' own words, never accepted by themselves', [
            m for ms in marks.values() for m in ms[:MARKS] + [f'... and {len(ms) - MARKS} more of this account'] * (len(ms) > MARKS)]),
        ('Who sent what', [
            f'{n}: {sum(not f["refused"] for f in mine)} files, {sum(counts[f["id"]] for f in mine)} positions, '
            f'{helped[a]} accepted places with their help, issues {", ".join(str(i) for i in sorted({f["issue"] for f in mine}))}'
            for a, n in sorted(names.items(), key=lambda x: x[1].lower()) for mine in [[f for f in files if f['account_id'] == a]]]),
    ]
    sections = [(head, rows[:ROWS] + [f'... and {len(rows) - ROWS} more'] * (len(rows) > ROWS), len(rows)) for head, rows in sections]
    accepted = spots['accepted']
    sections.insert(1, (f'Accepted: at least {rules.accounts} accounts have it', accepted, len(accepted)))
    return f'Data from {REPO}\n' + ''.join(f'\n{head} ({n})\n' + ''.join(f'  {r}\n' for r in rows) for head, rows, n in sections if rows)


def export(store, game, rules, doubtful=False):
    """What is accepted, in the players' format, as the tools in tools/gatherers read it. A spot gives one line, a monster's area
    all its positions."""
    wanted = ('accepted', 'doubtful') if doubtful else ('accepted',)
    lines = [f'# format: {rcap.FORMAT}', '# addon: tools.capturedb', f'# fields: {", ".join(rcap.FIELDS)}']
    for t in agree.things(store, game, rules)[0]:
        for s in t.spots:
            if s.status in wanted and len(s.accounts) >= rules.accounts:
                hint = next((x.record.map for x in s.seen if x.record.map is not None), None)      # Ashita gives no map
                for r in [x.record for x in s.seen] if t.monster else [s.centre._replace(map=hint)]:
                    lines.append(rcap.line(r._replace(id=t.id)))
    return '\n'.join([*lines, '# end of file', ''])


def main(argv=None):
    p = argparse.ArgumentParser(prog='python -m tools.capturedb', description='The local database of the files that players send.')
    p.add_argument('what', choices=('fetch', 'report', 'export'))
    p.add_argument('file', nargs='?', help='export: the file to write, .txt')
    p.add_argument('--data', help=f'the folder of the database (default: "{SETTING}" in local.settings.json)')
    p.add_argument('--client', default=dat.DEFAULT_ROOT, help='FINAL FANTASY XI install folder (read-only)')
    p.add_argument('--accounts', type=int, default=2, help='how many accounts must agree (default 2)')
    p.add_argument('--within', type=float, default=1, help='how near their positions must be, in yalms (default 1)')
    p.add_argument('--monsters-within', type=float, default=20, help='the same for monsters, which roam (default 20)')
    p.add_argument('--without', action='append', default=[], metavar='ACCOUNT', help='leave out what this account sent; can be repeated')
    p.add_argument('--doubtful', action='store_true', help='export: also what accounts agree on but is off our floor')
    a = p.parse_args(argv)
    if (a.what == 'export') != bool(a.file):
        p.error('export needs a file, the others take none')
    store = Store(data_folder(a.data))
    if a.what == 'fetch':
        n = store.last_run()
        for said in fetch(store):
            print(said)
        print('new files came, see the report' if store.last_run() > n else 'nothing new')
        return
    game, rules = Game(dat.Client(a.client).entities), agree.Rules(a.accounts, a.within, a.monsters_within, a.without)
    if a.what == 'report':
        print(report(store, game, rules, {z: e.get('name') for z, e in zonedata.world_zones().items()}), end='')
        return
    with open(a.file, 'w', encoding='ascii', newline='\n') as fh:
        fh.write(export(store, game, rules, a.doubtful))
    print(f'wrote {a.file}')


if __name__ == '__main__':
    main()
