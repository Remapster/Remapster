"""`new-terms`: the committed files of zones/ and this computer's cache with the terms of 2026-12-22 (the skill
remapster-terminology). Our own code.

    python -m tools.mapgen new-terms [--go]

Without --go it only says what it would do. In zones/<zone>/ and zones/<zone>/<id>/:
- <role>.notes.json becomes <role>.feedback.json, its `notes` are `remarks`. Two words of the file change, nothing in a
  remark does;
- notes/<role>.md becomes reports/<role>.md, not a byte of it changed;
- trim.json: `layers` is `trims`;
- findings.json, review.json and reviewer.status.json: rounds count from 0, `med` is `medium`, a finding's `agent` is its
  `role`, `new_notes`, `late_notes` and `notes` are `new_remarks`, `late_remarks` and `remarks`;
- <role>.status.json: a handoff for the `owner` is for the `editor`.
The status files record the git blobs of the files a role read and made, so that `mapgen stale` knows whether one changed.
Where such a file is only written in the new terms, its record is too: the old blob is looked up in git, converted as the
file was, and its new blob written. A blob git does not have stays, and the role is stale as it was.

In the work root's cache, made/extract.json (made.py) records the trim in the same way: else the next command would replay
every map's trim again. Run folders and archives stay as they are; mg reads their old rounds (session._from_r0).

Each file is checked before it is written: every text in it is there again, but for the words above (`_same_words`).
A file in the new terms is left alone, so it can be run again.
"""
import argparse
import collections
import contextlib
import copy
import glob
import json
import os
import re
import subprocess

from . import osys
from .bundle import ZONES_DIR, atomic_write, json_text, work_root
from .sandbox import blob_of

SHA = re.compile(r'[0-9a-f]{40}$')
WORDS = {'med': 'medium', 'owner': 'editor', 'remapster-notes/1': 'remapster-feedback/1', 'remapster-trim/1': 'remapster-trim/2',
         'remapster-findings/1': 'remapster-findings/2', 'remapster-status/1': 'remapster-status/2'}


def _swap(text, *pairs):
    """The text with each (pattern, new) put in, which must be there exactly once."""
    for pat, new in pairs:
        text, n = re.subn(pat, new, text, flags=re.M)
        if n != 1:
            raise SystemExit(f'{pat} is there {n} times, not once')
    return text


def trim(text):
    if json.loads(text).get('format') != 'remapster-trim/1':
        return text
    return _swap(text, (r'"remapster-trim/1"', '"remapster-trim/2"'), (r'"layers":', '"trims":'))


def feedback(text):
    if json.loads(text).get('format') != 'remapster-notes/1':
        return text
    new = _swap(text, (r'"remapster-notes/1"', '"remapster-feedback/1"'), (r'^( ?)"notes":', r'\1"remarks":'))
    if json.loads(new)['remarks'] != json.loads(text)['notes']:
        raise SystemExit('a remark changed')
    return new


def _name(rel):
    return re.sub(r'\.notes\.json$', '.feedback.json', rel)


class Blobs:
    """The blob of a file in the new terms by its old one, from git."""
    def __init__(self, repo):
        self.repo, self.had = repo, {}

    def new(self, rel, blob):
        how = trim if rel == 'trim.json' else feedback if rel.endswith('.notes.json') else None
        if not how or not isinstance(blob, str):
            return blob
        if blob not in self.had:
            p = subprocess.run(['git', '-C', self.repo, 'cat-file', 'blob', blob], capture_output=True)
            self.had[blob] = None if p.returncode else blob_of(how(p.stdout.decode('utf-8')).encode('utf-8'))
        return self.had[blob] or blob

    def record(self, doc):
        """A recorded {path: blob}."""
        return {_name(k): self.new(k, v) for k, v in doc.items()}


def _less(doc, *keys):
    for k in keys:
        if isinstance(doc.get(k), int):
            doc[k] -= 1


def _rename(doc, **keys):
    """The dict with these keys renamed, in their places."""
    items = [(keys.get(k, k), v) for k, v in doc.items()]
    doc.clear()
    doc.update(items)


def _finding(f):
    f['severity'] = WORDS.get(f['severity'], f['severity'])
    _rename(f, agent='role')


def findings(doc):
    for r in doc['rounds']:
        _less(r, 'round')
        _rename(r, notes='remarks')
    for f in doc['findings']:
        _finding(f)
        _less(f, 'raised')
        for h in f['history']:
            _less(h, 'round')
            if 'zone' in h:
                h['zone'][1] -= 1
            if 'severity' in h:
                h['severity'] = WORDS.get(h['severity'], h['severity'])
            if 'severity' in h.get('set', {}):
                h['set']['severity'] = [WORDS.get(x, x) for x in h['set']['severity']]
            _rename(h.get('set', {}), agent='role')
    doc['format'] = WORDS[doc['format']]


def status(doc, blobs):
    for x in doc.get('approvals', []) + doc.get('pending', []) + doc.get('history', []):
        for k in ('inputs', 'outputs'):
            if k in x:
                x[k] = blobs.record(x[k])
    for h in doc.get('handoff', []):
        if 'for' in h:
            h['for'] = [WORDS['owner'] if x == 'owner' else x for x in h['for']]
    for loop in doc.get('loops', []):
        _rename(loop, new_notes='new_remarks')
        if 'zone' in loop:
            loop['zone'][1] -= 1
        for r in loop['rounds']:
            _less(r, 'round')
            _rename(r, notes='remarks', late_notes='late_remarks')
            for f in r['findings']:
                _finding(f)
        if 'end' in loop:
            _rename(loop['end'], notes='remarks')
            loop['end']['inputs'] = {r: blobs.record(x) for r, x in loop['end'].get('inputs', {}).items()}
    doc['format'] = WORDS[doc['format']]


def _texts(doc):
    """Every text in the document, but the keys, with how often it is there."""
    out, todo = collections.Counter(), [doc]
    while todo:
        x = todo.pop()
        if isinstance(x, dict):
            todo += x.values()
        elif isinstance(x, list):
            todo += x
        elif isinstance(x, str):
            out[x] += 1
    return out


def _same_words(old, new):
    """The texts of the old document that the new one lacks, but for WORDS and the blobs: none, or something was lost."""
    lost, more = _texts(old), _texts(new)
    lost, more = lost - more, more - lost
    for a, b in WORDS.items():
        n = min(lost[a], more[b])
        lost[a], more[b] = lost[a] - n, more[b] - n
    return sorted(x for x in +lost + +more if not SHA.match(x))


def zones(repo='.', go=False):
    """[lines] on the files of zones/ in the old terms; with `go` they are converted."""
    blobs, out, count = Blobs(repo), [], collections.Counter()
    top = os.path.join(repo, ZONES_DIR)

    def write(path, to, old, new, said):
        lost = _same_words(json.loads(old), json.loads(new))
        if lost:
            raise SystemExit(f'{path}: not converted, these texts would change: {lost[:3]}')
        out.append(f'{os.path.relpath(path, repo).replace(os.sep, "/")}: {said}')
        count[os.path.basename(to).split('.', 1)[-1] if to.endswith('back.json') else os.path.basename(to)] += 1
        if go:
            with open(path, 'rb') as fh:
                crlf = b'\r\n' in fh.read()
            atomic_write(to, new.replace('\n', '\r\n') if crlf else new)
            if to != path:
                osys.remove(path)

    def files(name):
        return sorted(glob.glob(os.path.join(top, '*', name)) + glob.glob(os.path.join(top, '*', '*', name)))

    def read(path):
        with open(path, encoding='utf-8') as fh:
            return fh.read()
    for path in files('*.notes.json'):
        old = read(path)
        new = feedback(old)
        n = len(json.loads(new)['remarks'])
        write(path, _name(path), old, new, f'now {os.path.basename(_name(path))}, {n} remark{"s" * (n != 1)}, each as it was')
        count['remarks'] += n
    for path in files('trim.json'):
        old = read(path)
        if trim(old) != old:
            write(path, path, old, trim(old), 'its trims: ' + ', '.join(x['name'] for x in json.loads(old)['layers']))
    for name, how in (('findings.json', findings), ('review.json', findings), ('*.status.json', lambda d: status(d, blobs))):
        for path in files(name):
            old = read(path)
            doc = json.loads(old)
            if doc.get('format') not in WORDS:
                continue
            new = copy.deepcopy(doc)
            how(new)
            text = json.dumps(new, indent=1, ensure_ascii=False) + '\n'
            write(path, path, old, text, f'{len(doc["findings"])} findings, {len(doc["rounds"])} reviews from r0'
                  if 'findings' in doc else 'its records name the files as they are now')
    for path in files('notes'):
        if os.path.isdir(path):
            to = os.path.join(os.path.dirname(path), 'reports')
            out.append(f'{os.path.relpath(path, repo).replace(os.sep, "/")}/: now reports/, {len(os.listdir(path))} reports')
            count['reports'] += len(os.listdir(path))
            if go:
                osys.rename(path, to)
    gone = sum(x is None for x in blobs.had.values())
    if out:
        out.append(f'zones/: {", ".join(f"{n} {k}" for k, n in sorted(count.items()))}'
                   + (f'; {gone} recorded blobs are not in git and stay as they are' if gone else ''))
    return out


def cache(repo='.', go=False):
    """[lines] on the records of this computer's cache that name a trim.json in the old terms."""
    blobs, out = Blobs(repo), []
    for path in sorted(glob.glob(os.path.join(glob.escape(work_root(repo)), 'cache', '*', '*', 'made', 'extract.json'))):
        with contextlib.suppress(OSError, ValueError):
            with open(path, encoding='utf-8') as fh:
                doc = json.load(fh)
            new = {**doc, 'inputs': blobs.record(doc.get('inputs', {}))}
            if new != doc:
                out.append(f'{path}: the trim it was made from')
                if go:
                    atomic_write(path, json_text(new))
    return out


def main(argv=None):
    p = argparse.ArgumentParser(prog='mg new-terms', description='Write zones/ and this computer\'s cache in the terms of '
                                '2026-12-22 (the skill remapster-terminology): once on each computer.')
    p.add_argument('--go', action='store_true', help='do it (default: say what would change)')
    a = p.parse_args(argv)
    lines = zones(go=a.go) + cache(go=a.go)
    print('\n'.join(lines) or 'nothing is in the old terms')
    if lines and not a.go:
        print('nothing changed yet: `mg new-terms --go` does it')
    return 0
