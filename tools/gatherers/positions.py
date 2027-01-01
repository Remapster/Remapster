"""Position sources for named entities, tried in the owner's policy order.

    1. live_capture  own         capture files written in game (formats: tools/gatherers/README.md)
    2. (client data) own         the RID chunk; zone lines read it directly (gatherers.zonelines)
    3. lsb_npc_at    fallback_2  LandSandBoat npcs.yaml `at`, only with --allow-lsb and a local checkout

All positions use Windower axes: x = east, y = north, z = height (raw client value, negative-up).
"""
import glob
import json
import logging
import os
import re
from collections import defaultdict
from dataclasses import dataclass

import yaml

from tools.capturedb import rcap

log = logging.getLogger(__name__)

CAPTURE_FORMAT = 'remapster-capture/1'
CAPTURE_FIELDS = ('zone', 'id', 'index', 'name', 'x', 'y', 'z', 'map_id', 'model', 'spawn_type', 'captured_at')


@dataclass(frozen=True)
class Position:
    x: float
    y: float
    z: float
    tier: str
    source: str
    ref: str
    map_id: int = None  # the client map id, when the source knows it


class LiveCaptures:
    """Capture files: .json is {"format": "remapster-capture/1", "client_version": ..., "entities": [...]}, .txt is
    remapster-capture/2, as players record it and as tools/capturedb exports what several of them agree on.

    The newest capture of an entity (by captured_at) wins. Captures join the DAT entity by id, exactly.
    """
    name, tier = 'live_capture', 'own'

    def __init__(self, paths):
        self.by_id = {}
        self.files = []
        for path in paths:
            files = sorted(f for f in glob.glob(os.path.join(path, '*')) if f.endswith(('.json', '.txt'))) if os.path.isdir(path) else [path]
            for f in files:
                self._load(f)

    def _load(self, path):
        doc = self._version_2(path) if path.endswith('.txt') else self._version_1(path)
        self.files.append(path)
        for e in doc['entities']:
            key = (e['zone'], e['id'])
            old = self.by_id.get(key)
            if old is None or e['captured_at'] > old[0]['captured_at']:
                self.by_id[key] = (e, doc.get('client_version'), os.path.basename(path))
        log.info('live capture %s: %d entities', path, len(doc['entities']))

    @staticmethod
    def _version_2(path):
        """The NPCs and objects of a format 2 file, with the field names of format 1."""
        with open(path, 'rb') as fh:
            records, left_out = rcap.parse(fh.read())
        if left_out:
            log.warning('capture %s: %s', path, ', '.join(f'{n} x {why}' for why, n in left_out.items()))
        return {'entities': [{'zone': r.zone, 'id': r.id, 'name': rcap.plain(r.name), 'x': r.x, 'y': r.y, 'z': r.z,
                              'map_id': r.map, 'captured_at': r.time} for r in records if r.kind in ('npc', 'object')]}

    @staticmethod
    def _version_1(path):
        with open(path, encoding='utf-8') as fh:
            doc = json.load(fh)
        if doc.get('format') != CAPTURE_FORMAT:
            raise ValueError(f'{path}: format {doc.get("format")!r}, expected {CAPTURE_FORMAT!r}')
        for i, e in enumerate(doc['entities']):
            missing = [k for k in CAPTURE_FIELDS if k not in e]
            if missing:
                raise ValueError(f'{path}: entities[{i}] lacks {", ".join(missing)}')
        return doc

    def lookup(self, entity, matcher, dat_same_name=()):
        hit = self.by_id.get((entity.zone, entity.id))
        if not hit:
            return None
        e, client, fname = hit
        if e['name'] != entity.name:
            log.warning('capture %s: zone %d id %d is %r, DAT says %r', fname, entity.zone, entity.id, e['name'], entity.name)
        return Position(e['x'], e['y'], e['z'], self.tier, self.name,
                        f'{fname} {e["captured_at"]}' + (f' client {client}' if client else ''), e.get('map_id'))


class LsbNpcs:
    """LandSandBoat data/zones/<zone>/npcs.yaml in a checkout the user supplies. Build time only.

    Joined to the DAT by name within the zone. When both sides hold the same number of entities with that
    name, they pair by rank of id; otherwise only an exact id match counts.
    """
    name, tier = 'lsb_npc_at', 'fallback_2'

    def __init__(self, root):
        zones_dir = os.path.join(root, 'data', 'zones')
        if not os.path.isdir(zones_dir):
            raise FileNotFoundError(f'{root} is not a LandSandBoat checkout (no data/zones)')
        self.root = root
        self.commit = _git_head(root)
        self.files = {}
        for f in glob.glob(os.path.join(zones_dir, '*', 'npcs.yaml')):
            with open(f, encoding='utf-8') as fh:
                m = re.search(r'^  (\d{8})\s*:', fh.read(1 << 16), re.M)
            if m:
                self.files[int(m.group(1)) >> 12 & 0xfff] = f
        self._zones = {}

    def _zone(self, zone):
        if zone not in self._zones:
            by_name = defaultdict(list)
            f = self.files.get(zone)
            if f:
                with open(f, encoding='utf-8') as fh:
                    doc = yaml.load(fh, Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader)) or {}
                for eid, npc in (doc.get('npcs') or doc).items():
                    if isinstance(npc, dict):
                        by_name[npc.get('display_name', npc.get('name'))].append((int(eid), npc))
            self._zones[zone] = by_name
        return self._zones[zone]

    def lookup(self, entity, matcher, dat_same_name=()):
        cands = sorted(self._zone(entity.zone).get(entity.name, ()), key=lambda c: c[0])
        same = sorted(e.id for e in dat_same_name) or [entity.id]
        if len(cands) == len(same):  # LSB ids drift (Yahse waypoints lag by 2): pair by rank, not by id
            pick = cands[same.index(entity.id)]
        else:
            pick = next((c for c in cands if c[0] == entity.id), None)
        if pick is None:
            return None
        eid, npc = pick
        if not _lsb_filters_pass(npc, (matcher.lsb or {}) if matcher else {}) or not npc.get('at'):
            return None
        x, height, north = npc['at'][:3]
        return Position(x, north, height, self.tier, self.name, f'LSB {self.commit} npc {eid}')


def _lsb_filters_pass(npc, f):
    if 'script' in f and npc.get('script') != f['script']:
        return False
    if 'model' in f and ((npc.get('render') or {}).get('look') or {}).get('model') not in f['model']:
        return False
    if 'status' in f and npc.get('status') not in f['status']:
        return False
    return True


def _git_head(root):
    """Short commit of a checkout, read from .git without running git."""
    def read(*parts):
        with open(os.path.join(root, '.git', *parts)) as fh:
            return fh.read().strip()
    try:
        ref = read('HEAD')
        if not ref.startswith('ref: '):
            return ref[:8]
        name = ref[5:]
        if os.path.exists(os.path.join(root, '.git', *name.split('/'))):
            return read(*name.split('/'))[:8]
        packed = dict(reversed(line.split(' ', 1)) for line in read('packed-refs').splitlines() if ' ' in line)
        return packed.get(name, 'unknown')[:8]
    except OSError:
        return 'unknown'


class PositionLayer:
    """Ask each source in order; the first answer wins."""

    def __init__(self, sources):
        self.sources = list(sources)

    @property
    def miss_reason(self):
        return 'no position from ' + ', '.join(s.name for s in self.sources)

    @property
    def tiers(self):
        return sorted({s.tier for s in self.sources})

    def lookup(self, entity, matcher, dat_same_name=()):
        for s in self.sources:
            p = s.lookup(entity, matcher, dat_same_name)
            if p:
                return p
        return None
