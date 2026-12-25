"""Compare generated markers with the hand-placed ones of zones/ and write a markdown report.

Per zone and map, markers of one family pair up greedily by distance (closest first, up to `pair_radius`):

    matched  paired, within `tolerance` px
    moved    paired, farther than `tolerance`; at merge the hand-placed position wins (owner, 2026-12-14)
    missing  hand-placed, no generated partner; kept as is
    new      generated, no hand-placed partner; the only markers a merge would add

Families: every zone-line key (zone, zone_N, zone_to[_N], zone_from[_N]) is one family and also pairs on
the destination zone; any other key is its own family. One-way direction and numbers on zone lines are
editorial and hand-picked, so a generated `zone` pairs with any of them and the key difference is not reported.
"""
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass

ZONE_FAMILY = re.compile(r'^zone(_to|_from)?(_\d+)?$')


def family(key):
    return 'zone' if ZONE_FAMILY.match(key) else key


@dataclass
class Pair:
    zone: int
    map: int
    status: str  # matched | moved | missing | new
    hand: dict = None
    gen: dict = None
    distance: float = None  # px, of a matched or moved one

    @property
    def key(self):
        return (self.gen or self.hand)['marker']


def _group(markers):
    g = defaultdict(list)
    for m in markers:
        fam = family(m['marker'])
        g[(fam, m.get('to', {}).get('zone') if fam == 'zone' else None)].append(m)
    return g


def compare_map(zone, map_id, hand, gen, pixel, tolerance, pair_radius):
    """Pairs for one map. `hand` and `gen` are entries of the zone's files; pixel(entry) is where one is on the map, in px of 2048."""
    out = []
    hg, gg = _group(hand), _group(gen)
    for k in sorted(set(hg) | set(gg), key=str):
        hs, gs = hg.get(k, []), gg.get(k, [])
        cands = sorted((math.dist(pixel(h), pixel(g)), i, j) for i, h in enumerate(hs) for j, g in enumerate(gs))
        used_h, used_g = set(), set()
        for d, i, j in cands:
            if d > pair_radius or i in used_h or j in used_g:
                continue
            used_h.add(i)
            used_g.add(j)
            out.append(Pair(zone, map_id, 'matched' if d <= tolerance else 'moved', hs[i], gs[j], d))
        out += [Pair(zone, map_id, 'missing', hand=h) for i, h in enumerate(hs) if i not in used_h]
        out += [Pair(zone, map_id, 'new', gen=g) for j, g in enumerate(gs) if j not in used_g]
    return out


def in_scope(key, selected_keys):
    """Is a hand-placed key something this run could have produced?"""
    if family(key) == 'zone':
        return any(family(k) == 'zone' for k in selected_keys)
    return key in selected_keys


def compare_zone(zone, hand, gen, pixel, selected_keys, tolerance, pair_radius):
    """compare_map for every map of a zone; pixel(map, x, y) is where a place is on a map. An entry without a map has no partner
    and is not compared."""
    pairs = []
    hand = [m for m in hand if m['map'] is not None and in_scope(m['marker'], selected_keys)]
    gen = [m for m in gen if m['map'] is not None]
    for i in sorted({m['map'] for m in [*hand, *gen]}):
        pairs += compare_map(zone, i, [m for m in hand if m['map'] == i], [m for m in gen if m['map'] == i],
                             lambda e: pixel(i, e['x'], e['y']), tolerance, pair_radius)
    return pairs


def gatherer_of(key, gatherer_keys):
    for name, keys in gatherer_keys.items():
        if key in keys or (family(key) == 'zone' and any(family(k) == 'zone' for k in keys)):
            return name
    return '?'


# ------------------------------------------------------------------------------------------------ markdown

def _fmt(m):
    if not m:
        return '-'
    s = f'`{m["marker"]}` ({m["x"]:.1f}, {m["y"]:.1f})'
    if 'to' in m:
        s += f' -> {m["to"]["zone"]}'
    return s


def render(title, run_info, zones, gatherer_keys, tolerance, pair_radius):
    """zones: [(zone id, zone name, pairs, generated entries, unplaced)]."""
    lines = [f'# {title}', '']
    lines += [f'- {k}: {v}' for k, v in run_info.items()]
    lines += [f'- matched: within {tolerance} px of a hand-placed marker of the same family (2048 px maps); '
              f'moved: paired but farther, up to {pair_radius} px',
              '- merge rule (owner, 2026-12-14): a hand-placed marker keeps its position and key; only `new` '
              'markers would be added. Zone-line direction and numbers are hand-picked.', '']

    lines += ['## Totals by gatherer and tier', '',
              'Missing markers have no tier: they are counted on the gatherer\'s `all` row.', '',
              '| gatherer | tier | generated | matched | moved | new | missing | unplaced |',
              '|---|---|---|---|---|---|---|---|']
    for g in gatherer_keys:
        pairs = [p for _, _, ps, _, _ in zones for p in ps if gatherer_of(p.key, gatherer_keys) == g]
        gen = [m for _, _, _, made, _ in zones for m in made if m['gatherer'] == g]
        unplaced = sum(1 for *_, left in zones for u in left if u.gatherer == g)
        for tier in sorted({m['tier'] for m in gen}):
            c = Counter(p.status for p in pairs if p.gen and p.gen['tier'] == tier)
            n = sum(1 for m in gen if m['tier'] == tier)
            lines.append(f'| {g} | {tier} | {n} | {c["matched"]} | {c["moved"]} | {c["new"]} | - | - |')
        c = Counter(p.status for p in pairs)
        lines.append(f'| {g} | all | {len(gen)} | {c["matched"]} | {c["moved"]} | {c["new"]} | {c["missing"]} | '
                     f'{unplaced} |')

    lines += ['', '## By icon', '',
              'Hand-placed keys count under their own key (`zone_1`); generated ones under the key the gatherer '
              'chose (`zone`).', '',
              '| icon | gatherer | generated | tiers | matched | moved | new | missing | unplaced |',
              '|---|---|---|---|---|---|---|---|---|']
    by_key = defaultdict(lambda: {'gen': Counter(), 'status': Counter(), 'unplaced': 0})
    for _, _, ps, made, left in zones:
        for m in made:
            by_key[m['marker']]['gen'][m['tier']] += 1
        for u in left:
            by_key[u.key]['unplaced'] += 1
        for p in ps:
            by_key[p.hand['marker'] if p.status == 'missing' else p.gen['marker']]['status'][p.status] += 1
    for k in sorted(by_key, key=lambda k: (gatherer_of(k, gatherer_keys), _natural(k))):
        v = by_key[k]
        c = v['status']
        tiers = ', '.join(sorted(v['gen'])) or '-'
        lines.append(f'| `{k}` | {gatherer_of(k, gatherer_keys)} | {sum(v["gen"].values())} | {tiers} | '
                     f'{c["matched"]} | {c["moved"]} | {c["new"]} | {c["missing"]} | {v["unplaced"]} |')
    lines += ['', '## By zone', '',
              '| zone | name | gatherer | generated | matched | moved | missing | new | unplaced |',
              '|---|---|---|---|---|---|---|---|---|']
    for zid, name, pairs, made, left in zones:
        for g in gatherer_keys:
            ps = [p for p in pairs if gatherer_of(p.key, gatherer_keys) == g]
            gen = sum(1 for m in made if m['gatherer'] == g)
            unp = sum(1 for u in left if u.gatherer == g)
            c = Counter(p.status for p in ps)
            lines.append(f'| {zid} | {name} | {g} | {gen} | {c["matched"]} | {c["moved"]} | {c["missing"]} | '
                         f'{c["new"]} | {unp} |')

    lines += ['', '## Details', '']
    for zid, name, pairs, made, left in zones:
        lines += [f'### {zid} {name}', '']
        interesting = [p for p in pairs if p.status != 'matched' or
                       (family(p.key) != 'zone' and p.hand['marker'] != p.gen['marker'])]
        matched = [p for p in pairs if p.status == 'matched']
        lines.append(f'{len(matched)} matched' + (f' (median {_median([p.distance for p in matched]):.0f} px)'
                                                   if matched else '') + '.')
        if interesting:
            lines += ['', '| status | map | hand-placed | generated | distance | source |', '|---|---|---|---|---|---|']
            order = {'moved': 0, 'missing': 1, 'new': 2, 'matched': 3}
            for p in sorted(interesting, key=lambda p: (order[p.status], p.map, p.key)):
                d = f'{p.distance:.0f}' if p.distance is not None else '-'
                src = f'{p.gen["tier"]} {p.gen["source"]} {p.gen["ref"]}' if p.gen else '-'
                status = p.status if p.status != 'matched' else 'matched (key differs)'
                lines.append(f'| {status} | {p.map} | {_fmt(p.hand)} | {_fmt(p.gen)} | {d} | {src} |')
        reasons = Counter((u.key, u.reason) for u in left)
        if reasons:
            lines += ['', 'Unplaced: ' + '; '.join(f'`{k}` x{n} ({r})' for (k, r), n in sorted(reasons.items())) + '.']
        lines.append('')
    return '\n'.join(lines)


def _natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def _median(xs):
    xs = sorted(xs)
    n = len(xs)
    return (xs[n // 2] + xs[(n - 1) // 2]) / 2
