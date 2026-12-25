"""What a run writes: zones/<zone>/exits.generated.json, and markers.generated.json for what is no exit (docs/zone-data.md).

An entry has what a hand-placed one has (marker, map, x, y, z, position, to) and where it comes from: gatherer, tier, source,
ref, entity, map_by. One that a run could not put on a map has the map null, and map_by says why. What has no position is in
the report only.
"""
import os

from tools import zonedata

GENERATOR = 'tools/gatherers'


def entry(m, placement):
    e = {'marker': m.key, 'map': placement.map, **{k: round(v, 3) + 0.0 for k, v in zip('xyz', m.world)}, 'position': 'exact'}
    if m.dest_zone is not None:
        e['to'] = {'zone': m.dest_zone, **({'map': m.dest_map} if m.dest_map is not None else {})}
    e.update(gatherer=m.gatherer, tier=m.tier, source=m.source, ref=m.ref)
    if m.entity:
        e['entity'] = m.entity
    return {**e, 'map_by': placement.by}


def entries(placed):
    """The entries of a zone, in an order that stays the same from run to run."""
    return sorted((entry(m, p) for m, p in placed), key=lambda e: (e['map'] is None, e['map'] or 0, e['marker'], e['x'], e['y'], e['ref']))


def write_zone(out_dir, zone, made, inputs):
    """Writes a zone's files; one that has nothing any more goes."""
    for name, rows in ((zonedata.GENERATED_EXITS, [e for e in made if zonedata.is_exit(e)]),
                       (zonedata.GENERATED_MARKERS, [e for e in made if not zonedata.is_exit(e)])):
        path = os.path.join(out_dir, str(zone), name)
        if rows:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(zonedata.text(name, zone, rows, generator=GENERATOR, inputs=inputs))
        elif os.path.exists(path):
            os.remove(path)
