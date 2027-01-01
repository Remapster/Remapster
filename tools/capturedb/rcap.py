"""Read remapster-capture/2, the format of remapster_capture 2 (FORMAT.md in Remapster/remapster_capture).

The files come from strangers. Nothing here runs, imports or unpacks to disk anything of theirs, and what does not fit is refused
with a reason.
"""
import datetime
import io
import re
import zipfile
import zlib
from collections import Counter, namedtuple

FORMAT = 'remapster-capture/2'
FIELDS = ('kind', 'zone', 'id', 'name', 'x', 'y', 'z', 'map', 'model', 'time')
MAX_BYTES = 10 << 20           # of a download, and of all that is in a zip
MAX_LINES = 100_000
MAX_LINE = 400
MAX_MEMBERS = 20

NUMBER = r'-?\d{1,5}(\.\d{1,6})?'
SHAPES = {k: re.compile(v, re.A) for k, v in {
    'kind': 'npc|object|monster|mark', 'zone': r'\d{1,3}', 'id': r'\d{1,8}', 'x': NUMBER, 'y': NUMBER, 'z': NUMBER,
    'name': r'([^\\]|\\\\|\\x[89A-F][0-9A-F]){0,200}', 'map': r'\d{0,3}', 'model': r'\d{0,5}',
    'time': r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ'}.items()}

Record = namedtuple('Record', FIELDS)      # `name` as it is in the file, escaped and so safe to print; `map` and `model` can be None


class Refused(ValueError):
    """A whole file that is not taken, and why."""


def plain(name):
    """A name as the client has it. Bytes that are not ASCII become latin1, as dat.py reads them."""
    return re.sub(r'\\(?:\\|x(..))', lambda m: chr(int(m[1], 16)) if m[1] else '\\', name)


def escaped(name):
    return ''.join(c if ' ' <= c <= '~' else f'\\x{ord(c):02X}' for c in name.replace('\\', '\\\\'))


def unpack(data):
    """The text files in an upload: itself, or the .txt files of a zip. Their names are never used as paths."""
    if len(data) > MAX_BYTES:
        raise Refused('too large')
    if not data.startswith(b'PK\x03\x04'):
        return [data]
    out, left = [], MAX_BYTES
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            members = [m for m in z.infolist() if m.filename.lower().endswith('.txt')]
            if len(members) > MAX_MEMBERS:
                raise Refused('too many files in the zip')
            for m in members:
                if m.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):      # the others unpack without a limit
                    raise Refused('a zip of an unusual kind')
                with z.open(m) as fh:
                    out.append(fh.read(left + 1))       # never by the size that the zip claims
                left -= len(out[-1])
                if left < 0:
                    raise Refused('too large when unpacked')
    except (zipfile.BadZipFile, zlib.error, EOFError, OSError, RuntimeError, NotImplementedError, UnicodeError) as e:
        raise Refused('a damaged or locked zip') from e
    if not out:
        raise Refused('no .txt in the zip')
    return out


def parse(data):
    """(records, Counter of what was left out and why) of one text file."""
    lines = data.split(b'\n')
    if lines[0].rstrip(b'\r') != f'# format: {FORMAT}'.encode():
        raise Refused(f'does not begin with the format {FORMAT}')
    if len(lines) > MAX_LINES:
        raise Refused('too many lines')
    out, left_out, closed = [], Counter(), False
    for raw in lines:
        raw = raw.rstrip(b'\r')
        if not raw:
            continue
        closed = raw == b'# end of file'
        if raw.startswith(b'#'):
            if raw.startswith(b'# format:') and raw != f'# format: {FORMAT}'.encode():
                raise Refused('two formats in one file')
            if raw.startswith(b'# fields:') and raw != f'# fields: {", ".join(FIELDS)}'.encode():
                raise Refused('other fields than the format has')
            continue
        r = record(raw)
        if isinstance(r, str):
            left_out[r] += 1
        else:
            out.append(r)
    if not closed:
        left_out['the end of the file is missing'] += 1
    return out, left_out


def record(raw):
    """One line as a Record, or why it is none."""
    if len(raw) > MAX_LINE:
        return 'line too long'
    if any(b != 9 and not 32 <= b <= 126 for b in raw):
        return 'line with bytes that are not text'
    f = raw.decode('ascii').split('\t')
    if len(f) != len(FIELDS):
        return 'damaged line'
    r = Record(*f)
    for k, v in zip(FIELDS, r):
        if not SHAPES[k].fullmatch(v):
            return f'bad {k}'
    try:
        datetime.datetime.strptime(r.time, '%Y-%m-%dT%H:%M:%SZ')
    except ValueError:
        return 'bad time'
    zone, i = int(r.zone), int(r.id)
    if (i != 0) if r.kind == 'mark' else (i >> 12 != 0x1000 | zone):
        return 'id of another zone'
    return r._replace(zone=zone, id=i, x=float(r.x), y=float(r.y), z=float(r.z), map=int(r.map) if r.map else None,
                      model=int(r.model) if r.model else None)


def line(r):
    """A Record as a line of the format."""
    return '\t'.join('' if v is None else f'{v:.3f}' if isinstance(v, float) else str(v) for v in r)
