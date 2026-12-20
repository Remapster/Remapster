"""`mapgen findings migrate <map>`: a map's reviews of before 2026-12-19 into its findings.json (tooling plan C.3). Our
own code.

Until then each review's findings were in reviewer.status.json, and again as `fix` notes in the roles' notes files,
under a new id on every repeat (review-<loop>-<review>-<n>); a role answered one with an entry of the same id in its
status file's `findings`. `migrate` plays the reviews back through findings.py, oldest first:

- a review's finding is raised, or continues an earlier one for the same role: the one its text says it repeats, else an
  open one of the same cell and category. When its text says it repeats several, the others are open again too. One the
  next review does not list is `fixed`. The last review's stay open: nobody reviewed their fixes;
- a role's answer becomes a history entry of its finding. It carries no `reply`: none was given then;
- `migrated` in findings.json maps every old id to its F<nnn>;
- the `fix` notes leave the notes files (no person wrote them), the answers leave the status files, and
  reviewer.status.json names the new ids. People's notes and the roles' other findings stay as they are.

The notes files are inputs whose git blobs the status files record. Those records follow the files, so what was up to
date stays so and `mapgen next` says the same as before; each status file's history says it was done.
"""
import os
import re

from . import findings as F
from . import notes as N
from . import review as R

OLD = re.compile(r'review-(\d+)-(\d+)-\d+$')
REPEATS = re.compile(r'\brepeats?\b[^.;:]*', re.I)                 # "This repeats review-1-2-10 and review-1-1-14, ..."
SHORT = ('agent', 'cell', 'severity', 'category')


def _old(x):
    return OLD.match(str(x.get('id', '')))


def is_fix(note):
    return note.get('kind') == 'fix' and note.get('by') == R.ROLE and bool(_old(note))


def due(bundle):
    """Whether the map still has anything of the old form."""
    return any(is_fix(n) for n in N.notes(bundle)) or any(
        _old(f) for lp in R.record(bundle).get('loops', []) for r in lp['rounds'] for f in r['findings'])


def _swap(v, blobs):
    """The document with every recorded blob of a rewritten file replaced by its new one."""
    if isinstance(v, dict):
        return {k: _swap(x, blobs) for k, x in v.items()}
    if isinstance(v, list):
        return [_swap(x, blobs) for x in v]
    return blobs.get(v, v) if isinstance(v, str) else v


def _delta(doc, table, findings):
    """(a review's old findings as a delta, the id each continues or None)."""
    left = {f['id']: f for f in doc['findings']}
    goes_on, also = [], {}
    for f in findings:
        said = [table.get(x) for m in REPEATS.finditer(f['description'])
                for x in re.findall(r'review-\d+-\d+-\d+', m.group(0))]
        alike = [g['id'] for g in doc['findings'] if g['status'] == 'open'
                 and all(g.get(k) == f[k] for k in ('cell', 'category'))]
        fid = next((x for x in said + alike if x in left and left[x]['agent'] == f['agent']), None)
        left.pop(fid, None)
        goes_on.append(fid)
        also.update({x: f for x in said if x != fid and x in left and left[x]['agent'] == f['agent']})
    also = {x: f for x, f in also.items() if x in left}             # not one another finding goes on from
    for x in also:
        left.pop(x)
    changes = [{'id': fid, 'status': 'open', 'why': 'raised again',
                **{k: f[k] for k in SHORT[1:]}, 'text': f['description']} for fid, f in zip(goes_on, findings) if fid]
    changes += [{'id': x, 'status': 'open', 'why': f'raised again: {f["description"]}'} for x, f in also.items()]
    changes += [{'id': g['id'], 'status': 'fixed', 'why': 'the next review does not list it'} for g in left.values()
                if g['status'] == 'open']
    new = [{**{k: f[k] for k in SHORT}, 'text': f['description']} for fid, f in zip(goes_on, findings) if not fid]
    return {'new': new, 'changes': changes, 'summary': f'{len(findings)} findings listed'}, goes_on


def _replay(bundle, rec, answers):
    """(findings.json's document, {old id: new id}) from the recorded reviews and the roles' answers."""
    doc, table = F.new(bundle.map), {}
    for lp in rec['loops']:
        for rnd in lp['rounds']:
            listed = [{**{k: f[k] for k in SHORT}, 'description': f['description'].strip()} for f in rnd['findings']]
            delta, goes_on = _delta(doc, table, listed)
            n = len(doc['findings'])
            got = F.merge_delta(doc, {**delta, 'reviewed': rnd['reviewed']}, lp['loop'], rnd['round'], at=rnd['at'])
            if got.skipped:
                raise SystemExit(f'{bundle.map}: review {lp["loop"]}-{rnd["round"]}: '
                                 + '; '.join(f'{x["entry"]}: {x["why"]}' for x in got.skipped))
            fresh = iter(doc['findings'][n:])
            table.update({f['id']: fid or next(fresh)['id'] for f, fid in zip(rnd['findings'], goes_on)})
            for role, said in answers.items():
                mine = [{'id': table[a['id']], 'text': a['text']} for a in said if a['id'] in table
                        and [int(x) for x in _old(a).groups()] == [lp['loop'], rnd['round']]]
                F.add_replies(doc, role, mine, lp['loop'], rnd['round'], comments=True)
    doc['migrated'] = table
    return doc, table


def migrate(bundle, by='runner'):
    """Do it. Returns {old id: new id}; {} when there is nothing to do. SystemExit, with nothing written, when the map
    was reviewed under findings.json already, or an old id would be left without a new one."""
    if not due(bundle):
        return {}
    if F.load(bundle)['findings'] or F.load(bundle)['rounds']:
        raise SystemExit(f'{F.path(bundle)}: the map has reviews there already: migrate its older ones by hand')
    from .imgio import atomic_write
    from .sandbox import blob_of
    rec = R.record(bundle)
    status = {r: N.status(bundle, r) for r in N.ROLES if os.path.exists(N.status_path(bundle, r))}
    answers = {r: [f for f in d.get('findings', []) if _old(f)] for r, d in status.items()}
    doc, table = _replay(bundle, rec, answers)
    fixes = [n['id'] for n in N.notes(bundle) if is_fix(n)]
    lost = sorted({x for x in fixes + [a['id'] for v in answers.values() for a in v] if x not in table})
    if lost:
        raise SystemExit(f'{bundle.map}: {", ".join(lost)}: in no review of reviewer.status.json, nothing written')
    bad = F.problems(doc)
    if bad:
        raise SystemExit(f'{bundle.map}: nothing written: ' + '; '.join(bad))

    files, blobs = {}, {}                         # everything is worked out before the first file is written
    for role in N.ROLES:
        p = N.notes_path(bundle, role)
        d = N._read(p)
        if d and any(is_fix(n) for n in d['notes']):
            d['notes'] = [n for n in d['notes'] if not is_fix(n)]
            files[p] = N._text(d)
            with open(p, 'rb') as fh:
                blobs[blob_of(fh.read())] = blob_of(files[p].encode('utf-8'))
    for lp in rec['loops']:
        for rnd in lp['rounds']:
            rnd['findings'] = [{'id': table[f['id']], **{k: f[k] for k in SHORT},
                                'title': F._title({'category': f['category'], 'text': f['description']})}
                               for f in rnd['findings']]
        gone = {f'{r}:{x}' for r in N.ROLES for x in table}
        for where, key in ((lp, 'new_notes'), (lp.get('end', {}), 'seen')):
            if key in where:
                where[key] = [x for x in where[key] if x not in gone]
    for role, d in {**status, R.ROLE: rec}.items():
        if 'findings' in d:
            d['findings'] = [f for f in d['findings'] if not _old(f)]
        new = _swap(d, blobs)
        if new != N.status(bundle, role) or role == R.ROLE:
            new['history'] = new.get('history', []) + [{
                'by': by, 'at': N.today(), 'what': 'the reviews of before 2026-12-19 moved to findings.json; the '
                'recorded blobs of the notes files follow'}]
            files[N.status_path(bundle, role)] = N._text(new)
    F.save(bundle, doc)
    for p, text in files.items():
        atomic_write(p, text)
    return table
