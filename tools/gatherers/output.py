"""Generated-marker files: one per zone, shaped like the addon's metadata/zones/<zone>.json so Remapster can read them.

    {
      "zone": 230,
      "generator": "tools/gatherers",
      "tiers": ["own"],
      "inputs": {"client_tables": "2026-11-27", "captures": [...], "lsb": null},
      "maps": [ {"markers": [ {marker entry}, ... ]}, ... ],   // same order and length as the zone file's maps[]
      "unplaced": [ {"marker": ..., "gatherer": ..., "reason": ..., "entity": {...}}, ... ]
    }

A marker entry carries the runtime fields (marker, x, y, and click/zone/map for transitions) followed by
provenance the runtime ignores: rule, gatherer, tier, source, ref, world, entity, floor, projection.
"""
import json
import os

GENERATOR = 'tools/gatherers'


def marker_entry(m, placement):
    e = {'marker': m.key, 'x': placement.x, 'y': placement.y}
    if m.dest_zone is not None:
        e['click'] = 'transition'
        e['zone'] = m.dest_zone
        if m.dest_map is not None:
            e['map'] = m.dest_map
    e.update({
        'rule': m.key,
        'gatherer': m.gatherer,
        'tier': m.tier,
        'source': m.source,
        'ref': m.ref,
        'world': {'x': round(m.world[0], 3), 'y': round(m.world[1], 3), 'z': round(m.world[2], 3)},
    })
    if m.entity:
        e['entity'] = m.entity
    e['floor'] = placement.floor_by
    e['projection'] = placement.projected_by
    return e


def unplaced_entry(u):
    e = {'marker': u.key, 'gatherer': u.gatherer, 'reason': u.reason}
    if u.entity:
        e['entity'] = u.entity
    if u.ref:
        e['ref'] = u.ref
    return e


def zone_document(zone, n_maps, placed, unplaced, inputs):
    maps = [{'markers': []} for _ in range(max(n_maps, 1))]
    for m, p in placed:
        maps[p.map_index - 1]['markers'].append(marker_entry(m, p))
    for mp in maps:
        mp['markers'].sort(key=lambda e: (e['marker'], e['x'], e['y']))
    return {
        'zone': zone,
        'generator': GENERATOR,
        'tiers': sorted({m.tier for m, _ in placed}),  # tiers of the placed markers
        'inputs': inputs,
        'maps': maps,
        'unplaced': sorted((unplaced_entry(u) for u in unplaced),
                           key=lambda e: (e['marker'], (e.get('entity') or {}).get('index', 0), e['reason'])),
    }


def dumps(doc):
    """Indented JSON with one marker or unplaced entry per line, so a re-run diffs line by line."""
    def one(v):
        return json.dumps(v, ensure_ascii=False)
    head = {k: v for k, v in doc.items() if k not in ('maps', 'unplaced')}
    lines = ['{'] + [f'  {one(k)}: {one(v)},' for k, v in head.items()]
    lines.append('  "maps": [')
    for i, mp in enumerate(doc['maps']):
        rows = [f'      {one(m)}' for m in mp['markers']]
        body = ('\n' + ',\n'.join(rows) + '\n    ') if rows else ''
        lines.append(f'    {{"markers": [{body}]}}' + (',' if i < len(doc['maps']) - 1 else ''))
    lines.append('  ],')
    rows = [f'    {one(u)}' for u in doc['unplaced']]
    lines.append('  "unplaced": [' + (('\n' + ',\n'.join(rows) + '\n  ') if rows else '') + ']')
    lines.append('}')
    return '\n'.join(lines) + '\n'


def write_zone(out_dir, doc):
    d = os.path.join(out_dir, 'markers')
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, f'{doc["zone"]}.json')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(dumps(doc))
    return path
