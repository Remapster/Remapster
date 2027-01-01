"""python -m tools.gatherers [--zones ...] [--icons ...] [--out DIR] [--dry-run] [--captures PATH] [--allow-lsb LSB]

Run from the repo root. See tools/gatherers/README.md.
"""
import argparse
import logging
import os
import sys

from tools import zonedata

from . import gatherers, maps, output, positions, report, rules
from .dat import DEFAULT_ROOT, Client

log = logging.getLogger('gatherers')

GATHERERS = {'zonelines': gatherers.ZONELINE_KEYS, 'travel': gatherers.TRAVEL_KEYS}
DEFAULT_OUT = zonedata.ZONES
LSB_OUT = 'build/gatherers-lsb'
REPORT = 'build/gatherers-report.md'
DEFAULT_CAPTURES = 'tools/gatherers/captures'


def parse_zones(text):
    out = set()
    for part in text.split(','):
        part = part.strip()
        if '-' in part:
            a, b = part.split('-')
            out.update(range(int(a), int(b) + 1))
        elif part:
            out.add(int(part))
    return sorted(out)


def build_parser():
    p = argparse.ArgumentParser(prog='python -m tools.gatherers', description=__doc__.split('\n\n')[0])
    p.add_argument('--zones', type=parse_zones, help='zone ids and ranges, e.g. 230,235,100-110 (default: every '
                   'zone of zones/world.json)')
    p.add_argument('--icons', nargs='*', default=[], help='icon keys or globs from entity-rules.yaml '
                   '(default: every key a gatherer handles)')
    p.add_argument('--gatherers', default=','.join(GATHERERS), help=f'comma list of {", ".join(GATHERERS)}')
    p.add_argument('--out', help=f'output folder (default {DEFAULT_OUT}; with --allow-lsb, {LSB_OUT})')
    p.add_argument('--report', help=f'the report (default {REPORT}; with --out or --allow-lsb, report.md in that folder)')
    p.add_argument('--dry-run', action='store_true', help='print the summary, write nothing')
    p.add_argument('--client', default=DEFAULT_ROOT, help='FINAL FANTASY XI install folder (read-only)')
    p.add_argument('--captures', nargs='*', help=f'live capture files (.json, .txt) or folders (default {DEFAULT_CAPTURES} '
                   'when it exists)')
    p.add_argument('--allow-lsb', metavar='LSB_CHECKOUT', help='use LandSandBoat npcs.yaml positions from this local '
                   'checkout as the last source (fallback_2). Output must stay out of git.')
    p.add_argument('--tolerance', type=float, default=40, help='validation: matched within this many px (default 40)')
    p.add_argument('--pair-radius', type=float, default=250, help='validation: pair up to this many px (default 250)')
    p.add_argument('--repo', default='.', help='Remapster repo root (default: current folder)')
    p.add_argument('-v', '--verbose', action='store_true')
    return p


def check_lsb_out(repo, out):
    """LSB-derived output may live outside the repo or under its gitignored build/ folder, nowhere else."""
    repo, out = os.path.realpath(repo), os.path.realpath(out)
    if os.path.commonpath([repo, out]) == repo and os.path.commonpath([os.path.join(repo, 'build'), out]) != \
            os.path.join(repo, 'build'):
        raise SystemExit(f'--allow-lsb output must be outside the repo or under build/: {out}')


def zone_name(repo, zone):
    """The zone's name in zones/world.json, '' without one."""
    return zonedata.world_zones(repo).get(zone, {}).get('name') or ''


def main(argv=None):
    a = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.INFO if a.verbose else logging.WARNING, format='%(levelname)s %(name)s: %(message)s')

    gatherer_names = [g.strip() for g in a.gatherers.split(',') if g.strip()]
    unknown = set(gatherer_names) - set(GATHERERS)
    if unknown:
        raise SystemExit(f'unknown gatherers: {", ".join(sorted(unknown))}')
    ours = os.path.join(a.repo, DEFAULT_OUT)
    out_dir = a.out or (LSB_OUT if a.allow_lsb else ours)
    into_ours = os.path.realpath(out_dir) == os.path.realpath(ours)
    if a.allow_lsb:
        check_lsb_out(a.repo, out_dir)
    if into_ours and (a.icons or gatherer_names != list(GATHERERS)) and not a.dry_run:
        raise SystemExit('a run of some icons or gatherers would drop the other entries of its zones: give another --out')

    client = Client(a.client)
    all_rules = rules.load(os.path.join(a.repo, rules.RULES_PATH))
    handled = rules.select(all_rules, [k for g in gatherer_names for k in GATHERERS[g]])
    selected = rules.select(handled, a.icons)
    if not selected:
        raise SystemExit('no rule matches --icons within the chosen gatherers')
    gatherer_keys = {g: set(rules.select(selected, GATHERERS[g])) for g in gatherer_names}
    gatherer_keys = {g: keys for g, keys in gatherer_keys.items() if keys}

    capture_paths = a.captures if a.captures is not None else (
        [os.path.join(a.repo, DEFAULT_CAPTURES)] if os.path.isdir(os.path.join(a.repo, DEFAULT_CAPTURES)) else [])
    sources = [positions.LiveCaptures(capture_paths)]
    if a.allow_lsb:
        sources.append(positions.LsbNpcs(a.allow_lsb))
    layer = positions.PositionLayer(sources)
    inputs = {
        'client_tables': client.tables_date,
        'captures': sorted(os.path.basename(f) for f in sources[0].files),
        'lsb': sources[1].commit if a.allow_lsb else None,
    }

    atlas = maps.Atlas(client, a.repo)
    zones = a.zones or atlas.zone_ids()
    links = gatherers.RidLinks(client) if gatherer_keys.get('zonelines') else None

    results = []
    for z in zones:
        zone = atlas.zone(z)
        if zone.clone is not None:
            log.info('zone %d is a clone of %s: skipped', z, zone.clone)
            continue
        found, unplaced = [], []
        if links:
            f, u = gatherers.zonelines(z, selected, links, atlas)
            found += f
            unplaced += u
        if gatherer_keys.get('travel'):
            f, u = gatherers.travel(z, selected, client, layer)
            found += f
            unplaced += u
        placed = []
        for m in found:
            p, why = zone.place(*m.world, map_id=m.map_id)
            if p:
                placed.append((m, p))
            else:
                placed.append((m, maps.Placement(None, why)))       # its place in the world is known all the same
                unplaced.append(gatherers.Unplaced(m.key, m.gatherer, why, m.entity, m.ref))
        if not placed and not unplaced:
            continue
        made = output.entries(placed)
        pairs = report.compare_zone(z, zonedata.placed(z, a.repo), made, zone.pixel, selected, a.tolerance, a.pair_radius)
        results.append((z, atlas.listed.get(z, {}).get('name') or '', pairs, made, unplaced))

    run_info = {
        'command': ' '.join(['python -m tools.gatherers', *(argv if argv is not None else sys.argv[1:])]),
        'tiers allowed': ', '.join(layer.tiers) + (' (LSB is build-time only: do not commit this output)'
                                                    if a.allow_lsb else ''),
        'client tables': inputs['client_tables'],
        'live captures': ', '.join(inputs['captures']) or 'none',
        'LSB commit': inputs['lsb'] or 'not used',
        'zones with output': len(results),
    }
    text = report.render('Gatherer validation report', run_info, results, gatherer_keys, a.tolerance, a.pair_radius)
    if a.dry_run:
        print(text.split('\n## By zone')[0])
        return 0
    made = {z: rows for z, _, _, rows, _ in results}
    for z in zones:
        output.write_zone(out_dir, z, made.get(z, []), inputs)
    path = a.report or (REPORT if into_ours else os.path.join(out_dir, 'report.md'))
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text + '\n')
    print(f'wrote {sum(1 for r in results if r[3])} zones to {out_dir}, and {path}')
    return 0
