"""The zone review (SPEC.md section 33): once a zone's maps are finished, one role looks at all of them together: stairs and
exits that do not line up, names and label styles that differ, floor missing from every map or drawn on two. Our own code.

Its findings go to zones/<zone>/review.json, a findings file (findings.py) with a `map` on each finding. While one of medium
severity or worse is open for a role, a round of fixes runs: every map with an open one goes back, for a loop of one round of
fixes and one review (review.open_for_zone), the findings copied into the map's findings.json (`zone_finding`: the id in
review.json). A low one starts no round. It goes along with one that runs, also to a map that has nothing worse, and only
once (Akaden, 2026-12-22): the `zone` in the history of the map's copy says when it went. Still open, it is for the report.
Then the zone reviewer looks again, at most ROUNDS times. Nothing here holds up the zone's pull request.

A round in review.json also has `reviewed` ({map: blob of its map.svg}), and once it is decided on either `sent`
({map: its review loop}) or `end` (why no other round follows).
"""
import json
import os
import re
import shutil
import time

from . import advance as A
from . import artifacts as AF
from . import findings as F
from . import history as H
from . import layout as LY
from . import review as R
from . import run as U
from . import sandbox as S
from . import osys, zonecut, zonefile
from . import sandgit as SG
from . import session as SN
from .imgio import atomic_write, json_text

ROLE = S.ZONE_REVIEWER
ROUNDS = 8                                  # reviews of the zone in one loop (Akaden, 2026-12-21)
REFUSED = 3                                 # times in a row a review that cannot be read goes back to its session
NOTHING = 'no open medium+'
COLOURS = [(214, 69, 65), (52, 120, 200), (60, 160, 80), (230, 150, 30), (140, 80, 190), (30, 165, 165), (200, 80, 150),
           (120, 120, 40)]


class Refused(Exception):
    """The review cannot be taken; the message is for its reviewer."""


# ---- what comes next ----------------------------------------------------------------------------------------------------

def blobs(maps):
    return {b.map: S.git_blob(os.path.join(b.zone, 'map.svg')) for b in maps}


def to_send(doc, maps):
    """{map: its findings to fix} for the round of fixes after the last review: what is open for a role, a low one only the
    first time. Nothing when none is of medium severity or worse."""
    ours = {b.map: [f for f in doc['findings'] if f['map'] == b.map and f['status'] == 'open' and f['role'] in R.AGENTS]
            for b in maps}
    if not any(f['severity'] in F.MEDPLUS for found in ours.values() for f in found):
        return {}
    at, out = [doc['rounds'][-1][k] for k in ('loop', 'round')], {}
    for b in maps:
        copies = {g['zone_finding']: g for g in F.load(b)['findings'] if 'zone_finding' in g}
        found = [f for f in ours[b.map] if f['severity'] in F.MEDPLUS or f['id'] not in copies
                 or not F.had_its_turn({**copies[f['id']], 'severity': f['severity']}, at)]
        if found:
            out[b.map] = found
    return out


def next_step(doc, maps):
    """(what, why): `review` with (loop, round), `send`, `end` with the reason, or `done`. `maps`: the finished ones."""
    last = doc['rounds'][-1] if doc['rounds'] else None
    if last and not last.get('end'):
        if 'sent' in last:
            if any(b.map in last['sent'] for b in maps):
                return 'review', (last['loop'], last['round'] + 1)
            return 'end', 'no map that was sent back has finished'
        if to_send(doc, maps):
            if last['round'] + 1 >= ROUNDS:
                return 'end', f'{ROUNDS} zone reviews'
            return 'send', None
        if F.skipped_medplus(doc) and last.get('sends', 1) < 2:         # a finding may have been lost on the way in
            return 'review', (last['loop'], last['round'])
        return 'end', NOTHING
    if len(maps) < 2:
        return 'done', 'fewer than two maps are finished'
    if last and all(last['reviewed'].get(m) == x for m, x in blobs(maps).items()):
        return 'done', last['end']
    return 'review', ((last['loop'] + 1 if last else 1), 0)


# ---- its sandbox --------------------------------------------------------------------------------------------------------

def _copy_of(b, fid):
    """(the map's findings, its copy of the zone's finding or None)."""
    doc = F.load(b)
    return doc, next((f for f in doc['findings'] if f.get('zone_finding') == fid), None)


def _for_reviewer(doc, maps):
    """review.json as the zone reviewer gets it: with what the map's roles, its reviewer and people said on each finding."""
    doc, by = F.for_agents(doc), {b.map: b for b in maps}
    for f in doc['findings']:
        got = _copy_of(by[f['map']], f['id'])[1] if f['map'] in by else None
        said = [{k: v for k, v in h.items() if k not in ('loop', 'round')} for h in (got or {}).get('history', [])
                if h['by'] != ROLE]
        if said:
            f['on_the_map'] = said
    return doc


def _world(frame):
    """How a place in the game (x east, z north, in yalms) becomes px of the map: px = a * place + b."""
    from .frame import project
    (x0, y0), (x1, y1) = project(frame, 0.0, 0.0), project(frame, 1.0, 1.0)
    return {k: [round(float(b - a) * LY.PX, 6), round(float(a) * LY.PX, 3)] for k, a, b in (('x', x0, x1), ('y', y0, y1))}


def picture(maps, size=2048):
    """The walkable floor of the maps in one picture, each in its colour, where they lie in the zone."""
    from PIL import Image, ImageDraw, ImageFont

    from .bundle import polygons
    rings = []
    for i, b in enumerate(maps):
        w = _world(b.frame())
        place = lambda u, v: ((u * LY.PX - w['x'][1]) / w['x'][0], (v * LY.PX - w['y'][1]) / w['y'][0])
        for f in b.read_features('geometry', 'walkable.geojson'):
            if f['properties'].get('kind') not in S.WALK_KINDS or not f.get('geometry'):
                continue
            rings += [(i, [place(*p[:2]) for p in poly.exterior.coords],
                       [[place(*p[:2]) for p in r.coords] for r in poly.interiors]) for poly in polygons(f['geometry'])]
    if not rings:
        return Image.new('RGB', (size, size), (255, 255, 255))
    xs, zs = zip(*(p for _, ext, _ in rings for p in ext))
    west, north = min(xs), max(zs)
    k = (size - 80) / max(max(xs) - west, north - min(zs), 1e-6)
    top, font = 60 + 44 * len(maps), ImageFont.load_default(36)              # the names, over the picture
    at = lambda ring: [(40 + (x - west) * k, top + (north - z) * k) for x, z in ring]
    img = Image.new('RGB', (size, round(top + (north - min(zs)) * k) + 40), (255, 255, 255))
    for i, b in enumerate(maps):
        mask = Image.new('L', img.size, 0)
        dr = ImageDraw.Draw(mask)
        for j, ext, holes in rings:
            if j == i:
                dr.polygon(at(ext), fill=120)
                for h in holes:
                    dr.polygon(at(h), fill=0)
        img.paste(COLOURS[i % len(COLOURS)], (0, 0), mask)
        dr = ImageDraw.Draw(img)
        for j, ext, _ in rings:
            if j == i:
                dr.line(at(ext), fill=COLOURS[i % len(COLOURS)], width=2)
        dr.text((40, 30 + 44 * i), b.map, fill=COLOURS[i % len(COLOURS)], font=font)
    return img


def _fill(z, maps, left, at, folder, repo):
    """Every file mg places in the sandbox. Returns {rel: its pinned source or None}."""
    placed = {}

    def put(rel, src=None, text=None, pin=None):
        p = os.path.join(folder, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        shutil.copyfile(src, p) if src else atomic_write(p, text)
        placed[rel] = pin
    from .brief import doors_section
    from .extract import WALLS
    skills = lambda role: os.path.join(repo, S.SKILLS, f'remapster-{role}')
    for n in sorted(os.listdir(skills(ROLE))):
        put(f'skill/{n}', os.path.join(skills(ROLE), n), pin=f'{S.SKILLS}/remapster-{ROLE}/{n}')
    for r in S.ORDER:
        put(f'guides/{r}/SKILL.md', os.path.join(skills(r), 'SKILL.md'), pin=f'{S.SKILLS}/remapster-{r}/SKILL.md')
    put(S.TERMS[0], os.path.join(repo, S.TERMS[1]), pin=S.TERMS[1])
    for rel, src in zonefile.guides([zonefile.frame_style(b.frame()) for b in maps]):       # of each type the zone has
        put(rel, os.path.join(repo, src), pin=src)
    with open(os.path.join(repo, S.TOKENS_CSS), encoding='utf-8') as fh:
        css = LY.px_css(fh.read())
    names, listed = {m['id']: m.get('name') for m in (z.doc or {}).get('maps', [])}, []
    for b in maps:
        mid = b.map.split('/')[1]
        here = f'maps/{mid}'
        put(f'{here}/ximap.py', os.path.join(repo, dict(S.COMMON_DOCS)['ximap.py']))
        put(f'{here}/style/tokens.css', text=css)
        frame = b.frame()
        listed.append({'map': b.map, 'folder': here, 'name': names.get(int(mid)), 'world_to_px': _world(frame)})
        frame['params'] = {k: v for k, v in frame['params'].items() if k not in S.CHECK_PARAMS}
        put(f'{here}/frame.json', text=json_text(S._px_frame(frame)))
        put(f'{here}/map.svg', text=S.without_hand_work(os.path.join(b.zone, 'map.svg'))[0])
        put(f'{here}/exits.json', text=json_text(S._px_exits(S.exits_doc(b, repo), b.frame(), repo)))
        for n in (*S.REVIEWED, *S.REVIEW_NOTES):
            if os.path.exists(os.path.join(b.zone, n)):
                with open(os.path.join(b.zone, n), encoding='utf-8') as fh:
                    put(f'{here}/{n}', text=S._px_text(n, fh.read(), css, repo))
        if b.exists('geometry', 'features.geojson'):
            doors = doors_section(b.read_features('geometry', 'features.geojson'))
            if doors:                             # as in the brief of the map's roles
                put(f'{here}/doors.md', text='\n'.join([f'# Map {b.map}', *doors]) + '\n')
        if os.path.exists(os.path.join(b.zone, S.WALKABLE)):
            with open(os.path.join(b.zone, S.WALKABLE), encoding='utf-8') as fh:
                put(f'{here}/{S.WALKABLE}', text=json_text(S.walkable_doc(json.load(fh))))
        for name in (S.STOPS, S.REACHABLE):
            if os.path.exists(os.path.join(b.zone, name)):
                with open(os.path.join(b.zone, name), encoding='utf-8') as fh:
                    put(f'{here}/{name}', text=json_text(LY.px_geojson(json.load(fh))))
        names_in = lambda d: sorted(os.listdir(d)) if os.path.isdir(d) else []
        layers = [n for n in names_in(b.extract) if n.startswith(S.IMAGES) or n == WALLS]     # as its own reviewer's
        for n in layers:
            put(f'{here}/{n}', os.path.join(b.extract, n))
        for n in names_in(b.cache):               # not here for a map another computer drew: `mapgen setup` makes them
            if n.startswith('gamemap.') or not layers and n.startswith('texturemap.'):
                put(f'{here}/{n}', os.path.join(b.cache, n))
        own = ''.join(f'- - {rel.removeprefix(here + "/")}\n' for rel in placed if rel.startswith(here + '/'))
        put(f'{here}/MANIFEST.txt', text=own)     # for its xi: what mg placed, and what the reviewer wrote
    met = zonecut.passages(z.cache)                           # where the maps meet, in the game's coordinates
    if met:
        put('passages.json', text=zonecut.passages_text(met))
    picture(maps).save(os.path.join(folder, 'zone.webp'), lossless=True)
    placed['zone.webp'] = None
    doc = F.load(z)
    put(S.FINDINGS, text=F.text(_for_reviewer(doc, maps)))
    told = H.for_role(z, ROLE, SN.load(z).get('started'))
    if told:
        put(H.PLACED, text=told)
    before = doc['rounds'][-1].get('reviewed', {}) if doc['rounds'] else {}
    put(R.ROUND, text=json_text({'zone': z.map, 'loop': at[0], 'review': at[1], 'of': ROUNDS, 'maps': listed,
                                 'not_finished': left, 'reviewed': blobs(maps),
                                 'changed': [m for m, x in blobs(maps).items() if m in before and before[m] != x],
                                 'new': [b.map for b in maps if b.map not in before]}))
    for name in ('mg', 'mgpy', *(('mg.cmd', 'mgpy.cmd') if osys.WINDOWS else ())):
        put(name, text=S.wrapper_text(name.removesuffix('.cmd'), os.path.abspath(folder), os.path.abspath(repo), cmd=name.endswith('.cmd')))
    # `xi crop 9 3 ...` with the ximap.py of map 3; its sessions run it in Git Bash on Windows
    q = "'" + os.path.abspath(folder).replace(os.sep, '/').replace("'", "'\\''") + "'"
    put('xi', text='#!/bin/sh\n# this sandbox\'s ximap, from any folder (mapgen)\n'
        f'case "$2" in */*) m="${{2#*/}}";; *) m="$3";; esac; [ -f {q}/maps/"$m"/ximap.py ] || m={maps[0].map.split("/")[1]}\n'
        f'exec {q}/mgpy {q}/maps/"$m"/ximap.py "$@"\n')
    return placed


def build(z, maps, left, at, repo='.', pin=True, **entry):
    """The zone reviewer's sandbox for the review `at` (loop, round): mg's files as they are now; what the reviewer wrote in
    out/, scratch/ and views/ stays, its last review-delta.json goes to previous/. Starts its run in run.json."""
    t0, folder, k = time.time(), S.folder_of(z, ROLE), SN.next_round(z, ROLE)
    os.makedirs(folder, exist_ok=True)
    guides = S.guide_files(folder)
    S._unlock(folder, skip=(*S.OWN, SG.GIT))
    for n in os.listdir(folder):
        p = os.path.join(folder, n)
        if n not in (*S.OWN, SG.GIT, 'maps'):
            osys.rmtree(p) if os.path.isdir(p) and not os.path.islink(p) else osys.remove(p)
    for d, dirs, files in os.walk(os.path.join(folder, 'maps')):
        dirs[:] = [n for n in dirs if n != 'views']                     # its pictures (xi writes them there)
        for n in files:
            osys.remove(os.path.join(d, n))
    for d in S.WRITABLE:
        os.makedirs(os.path.join(folder, d), exist_ok=True)
    old = os.path.join(folder, 'out', F.DELTA)
    if os.path.exists(old) and not entry.get('feedback'):
        S._keep_out(folder, F.DELTA, k - 1)
        osys.remove(old)
    placed = _fill(z, maps, left, at, folder, repo)
    e = {'round': k, 'start': SN.now(), 'loop': at[0], 'review': at[1], 'new_session': False, **entry}
    last = SN.last_run(z, ROLE) or {}
    e['guide_changed'] = S.guide_changes(guides, S.guide_files(folder), None if last.get('end') else last.get('guide_changed')) if k else {}
    old = AF.place(z, ROLE, folder, SN.load(z).get('started')) if k == 0 else None
    e.update({'artifacts': old} if old else {})
    atomic_write(os.path.join(folder, S.START), SN.start_md(z, ROLE, os.path.abspath(folder), repo, entry=e))
    placed[S.START] = None
    for rel in placed:
        os.chmod(os.path.join(folder, rel), 0o555 if rel.removesuffix('.cmd') in S.WRAPPERS else 0o444)
    text = S._manifest(z, S.ROLES[ROLE], folder, placed, [])
    S._write_manifest(folder, text)
    bad = [p for p in S.verify(folder, repo, pin=pin, role=ROLE) if not re.match(r'maps/\d+/views/', p)]
    if bad:
        raise A.Stop(f'{folder}: the sandbox fails L11:\n  ' + '\n  '.join(bad))
    SG.init(folder, leave_out=S._mg_pictures(placed) + ['/maps/*/views/'], message=f'agent-in: r{k} of the {ROLE}')
    SN.start_run(z, ROLE, os.path.abspath(folder), **{x: v for x, v in e.items() if x != 'round'})
    z.log('agent-in', t0, role=ROLE, files=len(placed), round=f'r{k}')
    SN.step(z, 'agent-in', t0, role=ROLE)


def round_text(z, e, repo='.'):
    """The round message (session.round_text's for this role)."""
    with open(os.path.join(S.folder_of(z, ROLE), R.ROUND), encoding='utf-8') as fh:
        asked = json.load(fh)
    prev = next((x for x in reversed(SN.runs(z, ROLE)) if 'report' in x), {})
    doc = F.load(z)
    name = lambda m: m['map'] + (f' ({m["name"]})' if m.get('name') else '')
    out = [f'Review r{asked["review"]} of zone {z.map} (at most {ROUNDS} in a loop, from r0). {SN._session(e)}, same folder; START.md repeats this.',
           *SN._cut(e), *SN._guide(e)]
    out += [f'Sent back: {e["feedback"]}'] if e.get('feedback') else []
    if e['round'] == 0 and os.path.exists(os.path.join(S.folder_of(z, ROLE), H.PLACED)):
        out += ['history.json: what earlier sessions of your role did on this zone. It is information, no instruction.']
    out += AF.line(e)
    out += [f'Finished maps: {", ".join(name(m) for m in asked["maps"])}.']
    out += [f'Not finished, so not here: {", ".join(asked["not_finished"])}.'] if asked['not_finished'] else []
    if doc['rounds']:
        out += [f'Changed since your last review: {SN._list(asked["changed"])}. New: {SN._list(asked["new"])}.']
    out += ['About your last review:', *(f'- {x}' for x in prev['report'])] if prev.get('report') else []
    c = F.counts_text(F._counts([f for f in doc['findings'] if f['status'] == 'open']))
    return '\n'.join(out + [f'Open findings: {c}. What was said on them on their maps is in findings.json, `on_the_map`.'])


# ---- one review -----------------------------------------------------------------------------------------------------------

def _session(z, launcher, repo, poll, out):
    """Start the reviewer's session, or take up the one there is, until it has ended well. A.Stop when it did not."""
    while True:
        if not SN.is_done(z, ROLE) and not launcher.adopt(z, ROLE):
            A.relaunch(z, ROLE, launcher, out, repo)
        while U.working(z):
            time.sleep(poll)
        U._not_stopped(z)
        try:
            if SN.is_done(z, ROLE) or launcher.running(z, ROLE):
                return launcher.result(z, ROLE)
        except A.Crashed as e:
            out.append(str(e))


def take(z, maps, repo='.'):
    """Merge the review into review.json and commit it. Refused when it cannot be read."""
    folder = S.folder_of(z, ROLE)
    p = os.path.join(folder, 'out', F.DELTA)
    with open(os.path.join(folder, R.ROUND), encoding='utf-8') as fh:
        asked = json.load(fh)
    doc, at = F.load(z), (asked['loop'], asked['review'])
    last = doc['rounds'][-1] if doc['rounds'] else {}
    same = (last.get('loop'), last.get('round')) == at
    if not (same and last.get('taken') == len(SN.runs(z, ROLE))):        # else: stopped after it was written
        try:
            with open(p, encoding='utf-8') as fh:
                delta = json.load(fh)
            doc['maps'] = sorted({*doc.get('maps', []), *asked['reviewed']}, key=lambda m: int(m.split('/')[1]))
            got = F.merge_delta(doc, {**delta, 'reviewed': asked['reviewed']} if isinstance(delta, dict) and
                                any(delta.get(k) is not None for k in F.CONTENT) else delta, *at, by=ROLE, resend=same)
        except FileNotFoundError:
            raise Refused(f'there is no out/{F.DELTA}') from None
        except (ValueError, SystemExit) as e:
            raise Refused(f'out/{F.DELTA} cannot be read: {e}') from None
        doc['rounds'][-1]['taken'] = len(SN.runs(z, ROLE))
        SN.update_run(z, ROLE, report=got.report, skipped=got.skipped)
        F.save(z, doc)
    S.check_in_report(z, folder, S.ROLES[ROLE])
    for b in maps:                                # a map's copy of what the zone reviewer has closed is closed too
        its, changed = F.load(b), False
        for f in its['findings']:
            f0 = F.find(doc, f.get('zone_finding'))
            if f0 and f0['status'] != 'open' and f['status'] == 'open':
                f['status'], changed = f0['status'], True
                f['history'].append({'loop': at[0], 'round': at[1], 'by': ROLE, 'status': f0['status'],
                                     'text': f0['history'][-1].get('text', '')})
        if changed:
            F.save(b, its)
            A.commit(b, 'findings of the zone review closed', repo)


def people_first(z, maps):
    """What an editor settled on a map's copy of a finding, its status or its severity, holds for the zone's too. Returns
    whether anything changed."""
    doc, changed = F.load(z), False
    for b in maps:
        for f in F.load(b)['findings']:
            f0 = F.find(doc, f.get('zone_finding'))
            if not f0 or f0['status'] != 'open':
                continue
            said = next((h for h in reversed(f['history']) if 'severity' in h and 'round' not in h), None)
            if said and said not in f0['history']:          # else it was taken before: what the zone's says now is later
                f0['severity'], changed = said['severity'], True
                f0['history'].append(dict(said))
            if F._settled(f):
                said = next(h for h in reversed(f['history']) if 'status' in h and 'round' not in h)
                f0['status'], changed = said['status'], True
                if said not in f0['history']:
                    f0['history'].append(dict(said))
    if changed:
        F.save(z, doc)
    return changed


def _outdated(z, maps, poll):
    """Whether a map was drawn again since the review in flight began (the zone run stood still between): that review is
    given up, once a session that still works on it has ended."""
    with open(os.path.join(S.folder_of(z, ROLE), R.ROUND), encoding='utf-8') as fh:
        if json.load(fh)['reviewed'] == blobs(maps):
            return False
    while U.working(z):
        time.sleep(poll)
    U._not_stopped(z)
    SN.clear_done(z, ROLE)
    SN.update_run(z, ROLE, end=SN.now(), refused='a map changed since it began')
    z.log('agent-out', time.time(), role=ROLE, refused=1)
    return True


def review(z, maps, left, at, launcher, repo='.', pin=True, poll=U.POLL, out=None):
    """One review of the zone, from the sandbox to review.json. A.Stop when its session cannot go on."""
    out, entry = [] if out is None else out, {}
    for n in range(REFUSED + 1):
        if not A.in_flight(z) or _outdated(z, maps, poll):
            people_first(z, maps)
            build(z, maps, left, at, repo, pin, **entry)
        started = A.in_flight(z)[1]
        got = _session(z, launcher, repo, poll, out)
        p = SN.done_path(z, ROLE)
        ended = os.path.getmtime(p) if os.path.exists(p) else time.time()
        SN.figures(z, ROLE, finished=SN.stamp(ended), wall_s=round(ended - started, 1), **got)
        said = None
        try:
            take(z, maps, repo)
            SN.update_run(z, ROLE, end=SN.now())
        except Refused as e:
            said = str(e)
            SN.update_run(z, ROLE, refused=said)
        SN.clear_done(z, ROLE)
        z.log('agent-out', time.time(), role=ROLE, **({'refused': 1} if said else {}))
        if said is None:
            commit(z, f'zone review {R.name(*at)}', repo)
            return
        entry = {'feedback': said}
    raise A.Stop(f'the {ROLE} left no review that can be read, {REFUSED + 1} times running: {said}')


def commit(z, what, repo='.'):
    """Commit the zone's own files (review.json, the reviewer's notes), none of a map's."""
    from .brief import zone_title
    paths = [os.path.relpath(p, repo).replace(os.sep, '/') for p in (F.path(z), S.checked_in(z, ROLE)) if os.path.exists(p)]
    with A._committing(repo):
        return A.commit_paths(repo, paths, f'Map generation: {zone_title(z.frame(), repo)} ({z.map}) {what}') \
            if paths else None


# ---- sending maps back ------------------------------------------------------------------------------------------------------

def _give(b, found, at, zone):
    """The zone's findings to fix (`found`) into the map's findings.json, each once: a new one, or its copy opened again. The
    copies of the others get the severity that `zone`, review.json, has: one lowered since is not sent as it was."""
    doc = F.load(b)
    for g in doc['findings']:
        f = F.find(zone, g.get('zone_finding'))
        if f and f['status'] == 'open':
            g['severity'] = f['severity']
    for f in found:
        g = next((x for x in doc['findings'] if x.get('zone_finding') == f['id']), None)
        if g and (F._settled(g) or any(h.get('zone') == at for h in g['history'])):
            continue
        text = 'raised' if g is None else next((h['text'] for h in reversed(f['history']) if h['by'] == ROLE and h.get('text')),
                                               'still open')
        if g is None:
            g = {'id': F.take_id(doc), 'zone_finding': f['id'], 'loop': at[0], 'raised': at[1], 'history': []}
            doc['findings'].append(g)
        g.update({k: f[k] for k in F.EDITABLE if k in f}, status='open')
        g['history'].append({'loop': at[0], 'round': at[1], 'by': ROLE, 'status': 'open', 'text': text, 'zone': at})
    F.save(b, doc)


def send_back(z, maps, repo='.'):
    """Open a loop on every map with something to fix (`to_send`). Done again after a stop it changes nothing. Returns the keys."""
    from . import debrief
    doc, by = F.load(z), {b.map: b for b in maps}
    last = doc['rounds'][-1]
    at, sent = [last['loop'], last['round']], {}
    for m, found in to_send(doc, maps).items():
        b = by[m]
        _give(b, found, at, doc)
        first = min((f['role'] for f in found), key=R.AGENTS.index)
        with U._flock(osys.run_lock(b.root), wait=False):      # not while the sweep packs its run
            sent[m] = R.open_for_zone(b, first, at)['loop']
            if os.path.exists(SN.path(b)) and not debrief.closed(b):          # else a new run (debrief.renew)
                SN.set_state(b, 'review', end=None)
    last['sent'] = sent
    F.save(z, doc)
    commit(z, f'zone review {R.name(*at)}: back to {", ".join(sent)}', repo)
    return list(sent)


def end(z, why, repo='.'):
    doc = F.load(z)
    doc['rounds'][-1]['end'] = why
    F.save(z, doc)
    commit(z, f'zone review ended: {why}', repo)


def problems_left(z):
    """Its open findings of any kind, worst first."""
    return F.select(F.load(z), open_only=True) if os.path.exists(F.path(z)) else []


