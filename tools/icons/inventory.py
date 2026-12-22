#!/usr/bin/env python3
"""Inventory every Remapster marker icon.

Reads the addon's metadata/markers (incl. transitions/), img/markers (incl. big/, transitions/)
and metadata/zones/*.json, and prints one JSON object per icon key with its image,
label, layer, entity names, usage counts and mismatches.

Usage (from the repo root): python3 -I tools/icons/inventory.py > inventory.json
"""
import collections
import glob
import json
import os
import re
import sys

MARKERS = 'addons/remapster/metadata/markers'
ICONS = 'addons/remapster/img/markers'


def load(path):
    """Remapster JSON allows // comments and trailing commas."""
    text = open(path, encoding='utf-8', errors='replace').read()
    text = re.sub(r'//[^\n]*', '', text)
    text = re.sub(r',(\s*[}\]])', r'\1', text)
    return json.loads(text)


def key_of(path):
    return os.path.splitext(os.path.basename(path))[0]


def main(root='.'):
    os.chdir(root)
    meta = {}
    for p in sorted(glob.glob(f'{MARKERS}/*.json') + glob.glob(f'{MARKERS}/transitions/*.json')):
        meta[key_of(p)] = (p, load(p))

    images = {}
    for p in sorted(glob.glob(f'{ICONS}/*.png') + glob.glob(f'{ICONS}/transitions/*.png')):
        images[os.path.basename(p)] = p
    big = {os.path.basename(p): p for p in glob.glob(f'{ICONS}/big/*.png')}

    uses = collections.Counter()
    zones = collections.defaultdict(set)
    instance_layers = collections.defaultdict(set)
    for p in glob.glob('addons/remapster/metadata/zones/*.json'):
        zone = key_of(p)
        if not zone.isdigit():
            continue
        zone = int(zone)
        for m in load(p).get('maps', []):
            for inst in m.get('markers') or []:
                k = inst.get('marker')
                uses[k] += 1
                zones[k].add(zone)
                if 'layer' in inst:
                    instance_layers[k].add(inst['layer'])

    auto_collect = {e['marker']: e['names'] for e in load('addons/remapster/metadata/debug/auto_collect.json')}
    auto_data = collections.Counter()
    for zone_maps in load('addons/remapster/metadata/debug/auto_data.json').values():
        for entries in zone_maps.values():
            for e in entries:
                auto_data[e['marker']] += 1

    used_images = set()
    out = []
    for k in sorted(set(meta) | set(uses)):
        path, d = meta.get(k, (None, {}))
        img = d.get('img')
        if img:
            used_images.add(img)
        problems = []
        if not path:
            problems.append('referenced in zones but no metadata')
        elif not img:
            problems.append('metadata has no img')
        elif img not in images:
            problems.append('img file missing: ' + img)
        out.append({
            'key': k,
            'metadata': path,
            'img': img,
            'img_path': images.get(img),
            'big_img': big.get(k + '.png'),
            'label': d.get('tooltip') or d.get('transition'),
            'layer': d.get('layer'),
            'instance_layers': sorted(instance_layers[k]),
            'entity_names': (d.get('entity') or {}).get('names'),
            'auto_collect_names': auto_collect.get(k),
            'auto_data_points': auto_data[k],
            'uses': uses[k],
            'zones': sorted(zones[k]),
            'problems': problems,
        })
    orphans = sorted(set(images) - used_images)
    json.dump({'icons': out, 'orphan_images': orphans, 'big_images': sorted(big)}, sys.stdout, indent=1)


if __name__ == '__main__':
    main(*sys.argv[1:])
