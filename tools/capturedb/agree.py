"""Which positions enough accounts agree on. A source is a GitHub account, however many files it sends."""
import math
import re
from collections import Counter, defaultdict, namedtuple
from dataclasses import dataclass, field

from . import rcap

# Things that jump between several places. Of anything else, two places contradict each other.
SEVERAL = re.compile(r'Treasure (Chest|Coffer)|(Harvesting|Logging|Mining|Excavation) Point|\?\?\?')
MAX_EACH = 50                  # positions of one thing that count from one account

Rules = namedtuple('Rules', 'accounts within monsters_within without', defaults=(2, 1.0, 20.0, ()))      # `without`: names of accounts
Seen = namedtuple('Seen', 'account record')


@dataclass
class Spot:
    """Positions that lie together, round the one of them that most accounts have something near to."""
    centre: rcap.Record
    seen: list
    status: str = 'waiting'    # accepted, waiting, doubtful (off our floor), conflict, outlier (a monster far from where it is accepted)

    @property
    def accounts(self):
        return {s.account for s in self.seen}

    @property
    def radius(self):
        return max(distance(self.centre, s.record) for s in self.seen)


@dataclass
class Thing:
    zone: int
    id: int                    # what the client has now, None when that is not clear
    name: str                  # escaped
    monster: bool
    notes: set = field(default_factory=set)
    seen: list = field(default_factory=list)
    spots: list = field(default_factory=list)


def distance(a, b):
    return math.dist((a.x, a.y, a.z), (b.x, b.y, b.z))


def group(seen, within):
    """Spots: take the position that the most accounts have something within `within` yalms of, with all that is there, and go on
    with the rest."""
    near = [{j for j, b in enumerate(seen) if distance(a.record, b.record) <= within} for a in seen]
    left, out = set(range(len(seen))), []
    while left:
        best = max(sorted(left), key=lambda i: (len({seen[j].account for j in near[i] & left}), len(near[i] & left)))
        out.append(Spot(seen[best].record, [seen[j] for j in sorted(near[best] & left)]))
        left -= near[best]
    return out


def judge(thing, rules, on_floor):
    """Group what was seen of a thing, and give each spot its status."""
    thing.spots = group(thing.seen, rules.monsters_within if thing.monster else rules.within)
    agreed = [s for s in thing.spots if len(s.accounts) >= rules.accounts]
    roams = thing.monster or SEVERAL.fullmatch(rcap.plain(thing.name))
    unsure = len(agreed) > 1 or not agreed and len({s.account for s in thing.seen}) >= rules.accounts
    for s in thing.spots:
        if not roams and (unsure or agreed and s not in agreed):
            s.status = 'conflict'
        elif thing.monster and agreed and s not in agreed:
            s.status = 'outlier'
        elif on_floor(thing.zone, s.centre.x, s.centre.y, s.centre.z) is False:
            s.status = 'doubtful'
        elif s in agreed:
            s.status = 'accepted'


def things(store, game, rules=Rules(), runs=None):
    """(every thing but the marks, with its spots; Counter of (account, why) for positions that do not count). `runs`: only what
    came up to that run."""
    found, passed, first = {}, Counter(), {}
    each = defaultdict(int)
    for row in store.rows("select f.account, f.account_id, p.* from position p join file f on f.id = p.file where p.kind != 'mark' and f.run <= ? "
                          'order by f.issue, f.id, p.rowid', store.last_run() if runs is None else runs):
        if row['account'] in rules.without:
            continue
        account, r = row['account_id'], rcap.Record(*tuple(row)[3:])
        # The files are public. The same place in the same second from a second account is most likely a copy, and no second source
        if first.setdefault((r.zone, r.id, r.x, r.y, r.z, r.time), account) != account:
            passed[account, 'the same to the second as from another account'] += 1
            continue
        i, note = game.resolve(r.zone, r.id, rcap.plain(r.name))
        key = (r.zone, i or -r.id, r.name, r.kind == 'monster')
        each[account, key] += 1
        if each[account, key] > MAX_EACH:
            passed[account, f'more than {MAX_EACH} positions of one thing'] += 1
            continue
        t = found.setdefault(key, Thing(r.zone, i, r.name, r.kind == 'monster'))
        t.notes |= {note} - {None}
        t.seen.append(Seen(account, r))
    for t in found.values():
        if t.id:
            judge(t, rules, game.on_floor)
    return sorted(found.values(), key=lambda t: (t.zone, t.monster, t.name, t.id or 0)), passed
