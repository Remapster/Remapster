"""Compare generated markers with the hand-placed ones in addons/remapster/metadata/zones and write a markdown report.

Per zone and map, markers of one family pair up greedily by distance (closest first, up to `pair_radius`):

    matched  paired, within `tolerance` px
    moved    paired, farther than `tolerance`; at merge the hand-placed position wins (owner, 2026-12-14)
    missing  hand-placed, no generated partner; kept as is
    new      generated, no hand-placed partner; the only markers a merge would add

Families: every zone-line key (zone, zone_N, zone_to[_N], zone_from[_N]) is one family and also pairs on
the destination zone; any other key is its own family. One-way direction and numbers on zone lines are
editorial and hand-picked, so a generated `zone` pairs with any of them and the key difference is not reported.
"""
import logging
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass

log = logging.getLogger(__name__)

ZONE_FAMILY = re.compile(r'^zone(_to|_from)?(_\d+)?$')


def family(key):
    return 'zone' if ZONE_FAMILY.match(key) else key


@dataclass
class Pair:
    zone: int
    map_index: int
    status: str  # matched | moved | missing | new
    hand: dict = None
    gen: dict = None

    @property
    def distance(self):
        if self.hand and self.gen:
            return math.dist((self.hand['x'], self.hand['y']), (self.gen['x'], self.gen['y']))
        return None

    @property
    def key(self):
        return (self.gen or self.hand)['marker']


def _group(markers):
    g = defaultdict(list)
    for m in markers:
        fam = family(m['marker'])
        g[(fam, m.get('zone') if fam == 'zone' else None)].append(m)
    return g


def compare_map(zone, map_index, hand, gen, tolerance, pair_radius):
    """Pairs for one map. `hand` and `gen` are marker dicts with marker, x, y (and zone for transitions)."""
    out = []
    hg, gg = _group(hand), _group(gen)
    for k in sorted(set(hg) | set(gg), key=str):
        hs, gs = hg.get(k, []), gg.get(k, [])
        cands = sorted((math.dist((h['x'], h['y']), (g['x'], g['y'])), i, j)
                       for i, h in enumerate(hs) for j, g in enumerate(gs))
        used_h, used_g = set(), set()
        for d, i, j in cands:
            if d > pair_radius or i in used_h or j in used_g:
                continue
            used_h.add(i)
            used_g.add(j)
            out.append(Pair(zone, map_index, 'matched' if d <= tolerance else 'moved', hs[i], gs[j]))
        out += [Pair(zone, map_index, 'missing', hand=h) for i, h in enumerate(hs) if i not in used_h]
        out += [Pair(zone, map_index, 'new', gen=g) for j, g in enumerate(gs) if j not in used_g]
    return out


def in_scope(key, selected_keys):
    """Is a hand-placed key something this run could have produced?"""
    if family(key) == 'zone':
        return any(family(k) == 'zone' for k in selected_keys)
    return key in selected_keys


def compare_zone(zone, zone_doc, gen_doc, selected_keys, tolerance, pair_radius):
    pairs = []
    hand_maps = zone_doc.get('maps') or []
    for i in range(1, max(len(hand_maps), len(gen_doc['maps'])) + 1):
        hand = []
        for m in (hand_maps[i - 1].get('markers') or [] if i <= len(hand_maps) else []):
            if not in_scope(m.get('marker', ''), selected_keys):
                continue
            if 'x' in m and 'y' in m:
                hand.append(m)
            else:
                log.warning('zone %d map %d: hand-placed %s has no x/y; not compared', zone, i, m.get('marker'))
        gen = gen_doc['maps'][i - 1]['markers'] if i <= len(gen_doc['maps']) else []
        pairs += compare_map(zone, i, hand, gen, tolerance, pair_radius)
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
    s = f'`{m["marker"]}` ({m["x"]}, {m["y"]})'
    if m.get('zone') is not None:
        s += f' -> {m["zone"]}'
    return s


def render(title, run_info, zones, gatherer_keys, tolerance, pair_radius):
    """zones: [(zone id, zone name, pairs, gen_doc)]."""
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
        pairs = [p for _, _, ps, _ in zones for p in ps if gatherer_of(p.key, gatherer_keys) == g]
        gen = [m for _, _, _, d in zones for mp in d['maps'] for m in mp['markers'] if m['gatherer'] == g]
        unplaced = sum(1 for _, _, _, d in zones for u in d['unplaced'] if u['gatherer'] == g)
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
    for _, _, ps, d in zones:
        for mp in d['maps']:
            for m in mp['markers']:
                by_key[m['marker']]['gen'][m['tier']] += 1
        for u in d['unplaced']:
            by_key[u['marker']]['unplaced'] += 1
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
    for zid, name, pairs, doc in zones:
        for g in gatherer_keys:
            ps = [p for p in pairs if gatherer_of(p.key, gatherer_keys) == g]
            gen = sum(1 for mp in doc['maps'] for m in mp['markers'] if m['gatherer'] == g)
            unp = sum(1 for u in doc['unplaced'] if u['gatherer'] == g)
            c = Counter(p.status for p in ps)
            lines.append(f'| {zid} | {name} | {g} | {gen} | {c["matched"]} | {c["moved"]} | {c["missing"]} | '
                         f'{c["new"]} | {unp} |')

    lines += ['', '## Details', '']
    for zid, name, pairs, doc in zones:
        lines += [f'### {zid} {name}', '']
        interesting = [p for p in pairs if p.status != 'matched' or
                       (family(p.key) != 'zone' and p.hand['marker'] != p.gen['marker'])]
        matched = [p for p in pairs if p.status == 'matched']
        lines.append(f'{len(matched)} matched' + (f' (median {_median([p.distance for p in matched]):.0f} px)'
                                                   if matched else '') + '.')
        if interesting:
            lines += ['', '| status | map | hand-placed | generated | distance | source |', '|---|---|---|---|---|---|']
            order = {'moved': 0, 'missing': 1, 'new': 2, 'matched': 3}
            for p in sorted(interesting, key=lambda p: (order[p.status], p.map_index, p.key)):
                d = f'{p.distance:.0f}' if p.distance is not None else '-'
                src = f'{p.gen["tier"]} {p.gen["source"]} {p.gen["ref"]}' if p.gen else '-'
                status = p.status if p.status != 'matched' else 'matched (key differs)'
                lines.append(f'| {status} | {p.map_index} | {_fmt(p.hand)} | {_fmt(p.gen)} | {d} | {src} |')
        reasons = Counter((u['marker'], u['reason']) for u in doc['unplaced'])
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
