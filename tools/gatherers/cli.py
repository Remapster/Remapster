"""python -m tools.gatherers [--zones ...] [--icons ...] [--out DIR] [--dry-run] [--captures PATH] [--allow-lsb LSB]

Run from the repo root. See tools/gatherers/README.md.
"""
import argparse
import json
import logging
import os
import re
import sys

from . import gatherers, maps, output, positions, report, rules
from .dat import DEFAULT_ROOT, Client

log = logging.getLogger('gatherers')

GATHERERS = {'zonelines': gatherers.ZONELINE_KEYS, 'travel': gatherers.TRAVEL_KEYS}
DEFAULT_OUT = 'addons/remapster/metadata/generated'
LSB_OUT = 'build/gatherers-lsb'
DEFAULT_CAPTURES = 'addons/remapster/metadata/captures'
# The names the old addon's files misspell, by zone, spelled as in the game's own zone list. Those files stay as they are.
NAMES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zone_names.json')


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
                   'zone with addons/remapster/metadata/zones/<zone>.json)')
    p.add_argument('--icons', nargs='*', default=[], help='icon keys or globs from entity-rules.yaml '
                   '(default: every key a gatherer handles)')
    p.add_argument('--gatherers', default=','.join(GATHERERS), help=f'comma list of {", ".join(GATHERERS)}')
    p.add_argument('--out', help=f'output folder (default {DEFAULT_OUT}; with --allow-lsb, {LSB_OUT})')
    p.add_argument('--dry-run', action='store_true', help='print the summary, write nothing')
    p.add_argument('--client', default=DEFAULT_ROOT, help='FINAL FANTASY XI install folder (read-only)')
    p.add_argument('--captures', nargs='*', help=f'live capture JSON files or folders (default {DEFAULT_CAPTURES} '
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
    """The zone's name: ours where the addon's files misspell it (NAMES), else the comment on the first line of its file,
    else the one beside it in the list of zones."""
    with open(NAMES, encoding='utf-8') as fh:
        ours = json.load(fh).get(str(zone))
    if ours:
        return ours
    p, m = os.path.join(repo, maps.ZONES_DIR, f'{zone}.json'), None
    if os.path.exists(p):
        with open(p, encoding='utf-8', errors='replace') as fh:
            m = re.search(r'//\s*(.+)', fh.readline())
    world = os.path.join(repo, os.path.dirname(maps.ZONES_DIR), 'world.json')
    if not m and os.path.exists(world):
        with open(world, encoding='utf-8', errors='replace') as fh:
            m = re.search(rf'"zone":\s*{zone}\s*,?\s*\}}\s*,?\s*//\s*(.+)', fh.read())
    return m.group(1).strip().strip('"\'').replace('"', "'") if m else ''


def main(argv=None):
    a = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.INFO if a.verbose else logging.WARNING, format='%(levelname)s %(name)s: %(message)s')

    gatherer_names = [g.strip() for g in a.gatherers.split(',') if g.strip()]
    unknown = set(gatherer_names) - set(GATHERERS)
    if unknown:
        raise SystemExit(f'unknown gatherers: {", ".join(sorted(unknown))}')
    out_dir = a.out or (LSB_OUT if a.allow_lsb else DEFAULT_OUT)
    if a.allow_lsb:
        check_lsb_out(a.repo, out_dir)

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
                unplaced.append(gatherers.Unplaced(m.key, m.gatherer, why, m.entity, m.ref))
        if not placed and not unplaced:
            continue
        doc = output.zone_document(z, len(zone.maps), placed, unplaced, inputs)
        pairs = report.compare_zone(z, zone.doc, doc, selected, a.tolerance, a.pair_radius) if zone.maps else []
        results.append((z, zone_name(a.repo, z), pairs, doc))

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
    for _, _, _, doc in results:
        output.write_zone(out_dir, doc)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'report.md'), 'w', encoding='utf-8') as fh:
        fh.write(text + '\n')
    print(f'wrote {len(results)} zone files and report.md to {out_dir}')
    return 0
