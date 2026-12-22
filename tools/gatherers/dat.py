"""Read the retail client's own data, read-only: file table, entity names, RID boxes, map records.

Everything here is tier `own`: the owner's install read with Remapster's code. Formats are in
docs/icons/entity-rules.yaml (sources.dat_name, sources.dat_rid) and the map-record notes in
docs/ornaments/ornament-rules.yaml (sources.dat_map_record).
"""
import datetime
import json
import os
import re
import struct
from dataclasses import dataclass

# The install folder is a machine setting, never committed: $FFXI_DIR, or "ffxi_dir" in local.settings.json at the
# repository root (git ignores it).
LOCAL_SETTINGS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                              'local.settings.json')


def install_root():
    """The FINAL FANTASY XI install folder from $FFXI_DIR or local.settings.json, or None when neither names one."""
    if os.environ.get('FFXI_DIR'):
        return os.environ['FFXI_DIR']
    if os.path.exists(LOCAL_SETTINGS):
        with open(LOCAL_SETTINGS, encoding='utf-8-sig') as fh:      # PowerShell 5.1 writes a BOM
            return json.load(fh).get('ffxi_dir')
    return None


DEFAULT_ROOT = install_root()
MAP_BANK_BASE = (5312, 53295)  # map image file id = base[flags & 1] + seq
RID_CHUNK = 0x36


@dataclass(frozen=True)
class Entity:
    zone: int
    id: int
    index: int
    name: str


@dataclass(frozen=True)
class RidBox:
    """One RID trigger box. x = east, north, height in client axes (height is negative-up)."""
    zone: int
    id: str
    link: str
    x: float
    height: float
    north: float
    rot_y: float
    size: tuple
    param: int = 0  # record-specific: the sub-area id of an `m` box


@dataclass(frozen=True)
class MapRecord:
    zone: int
    map_id: int
    number: int
    scale: int
    off_x: int
    off_y: int
    file_id: int


def _read(path):
    with open(path, 'rb') as fh:
        return fh.read()


def entity_name_file(zone):
    if zone < 256:
        return 6720 + zone
    if zone < 300:
        return 86235 + zone
    if 1000 <= zone <= 1032:
        return 66911 + zone
    return None


def zone_model_file(zone):
    if zone < 256:
        return 100 + zone
    if zone < 300:
        return 83891 + zone - 256
    return None


def parse_entity_names(zone, data):
    """28-byte name + u32 id per 32-byte record. Record 0 is the "none" placeholder."""
    out = []
    for o in range(32, len(data) - 31, 32):
        name = data[o:o + 28].split(b'\0', 1)[0].decode('latin1')
        eid = struct.unpack_from('<I', data, o + 28)[0]
        out.append(Entity(zone, eid, eid & 0xfff, name))
    return out


def _fourcc(raw):
    return raw.split(b'\0', 1)[0].decode('latin1').strip()


def parse_rid_chunk(zone, body):
    """Boxes of one RID chunk body (after the 16-byte chunk header): a 0x30 header, then 0x40-byte boxes."""
    out = []
    for o in range(0x30, len(body) - 0x3f, 0x40):
        x, h, n = struct.unpack_from('<fff', body, o + 0x10)
        rot_y = struct.unpack_from('<f', body, o + 0x20)[0]
        size = struct.unpack_from('<fff', body, o + 0x28)
        param = struct.unpack_from('<i', body, o + 0x3c)[0]
        out.append(RidBox(zone, _fourcc(body[o + 0x34:o + 0x38]), _fourcc(body[o + 0x38:o + 0x3c]), x, h, n, rot_y, size,
                          param))
    return out


def parse_map_records(dll):
    """The client map table in FFXiMain.dll: 14-byte records, found by the first one (West Ronfaure)."""
    start = None
    for m in re.finditer(re.escape(b'\x64\x00\x00\x01\x00\x01'), dll):
        if struct.unpack_from('<H', dll, m.start() + 8)[0] == 1:
            start = m.start()
            break
    if start is None:
        raise ValueError('map table not found in FFXiMain.dll (client layout changed?)')
    out = []
    o = start
    while o + 14 <= len(dll):
        zone, map_id, number, flags, scale, _group, seq, off_x, off_y = struct.unpack_from('<hBBBBHHhh', dll, o)
        if not (-8 <= zone < 1000 and zone != 0 and 1 <= scale <= 8):
            break
        out.append(MapRecord(zone, map_id, number, scale, off_x, off_y, MAP_BANK_BASE[flags & 1] + seq))
        o += 14
    return out


class Client:
    """The retail install. Resolves file ids through VTABLE/FTABLE and caches what it reads."""

    def __init__(self, root=None):
        root = root or DEFAULT_ROOT
        if not root:
            raise FileNotFoundError('no FFXI install configured: set FFXI_DIR, or "ffxi_dir" in '
                                    f'{LOCAL_SETTINGS} (see tools/mapgen/README.md)')
        if not os.path.exists(os.path.join(root, 'VTABLE.DAT')):
            raise FileNotFoundError(f'no FFXI install at {root} (VTABLE.DAT missing)')
        self.root = root
        self._files = None
        self._names = {}
        self._rid = {}
        self._records = None

    @property
    def tables_date(self):
        """Date of the client's file tables; stands in for the client version in offline runs."""
        ts = os.path.getmtime(os.path.join(self.root, 'VTABLE.DAT'))
        return datetime.date.fromtimestamp(ts).isoformat()

    def file_table(self):
        """file id -> path relative to the install, from VTABLE/FTABLE and ROMn/VTABLEn/FTABLEn."""
        if self._files is None:
            self._files = {}
            for rom in range(1, 10):
                d = 'ROM' if rom == 1 else f'ROM{rom}'
                vt = os.path.join(self.root, 'VTABLE.DAT' if rom == 1 else f'{d}/VTABLE{rom}.DAT')
                ft = os.path.join(self.root, 'FTABLE.DAT' if rom == 1 else f'{d}/FTABLE{rom}.DAT')
                if not os.path.exists(vt):
                    continue
                v, f = _read(vt), _read(ft)
                for fid in range(min(len(v), len(f) // 2)):
                    if v[fid] == rom:
                        val = struct.unpack_from('<H', f, fid * 2)[0]
                        self._files[fid] = f'{d}/{val >> 7}/{val & 0x7f}.DAT'
        return self._files

    def path(self, file_id):
        rel = self.file_table().get(file_id)
        return os.path.join(self.root, rel) if rel else None

    def entities(self, zone):
        if zone not in self._names:
            p = self.path(entity_name_file(zone)) if entity_name_file(zone) is not None else None
            self._names[zone] = parse_entity_names(zone, _read(p)) if p else []
        return self._names[zone]

    def rid_boxes(self, zone):
        """Every box of every RID chunk in the zone model DAT. Walks chunk headers without reading the rest."""
        if zone in self._rid:
            return self._rid[zone]
        boxes = []
        fid = zone_model_file(zone)
        p = self.path(fid) if fid is not None else None
        if p:
            with open(p, 'rb') as fh:
                end = os.fstat(fh.fileno()).st_size
                o = 0
                while o + 16 <= end:
                    fh.seek(o)
                    hdr = fh.read(16)
                    info = struct.unpack_from('<I', hdr, 4)[0]
                    size = (info >> 7 & 0x7ffff) * 16
                    if size < 16:
                        break
                    if info & 0x7f == RID_CHUNK:
                        boxes += parse_rid_chunk(zone, fh.read(size - 16))
                    o += size
        self._rid[zone] = boxes
        return boxes

    def map_records(self):
        """{zone: [MapRecord]} from FFXiMain.dll."""
        if self._records is None:
            self._records = {}
            for r in parse_map_records(_read(os.path.join(self.root, 'FFXiMain.dll'))):
                self._records.setdefault(r.zone, []).append(r)
        return self._records
