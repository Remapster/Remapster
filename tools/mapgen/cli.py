"""python -m tools.mapgen <command> <map> [...]   (run from the repo root; see docs/mapgen/SPEC.md)

Steps: frame, collision, bake, reach, features, walkable, heights, barriers, drops, stops, reachable, render, texture, refs, brief,
compose, check, setup (the steps frame to brief in order), and regress (setup + check on the regression set, one table against the
POC and survey numbers). `compose` builds map.svg from the cartographer's drawing.svg (SPEC 11) and skips maps with no
drawing; `compose --preview` reads agent-in/out/ and writes only agent-in/preview/map.png. `compose-addon <map>` makes the addon's
SVG and its labels from a map.svg (SPEC 41, `compose-addon -h`), and `compose --target bg-wiki <map>` a picture for BG-Wiki (SPEC 56). `title <map or zone>` finds the title's place and writes
title.json, which compose draws it by; a run does that itself (SPEC 43, `title -h`), and `compass <map or zone>` does the same for
the compass and compass.json (SPEC 45), and `signs` for the signs, their legend and signs.json (SPEC 57). `levels <zone>` writes the level of each
map into zone.json, and `levels <map> --set N` sets one by hand (`levels -h`). `q` lists the regeneration tickets, `q next N` composes
the free compose-only ones and starts the runs of the oldest others, and `q regen <maps>` opens some by hand (SPEC 48, `q -h`, `q regen -h`). `check` is a report for the
editor, made only when asked for; nothing in a run waits on it. `texprobe <map>` runs the texture map
probe (SPEC 7). `agent-in <map>` fills a role's sandbox (`--role surveyor|cartographer|decorator`, SPEC 9.1, 21) and
`agent-out <map>` takes its outputs into zones/ (the surveyor's once its cover check passes). `drawsheet <map> <name> [--against map.png ...]` writes the editor's local review sheet
for the composed map into the run's review/<name>/, and `picture <map>` the committed picture for the map's pull request,
zones/<zone>/<id>/renders/map.webp (SPEC 21). `feedback <map>` checks the map's feedback and status files (SPEC 18), `stale <map>` lists
the roles whose inputs changed since they ran, `feedback approve <map> --role R --by WHO (--what ANSWER | --pr URL)` records
the editor's approval by hand (merging the pull request needs none), `feedback pending <map> --role R --by WHO --what WHY` a
role's inputs and outputs (SPEC 21) and `feedback add
<map> --role R --by WHO --id ID --kind K --text T --why W [--box ...]` an editor's remark. `next <map>` says what step comes
next on the map, review loop included, and `review <map> --by WHO` starts a new review loop on a finished map (SPEC
27); `agent-in`/`agent-out --role reviewer` place and take back the reviewer. `findings list <map> [--role R] [--open]
[--status S] [--cell C]` prints the map's findings as the round messages quote them, `findings reply <map> F012 --by WHO
--text T [--status S] [--severity V]` adds an editor's word to one, which settles it, `findings render <map>` writes
review.md into the run's review/. `run <map>` takes the run one step on (setup,
the role sessions mg launches itself, agent-out, commits, compose) and `wait <map>` goes on until it ends or
stops; on a zone with several maps `run <zone>` runs them all, then the zone review (SPEC 33); `advance <map> [--done ROLE]` is the same step for sessions started by hand (SPEC 29). `debrief <map>` asks the roles of a
run that stopped and will not go on what got in their way, and closes it (SPEC 34; a run that ends does it itself). `artifacts <map>` writes the map's mapgen-artifacts/ from a run
that was over before runs did that themselves (`artifacts -h`). `timings <map>`
writes the run's times, `decide <map> --what W --why Y --by WHO` logs a decision for the editor. `view <zone> <map> --at X,Y --yaw DEG` renders a perspective picture of the full textured
geometry (`view -h`). `cut <zone>` gives each object of a zone to one of its maps and finds where the maps meet (SPEC 32,
`cut -h`); the steps of a map do it themselves when it is missing. `tone <map>` shows or sets the three heights its floor colours run between (`tone -h`). `filters [<map> ...]` lists the picture filters the roles used. `zones [<zone> ...]`
writes zones/<zone>/zone.json, the list of a zone's maps, again from the client and metadata/ (SPEC 32), and `move-names
[--go]` gives this computer's own runs, caches and archives the map names of 2026-12-22 (`move-names -h`); `new-terms [--go]` gives
them, and the zones/ files of a branch, the terms of 2026-12-22 (`new-terms -h`). `workdir` prints
the work root
(`workDir` in local.settings.json, default build/), `archive <map>` archives the map's run and `archive --sweep` every
run that has ended and whose map pull request has merged, `fresh <map> --by WHO` drops a map's run and outputs and keeps the editors' feedback, the findings and the places of the labels,
`stop <map>` ends a run's session on purpose, `doctor` says what this machine lacks for a run, `install [fonts] [rsvg] [recast]`
downloads and installs what needs no administrator (docs/mapgen/INSTALL.md), and `config` shows mapgen's settings and who has the slots. `edit [<map> ...]` opens the map
editor in the browser, for labels, title and compass (docs/mapgen/EDITOR.md, `edit -h`). Writes under the work root,
zones/, plus the generated section of zones/<zone>/<id>/ornaments.json for maps with a settings
file. The FFXI install comes from --client, $FFXI_DIR or local.settings.json (tools/mapgen/README.md).
"""
import argparse
import json
import logging
import os
import time

from tools.gatherers.dat import Client

from . import bake, check, frame, osys, reach, refs, walkable, zonefile
from .params import load_settings
from .bundle import Bundle, work_root, write_readme

log = logging.getLogger('mapgen')

REGRESS = ['151/1', '230', '235', '100', '245']
BASELINES = os.path.join(os.path.dirname(__file__), 'baselines.json')
STAGES = ['frame', 'collision', 'bake', 'reach', 'features', 'walkable', 'heights', 'barriers', 'drops', 'stops', 'reachable',
          'render', 'texture', 'refs', 'brief', 'compose', 'check']
SETUP_PARTS = {'geometry': ('frame', 'collision', 'bake', 'reach', 'features'), 'floor': ('walkable', 'heights', 'barriers', 'drops', 'stops', 'reachable'),
               'texture': ('render', 'texture', 'refs'), 'brief': ('brief',)}       # `setup`: before any agent


def baselines():
    with open(BASELINES, encoding='utf-8') as fh:
        return json.load(fh)


def run_stage(stage, bundle, client):
    if stage == 'frame':
        return frame.build(bundle, client)
    if stage == 'collision':
        return walkable.decode(bundle, client)
    if stage == 'bake':
        return bake.build(bundle)
    if stage == 'reach':
        return reach.build(bundle, client, load_settings(bundle.map))
    if stage == 'features':
        from . import features
        return features.build(bundle, client)
    if stage == 'heights':
        from . import heights
        return heights.build(bundle)
    if stage == 'render':
        from . import render
        return render.build(bundle)
    if stage == 'texture':
        from . import texture
        return texture.build(bundle, client)
    if stage == 'walkable':
        return walkable.build(bundle)
    if stage in ('barriers', 'drops', 'stops', 'reachable'):
        from . import barriers
        return barriers.advice(stage, bundle, client)
    if stage == 'refs':
        return refs.build(bundle, client)
    if stage == 'brief':
        from . import brief
        return brief.build(bundle)
    if stage == 'check':
        return check.build(bundle, client, baselines=baselines())
    raise ValueError(stage)


def run_all(map_key, client, told=False):
    """`mapgen setup`: the stages frame to brief. Returns the brief's result. `told`: run.json's `setup` says at which part
    it is and how long each took, for the run that waits for it (run.run_setup)."""
    from . import made
    from . import session as SN
    bundle = Bundle(map_key)
    result = None
    made.forget(bundle, 'data')
    took = {}
    for part, stages in SETUP_PARTS.items():
        t0 = time.time()
        if told:
            SN.put(bundle, setup={**(SN.load(bundle).get('setup') or {}), 'at': part, 'since': SN.stamp(t0), 'parts': took})
        if part == 'brief':                       # which lists where an alternate differs
            from . import alternate
            for line in alternate.setup(bundle, client):
                print(line)
        for stage in stages:
            result = run_stage(stage, bundle, client)
        if part == 'floor':
            from . import loss
            for line in loss.lines(bundle, client):
                print(line)
        took[part] = round(time.time() - t0, 1)
    if told:
        SN.put(bundle, setup={**(SN.load(bundle).get('setup') or {}), 'parts': took})
    made.record(bundle, 'data', made.data_files(bundle))
    return result


def step_note(r):
    """Door and exit cuts for the regress summary line."""
    c = r.get('cuts')
    out = ''
    if c:
        n_exits = len(c['exits_cut']) + len(c['exits_uncut'])
        out += f'; doors cut {len(c["doors_cut"])}/{c["doors"]}, exits cut {len(c["exits_cut"])}/{n_exits}'
    return out


def regress(maps, client):
    rows = []
    for m in maps:
        t0 = time.time()
        run_all(m, client)
        r = run_stage('check', Bundle(m), client)
        rows.append((m, r, time.time() - t0))
    keys = ('share_within_4px', 'edge_p90', 'share_beyond_24px', 'iou', 'best_edge_shift')
    lines = ['# Regression, build step 3', '',
             '| map | row | within 4 px | p90 | beyond 24 | IoU | best edge shift |', '|---|---|---|---|---|---|---|']
    for m, r, dt in rows:
        b = r.get('baseline', {})
        edges = r.get('art_edges', {})
        for name, src in (('walkable fill edge vs art', r.get('art', {})),
                          ('edge lines vs art', edges.get('all') or {}),
                          ('edge lines vs art, at its best shift', edges.get('all at best shift') or {}),
                          ('all floor vs art (POC-comparable)', r.get('art_all_floor', {})),
                          ('game map', r['client']), (b.get('source', 'baseline'), b)):
            lines.append(f'| {m} | {name} | ' + ' | '.join(str(src.get(k, '')) for k in keys) + ' |')
        lv = ', '.join(f'L{x["level"]} {x["area_u2"]} m.u.² ({x["pieces"]} pieces)' for x in r.get('levels', []))
        lines.append(f'| {m} | passed {r["passed"]}, {dt:.0f} s, reach {r.get("reach")}; {lv}; unreached '
                     f'{len(r.get("unreached", []))}, water drawn {sum(w["drawn"] for w in r.get("water", []))}/'
                     f'{len(r.get("water", []))}{step_note(r)} | | | | | |')
    text = '\n'.join(lines) + '\n'
    path = os.path.join(work_root(), 'runs', 'regress.md')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(text)
    print(text)
    return all(r['passed'] for _, r, _ in rows)


def print_next(bundle):
    """`mapgen next`: the step that comes next on the map, why, and its commands (SPEC 27)."""
    from . import advance, debrief
    from .run import said_stopped
    n = advance.next_step(bundle)
    print(f'{bundle.map}: next: {n["step"]} ({n["why"]})')
    if (said := said_stopped(bundle)) and not debrief.closed(bundle):         # of one that is over nothing goes on
        print(f'  {said}')
    if n.get('errors'):
        print('  errors:')
        print('\n'.join(f'    - {e}' for e in n['errors']))
    for c in n.get('left', []) + n['commands']:
        print(f'  {c}')
    for line in pending_lines(bundle):
        print(f'  {line}')


def pending_lines(bundle):
    """One line per role (and compose) whose outputs are not on origin/master: an editor approves them by merging the
    PR."""
    from . import notes
    return [f'{role}: pending, an editor approves by merging the pull request: '
            + ', '.join(n if os.path.exists(os.path.join(bundle.zone, n)) else f'{n} (deleted)' for n in files)
            for role, files in notes.pending(bundle).items()]


def addon_line(bundle):
    """What is wrong with a composed map, each thing as a line under compose's own: the addon could not draw it, a paper file is missing,
    title.json or compass.json could not be read ... '' for a good map."""
    said = bundle.read_json('compose', 'compose.json')
    return ''.join(f'\n  warning: {what}: {said[k]}' for k, what in (('addon_problem', 'the addon could not draw the map'),
                                                                   ('paper_problem', 'the paper is missing, and the map is flat without it'),
                                                                   ('title_problem', 'the map has no title'),
                                                                   ('level_problem', 'its title has no floor indicator'),
                                                                   ('compass_problem', 'the map has no compass'),
                                                                   ('compass_on_title', 'the compass stands on the title')) if said.get(k)) \
        + ''.join(f'\n  warning: signs: {x}' for x in said.get('sign_problems') or ()) + hole_lines(said)


def hole_lines(said):
    """The holes compose could not fill as they should (`hole_problems` of compose.json or preview.json), as lines under its own."""
    return ''.join(f'\n  warning: {x}' for x in said.get('hole_problems') or ())


def final_compose(bundle):
    """In a run: the places of the signs, the title, the compass and the signs' legend, then map.svg from the map's files, recorded for the review loop; a
    failure is recorded, and the roles it sends round again (review.fail, SPEC 22.7). Returns (ok, line)."""
    from . import compose, review
    placed = ornament_step(bundle, 'signs') + ornament_step(bundle, 'title') + ornament_step(bundle, 'compass') + ornament_step(bundle, 'legend')
    try:
        r = compose.build(bundle, preview=False, labels=True)
    except SystemExit as e:
        f = review.fail(bundle, 'compose', [str(e)], 'compose failed')
        return False, f'{bundle.map}: compose failed, recorded as {f["id"]}: {e}'
    except Exception as e:                        # a file it cannot take, or a bug: the cap ends it with the editor
        from . import session
        said = session.crashed(bundle, e)
        f = review.fail(bundle, 'compose', compose.unreadable(bundle) + [f'compose crashed: {said}'], 'compose crashed')
        return False, f'{bundle.map}: compose crashed, recorded as {f["id"]}: {said}'
    if r:
        review.passed(bundle, 'compose')
        review.step_done(bundle, 'compose')
    return True, f'{bundle.map}: {r + addon_line(bundle) if r else "no drawing.svg, nothing composed"}{placed}'


def ornament_step(bundle, what):
    """The place of the title, the compass, the signs or their legend, as lines under compose's own. A map is finished without one too, so a failure stops
    nothing; a drawing it cannot read stops compose, which says it to the role."""
    from . import compass, signs, title
    t0 = time.time()
    lines, ok = title.tried(what, lambda: [f'title: {s}' for s in title.step(bundle)] if what == 'title' else
                            [s for s in [compass.build(bundle) if what == 'compass' else signs.build(bundle, legend=what == 'legend')] if s])
    lines = lines if ok else [lines]
    bundle.log(what, t0, said=json.dumps('; '.join(lines), ensure_ascii=False))
    return ''.join(f'\n  {line}' for line in lines)


def findings_main(a, p):
    """`mapgen findings list | reply | render` (tooling plan C.3)."""
    from . import findings as F
    how, rest = a.maps[0] if a.maps else '', a.maps[1:]
    if not {'list': len(rest) == 1, 'reply': len(rest) == 2, 'render': rest}.get(how):
        p.error('findings list <map> [--role R] [--open] [--status S] [--cell C] | reply <map> F012 --by WHO --text T '
                '[--status S] [--severity V] | render <map>')
    from . import zonerun
    of = lambda m: zonerun.ZoneBundle(m) if zonerun.is_zone(m) else Bundle(m)       # the zone review's
    if how == 'render':
        from .imgio import atomic_write
        for m in rest:
            b = of(m)
            doc = F.load(b)
            os.makedirs(b.review, exist_ok=True)
            atomic_write(os.path.join(b.review, 'review.md'), F.render(doc))
            print(os.path.join(b.review, 'review.md'))
        return 0
    b = of(rest[0])
    doc = F.load(b)
    if how == 'reply':
        F.person(doc, rest[1], a.by, a.text, status=a.status, severity=a.severity)
        F.save(b, doc)
        f = F.find(doc, rest[1])
        print(f'{b.map}: {f["id"]} ({f["severity"]}, for the {f["role"]}, {f["status"]}): {a.by}\'s word added')
        return 0
    try:
        found = F.select(doc, role=a.role, open_only=a.open, cell=a.cell, status=a.status)
    except ValueError as e:
        p.error(str(e))
    if found:
        print(F.entries(found))
    return 0


def zone_main(a, p):
    """`run`, `wait`, `stop`, `next`, `debrief` and `findings` on a zone with several maps (SPEC 33)."""
    from . import config, zonerun
    zone = a.maps[-1] if a.stage != 'findings' else a.maps[1]
    if a.stage == 'findings':
        return findings_main(a, p)
    if a.stage in ('stop', 'next', 'debrief'):
        print('\n'.join({'stop': zonerun.stop, 'next': zonerun.status, 'debrief': zonerun.close}[a.stage](zone)))
        return 0
    try:
        config.values()
    except config.Bad as e:
        raise SystemExit(str(e)) from None
    if a.launcher or a.fake:
        from . import run
        from .session import path                 # a map with no run here takes the zone's when it starts one
        for b in [*(b for b in zonerun.maps_of(zone) if os.path.exists(path(b))), zonerun.ZoneBundle(zone)]:
            run.launcher_of(b, a.launcher, a.fake and os.path.join(a.fake, os.path.basename(b.root)))
    if a.done:                                    # the zone reviewer, started by hand
        from . import session
        from .imgio import atomic_write
        atomic_write(session.done_path(zonerun.ZoneBundle(zone), a.done), '0\n')
    say_others(zone, a)
    page = start_ui()
    if page:
        print(f'ui: {page[0]}', flush=True)
    return zonerun.run(zone, by=a.by, person=a.stage == 'run')


def say_others(key, a):
    """Before `run` (not its steps, not the fake launcher's tests): the open pull requests of other branches with the same
    map or zone, a line each (others.py). It goes on whatever they say."""
    if a.stage == 'run' and not a.step and not a.fake and a.launcher != 'fake':
        from . import others
        for line in others.lines(key):
            print(line, flush=True)


def start_ui():
    """`mapgen ui`'s server, started in the background when it is not up: (URL, whether it was started now), or None
    when it cannot be. The run goes on either way."""
    from . import ui
    try:
        got, started = ui.ensure()
    except OSError as e:
        logging.getLogger('mapgen').warning(f'ui: not started: {e}')
        return None
    return (got, started) if got else None


def main(argv=None):
    import sys
    argv = sys.argv[1:] if argv is None else argv
    from . import downloads
    os.environ.pop('MSYS2_ARG_CONV_EXCL', None)   # of gitbash.sh, for this start only: the sessions' Git Bash goes on as usual
    downloads.use()                               # the downloaded rsvg-convert first, for mg and what it starts
    if argv[:1] == ['install']:
        return downloads.main(argv[1:])
    if argv[:1] == ['config']:
        from . import config
        return config.main(argv[1:])
    if 'doctor' not in argv:                      # it changes nothing, and says what is wrong with the settings
        write_readme()
    if argv[:1] == ['cut']:
        from . import zonecut
        return zonecut.main(argv[1:])
    if argv[:1] in (['build'], ['patch']):
        from . import alternate
        return alternate.main(argv)
    if argv[:1] == ['alternates']:
        from . import late
        return late.main(argv[1:])
    if argv[:1] == ['title']:
        from . import title
        return title.main(argv[1:])
    if argv[:1] == ['compass']:
        from . import compass
        return compass.main(argv[1:])
    if argv[:1] == ['signs']:
        from . import signs
        return signs.main(argv[1:])
    if argv[:1] == ['levels']:
        from . import levels
        return levels.main(argv[1:])
    if argv[:1] in (['q'], ['queue']):
        from . import mapqueue
        return mapqueue.main(argv[1:])
    if argv[:1] == ['tone']:
        from . import tone
        return tone.main(argv[1:])
    if argv[:1] == ['filters']:
        from . import filteruse
        return filteruse.main(argv[1:])
    if argv[:1] == ['artifacts']:
        from . import artifacts
        return artifacts.main(argv[1:])
    if argv[:1] == ['new-terms']:
        from . import newterms
        return newterms.main(argv[1:])
    if argv[:1] == ['move-names']:
        from . import movenames
        return movenames.main(argv[1:])
    if argv[:1] == ['compose'] and any(a.split('=')[0] == '--target' for a in argv):
        from . import targets
        return targets.main(argv[1:])
    if argv[:1] == ['datpack']:
        from . import datpack
        return datpack.main(argv[1:])
    if argv[:1] == ['compose-addon']:
        from . import addon
        return addon.main(argv[1:])
    if argv[:1] == ['ui']:
        from . import ui
        return ui.main(argv[1:])
    if argv[:1] == ['edit']:
        from . import edit
        return edit.main(argv[1:])
    p = argparse.ArgumentParser(prog='python -m tools.mapgen', description=__doc__.split('\n\n')[0])
    p.add_argument('stage', metavar='command', choices=STAGES + ['setup', 'debrief', 'regress', 'build-recast', 'texprobe', 'agent-in',
                                                'agent-out',
                                                'gallery', 'extract', 'drawsheet', 'picture', 'feedback', 'stale', 'workdir',
                                                'archive', 'doctor', 'config', 'stop', 'fresh', 'review', 'next', 'accept', 'reruns', 'advance', 'run', 'wait', 'timings', 'decide', 'findings', 'view', 'tone', 'filters', 'ui', 'edit',
                                                'trim', 'zones', 'cut', 'move-names', 'new-terms', 'artifacts', 'compose-addon', 'datpack', 'build', 'patch', 'alternates', 'q'],
                   help='extract: see `extract -h` (SPEC 16); view: see `view -h`; tone: see `tone -h`; filters: see `filters -h`; ui: see `ui -h`; edit: the map editor, see `edit -h`; compose-addon: see `compose-addon -h`; datpack: see `datpack -h`; build, patch: an alternate\'s files, see `build -h`; alternates: see `alternates -h`; q: regeneration tickets, see `q -h`; trim: see `trim -h` (the '
                   'surveyor\'s schema-checked trim.json edits)')
    p.add_argument('maps', nargs='*', help='feedback: optionally `approve`, `pending` or `add` first; a map: <zone> (its one map) or <zone>/<the game\'s number>; <zone>_<n> is the map with Remapster number n (regress: '
                   f'default {",".join(REGRESS)})')
    p.add_argument('--client', help='FFXI install folder (read-only; default $FFXI_DIR or local.settings.json)')
    p.add_argument('--role', choices=['surveyor', 'cartographer', 'decorator', 'reviewer', 'data', 'compose'],
                   help='agent-in, agent-out, compose --preview, approve: whose sandbox or approval (SPEC 18, 21); '
                   'feedback add: whose feedback (reviewer: for the reviewer to check, SPEC 27); findings list: who fixes it, data and '
                   'compose too (default: cartographer; findings list: all)')
    p.add_argument('--step', action='store_true', help=argparse.SUPPRESS)       # `run` as a step of `wait`
    p.add_argument('--lean', action='store_true', help=argparse.SUPPRESS)       # `--step` of a zone's map
    p.add_argument('--by', help='feedback approve, feedback pending, feedback add, review, fresh, accept, reruns, decide, findings reply: who records it')
    p.add_argument('--what', help='feedback approve: the editor\'s answer, when approved by hand; feedback pending: why; '
                   'decide: the decision')
    p.add_argument('--pr', help='feedback approve: the pull request whose merge is the approval')
    p.add_argument('--id', help='feedback add: the remark\'s id')
    p.add_argument('--kind', help='feedback add: exclude, floor, review, draw, note, ... (notes.py)')
    p.add_argument('--finding', action='append', metavar='ID', help='feedback add: the finding the remark is about (F012); may '
                   'be repeated')
    p.add_argument('--open', action='store_true', help='findings list: only the open ones')
    p.add_argument('--cell', help='findings list: only those in or over this cell (H-9) or sub-cell (H-9/b3)')
    p.add_argument('--status', choices=['open', 'fixed', 'withdrawn', 'accepted'], help='findings list: only these; '
                   'findings reply: set it')
    p.add_argument('--severity', choices=['critical', 'high', 'medium', 'low'], help='findings reply: set it')
    p.add_argument('--text', help='findings reply: what you have to say; feedback add: the instruction, in your own words; a position in it is kept as written, so say px '
                   '(2048 px map) or map units')
    p.add_argument('--why', help='feedback add: the reason for it; review: why the map is reviewed again; accept: why the '
                   'failure is let through; decide: why')
    p.add_argument('--again', action='store_true', help='review: the review that stopped because its reviewer did not look '
                   'at enough cells goes back to it once more')
    p.add_argument('--cap', type=int, help='reruns: extra rounds per failed role or step and review loop (default '
                   '3, SPEC 22.7)')
    p.add_argument('--reason', help='feedback add, kind floor: why the floor is not walkable')
    p.add_argument('--box', type=float, nargs=4, metavar=('U0', 'V0', 'U1', 'V1'), help='feedback add: applies to a box, in map units (a position in px, from a drawing or a report, divided by 4)')
    p.add_argument('--room', dest='sub_area', type=int, help='feedback add: applies to a room, by the game\'s number of it')
    p.add_argument('--feature', help='feedback add: applies to a feature id')
    p.add_argument('--preview', action='store_true', help='compose: write only the cartographer\'s preview, agent-in/preview/map.png')
    p.add_argument('--no-labels', action='store_true', help='compose: draw no labels, exits included, and leave the '
                   'ornament file alone (the walkable drawing step)')
    p.add_argument('--against', nargs='*', default=[], help='drawsheet: earlier map.png files to set beside it')
    p.add_argument('--force', action='store_true', help='agent-in: start the sandbox over, discarding out/, scratch/, '
                   'views/ and previous/ (a plain agent-in refreshes it and keeps them); archive, fresh: the session that '
                   'has its sandbox and has not finished is dead')
    p.add_argument('--done', metavar='ROLE', help='advance, run: the role whose session, started by hand, has finished (the '
                   'launcher writes <run>/sessions/<role>.done instead)')
    p.add_argument('--launcher', choices=['claude-p', 'agent-tool', 'fake'], help='run, wait: how the roles are started; '
                   'kept for the run (default: claude-p where the claude command is, else agent-tool, by hand)')
    p.add_argument('--fake', metavar='DIR', help='run, wait: the fake launcher\'s canned outputs, DIR/<role>-r<k>/')
    p.add_argument('--agent-id', help='run note: the id of a session started by hand')
    p.add_argument('--sweep', action='store_true', help='archive: every run that has ended and whose map pull request has '
                   'merged (origin/master as last fetched), then the oldest archives while the work root is too full')
    p.add_argument('--type', choices=zonefile.TYPES, help='zones: the type of a zone (85) or of one map (85/1), which the style '
                   'guide goes by')
    p.add_argument('--look', choices=tuple(zonefile.LOOKS), help='zones: the type whose look a battlefield takes')
    p.add_argument('--wade', choices=['on', 'off'], help='zones: whether the water can be walked through')
    p.add_argument('--smoke', action='store_true', help='doctor: also ask claude for one short answer')
    p.add_argument('-v', action='store_true', help='log each step to stderr')
    a = p.parse_args(argv)
    if a.role in ('data', 'compose') and a.stage != 'findings':
        p.error(f'--role {a.role}: only for findings list')
    a.role = a.role or (None if a.stage == 'findings' else 'cartographer')
    logging.basicConfig(level=logging.INFO if a.v else logging.WARNING, format='%(message)s')
    if a.stage != 'zones' and (a.type or a.look or a.wade):
        p.error('--type, --look, --wade: only for zones')
    if a.stage == 'zones' and (a.type or a.look or a.wade):
        if not a.maps:
            p.error('zones <zone or map> ... --type T [--look L] [--wade on|off]')
        for m in a.maps:
            print('\n'.join(zonefile.set_style(m, a.type, a.look, a.wade and a.wade == 'on')))
        return 0
    if a.stage == 'zones':
        for path in zonefile.write(Client(a.client), [int(z) for z in a.maps]) or ['every zone.json is up to date']:
            print(path)
        return 0
    if a.stage in ('run', 'wait', 'stop', 'next', 'advance', 'debrief') and len(a.maps) == 1 or a.stage == 'findings' and len(a.maps) > 1:
        from . import zonerun
        if zonerun.is_zone(a.maps[0] if a.stage != 'findings' else a.maps[1]):
            return zone_main(a, p)
    if a.stage != 'gallery':                      # each map by its one name; what is no key (`add`, F012) stays
        named = a.maps[:1] if a.stage in ('drawsheet', 'accept') else a.maps
        a.maps = [zonefile.told(m, build=a.stage not in ('stop', 'workdir')) if zonefile.is_key(m) else m for m in named] + a.maps[len(named):]
        if a.stage in ('run', 'wait', 'next', 'setup', 'fresh', 'review'):        # before anything is made for it
            for m in a.maps:
                why = zonefile.no_such(m) if zonefile.is_key(m) else None
                if why:
                    raise SystemExit(why)
        from . import movenames
        for m in a.maps:
            if zonefile.is_key(m) and movenames.waits(Bundle(m)):
                print(movenames.HINT.format(m), file=sys.stderr)
    if a.stage not in ('archive', 'doctor', 'fresh'):                # what an archiving that was stopped left of the run
        from . import archive
        for m in a.maps:
            if zonefile.is_key(m):
                archive.put_back(Bundle(m))
    if a.stage == 'workdir':
        print(os.path.abspath(work_root()))
        return 0
    if a.stage == 'archive':
        from . import archive
        if bool(a.maps) == a.sweep:
            p.error('archive <map> ... [--force] | archive --sweep')
        if a.sweep:
            print('\n'.join(archive.sweep()) or 'nothing to archive')
        for m in a.maps:
            print(archive.archive(Bundle(m), force=a.force))
        return 0
    if a.stage == 'doctor':
        from . import ops
        rows = ops.doctor(smoke=a.smoke)
        for name, state, text in rows:
            print(f'{state:<8} {name}: {text}')
        return 1 if any(state == ops.MISSING for _, state, _ in rows) else 0
    if a.stage == 'fresh':
        from . import ops
        if len(a.maps) != 1 or not a.by:
            p.error('fresh <map> --by WHO [--force]: drop the map\'s run and outputs, keep the feedback, the findings and the places of the labels')
        print('\n'.join(ops.fresh(Bundle(a.maps[0]), a.by, force=a.force)))
        return 0
    if a.stage == 'build-recast':
        print(bake.build_recast(force=True))
        return 0
    if a.stage == 'gallery':
        from . import gallery
        for path in gallery.build():
            print(path)
        return 0
    if a.stage == 'findings':
        return findings_main(a, p)
    if a.stage == 'feedback' and a.maps[:1] == ['add']:
        from . import notes
        if len(a.maps) != 2:
            p.error('feedback add <map> --role R --by WHO --id ID --kind K --text T --why W [--box U0 V0 U1 V1 | '
                    '--room N | --feature F] [--reason R] [--finding F012]')
        applies = {k: v for k, v in (('box', a.box), ('sub_area', a.sub_area), ('feature', a.feature)) if v is not None}
        n = notes.add_note(Bundle(a.maps[1]), a.role, {'id': a.id, 'by': a.by, 'kind': a.kind, 'text': a.text,
                                                        'why': a.why, 'applies_to': applies, 'refs': a.finding,
                                                        **({'reason': a.reason} if a.reason else {})})
        print(f'{a.maps[1]}: {a.role} remark {n["id"]} ({n["kind"]}) added by {n["by"]} on {n["at"]}')
        return 0
    if a.stage == 'feedback' and a.maps[:1] in (['approve'], ['pending']):
        from . import notes
        if len(a.maps) != 2 or not a.by:
            p.error('feedback approve <map> --role R --by WHO (--what ANSWER | --pr URL); '
                    'feedback pending <map> --role R --by WHO --what WHY')
        b = Bundle(a.maps[1])
        if a.maps[0] == 'approve':
            e = notes.approve(b, a.role, a.by, a.what, a.pr)
            print(f'{b.map}: {a.role} approved at {e["commit"]}: ', end='')
        else:
            if not a.what:
                p.error('feedback pending needs --what (why it is pending)')
            e = notes.mark_pending(b, a.role, a.by, a.what)
            print(f'{b.map}: {a.role} pending: ', end='')
        print(f'{len(e["inputs"])} inputs and {len(e["outputs"])} outputs recorded in {notes.status_path(b, a.role)}')
        return 0
    if a.stage == 'feedback':
        from . import notes
        bad = 0
        for m in a.maps:
            probs = notes.problems(Bundle(m))
            print(f'{m}: ' + ('feedback and status files clean' if not probs else '\n  ' + '\n  '.join(probs)))
            for line in pending_lines(Bundle(m)):
                print(f'{m}: {line}')
            from . import review
            if review.summary(Bundle(m)):
                print(f'{m}: reviewer: {review.summary(Bundle(m))}')
            bad += len(probs)
        return 1 if bad else 0
    if a.stage == 'stale':
        from . import levels, notes, review
        if not a.maps:
            p.error('stale <map> ...: give at least one map key')
        for m in a.maps:
            for role, why in notes.stale(Bundle(m)):
                print(f'{m}: {role}: ' + (f'stale ({"; ".join(why)})' if why else 'up to date'))
            print(f'{m}: setup: {notes.stale_data(Bundle(m))}')
            late = levels.late(Bundle(m))
            if late:
                print(f'{m}: title: {levels.late_line(m, late)}')
            for line in zonefile.style_lines(Bundle(m)):
                print(line)
            for line in pending_lines(Bundle(m)):
                print(f'{m}: {line}')
            print(f'{m}: reviewer: {review.summary(Bundle(m)) or "never reviewed"}')
            acc = review.accepted_md(Bundle(m))
            if acc:                                   # what the coordinator let through, for the PR (SPEC 22.7)
                print(f'{m}: failures the coordinator accepted:')
                print('\n'.join(acc))
        return 0
    if a.stage == 'review':
        from . import review
        if len(a.maps) != 1 or not a.by:
            p.error('review <map> --by WHO [--why WHY]: start a new review loop on a finished map; with --again: send a '
                    'review that stopped for its cells back once more')
        b = Bundle(a.maps[0])
        if a.again:
            review.once_more(b, a.by)
            print(f'{b.map}: the review goes back to the reviewer once more; go on with `mapgen wait {b.map}`')
            return 0
        loop = review.begin(b, a.by, a.why or 'the editors added feedback')
        print(f'{b.map}: review loop {loop["loop"]} started; remarks to check first: '
              f'{", ".join(loop["new_remarks"]) or "none (no remark is new since the last loop)"}')
        print_next(b)
        return 0
    if a.stage == 'next':
        for m in a.maps:
            print_next(Bundle(m))
        return 0
    if a.stage in ('advance', 'run', 'wait'):
        from . import config
        try:
            config.values()
        except config.Bad as e:
            raise SystemExit(str(e)) from None
    if a.stage == 'advance':
        from . import advance, run
        if len(a.maps) != 1:
            p.error('advance <map> [--done ROLE]: take the run to the next session, started by hand (SPEC 29)')
        from . import debrief
        try:
            said = debrief.map_again(Bundle(a.maps[0]))
        except advance.Stop as e:
            raise SystemExit(str(e)) from None
        if said:
            print(said)
        code, lines = advance.advance(Bundle(a.maps[0]), by=a.by or 'coordinator', done=a.done,
                                        heavy=run.heavy_lock(bundle=Bundle(a.maps[0])))
        print('\n'.join(lines))
        return code
    if a.stage == 'run' and a.maps[:1] == ['note']:
        from . import run
        if len(a.maps) != 2 or not a.agent_id:
            p.error('run note <map> --role R --agent-id ID')
        run.note_agent(Bundle(a.maps[1]), a.role, a.agent_id)
        return 0
    if a.stage == 'debrief':
        from . import debrief, run, session
        if len(a.maps) != 1:
            p.error('debrief <map>: ask the roles of a run that stopped and will not go on, and close it')
        out = []
        b = Bundle(a.maps[0])
        debrief.close(b, out)
        if session.load(b).get('state') == 'ended':          # it quotes the debrief
            out.append(f'the PR\'s text: {run.write_pr(b)}')
        print('\n'.join(out))
        return 0
    if a.stage == 'stop':
        from . import run
        if len(a.maps) != 1:
            p.error('stop <map>: end its session on purpose, with no retry')
        print(run.stop(Bundle(a.maps[0])))
        return 0
    if a.stage in ('run', 'wait'):
        from . import run
        if len(a.maps) != 1:
            p.error(f'{a.stage} <map> [--launcher claude-p|agent-tool|fake] [--fake DIR] [--done ROLE]')
        b = Bundle(a.maps[0])
        how = run.launcher_of(b, a.launcher, a.fake) if a.launcher or a.fake else None
        say_others(b.map, a)
        page = start_ui()
        if page and (page[1] or a.stage == 'wait'):
            print(f'ui: {page[0]}', flush=True)
        if a.stage == 'run':
            code, lines = run.run(b, launcher=how, done=a.done, by=a.by or 'coordinator', heavy=run.heavy_lock(bundle=b),
                                  person=not a.step, lean=a.lean)
            print('\n'.join(lines), flush=True)
            return code
        import subprocess                         # each step in its own process: what it loaded goes with it
        step = [sys.executable, '-m', 'tools.mapgen', 'run', b.map, '--step', *(['--by', a.by] if a.by else [])]
        return run.wait(b, lambda: subprocess.run(step, stdin=subprocess.DEVNULL).returncode)
    if a.stage == 'timings':
        from . import run
        for m in a.maps:
            print('\n'.join(run.write_timings(Bundle(m))))
            print(run.timings_md(Bundle(m)), end='')
        return 0
    if a.stage == 'decide':
        from . import run
        if len(a.maps) != 1:
            p.error('decide <map> --what W --why Y --by WHO')
        from . import session
        b = Bundle(a.maps[0])
        d = run.decide(b, a.what, a.why, a.by)
        print(f'{a.maps[0]}: decided by {d["by"]}: {d["what"]}')
        if session.load(b).get('state') == 'ended':
            print(f'  the PR\'s text has it: {os.path.join(b.root, "pr", "body.md")}')
        return 0
    if a.stage == 'accept':
        from . import review
        if len(a.maps) != 2 or not a.by or not a.why:
            p.error("accept <map> <role> --by WHO --why '...': let a failed role through (SPEC 22.7)")
        b = Bundle(a.maps[0])
        acc = review.accept(b, a.maps[1], a.by, a.why)
        print(f'{b.map}: {acc["stage"]} accepted with {len(acc["errors"])} errors ({acc["failure"]}), recorded for the '
              'report and the PR')
        print_next(b)
        return 0
    if a.stage == 'reruns':
        from . import review
        if len(a.maps) != 1 or a.cap is None or not a.by:
            p.error('reruns <map> --cap N --by WHO: the extra rounds per failed role or step and review loop')
        b = Bundle(a.maps[0])
        review.set_cap(b, a.cap, a.by)
        print(f'{b.map}: {a.cap} extra rounds per failed role or step and review loop')
        print_next(b)
        return 0
    if a.stage == 'picture':
        from . import picture
        for m in a.maps:
            path = picture.build(Bundle(m))
            print(f'{path}  {os.path.getsize(path) // 1024} KiB')
        return 0
    if a.stage == 'drawsheet':
        from . import drawsheet
        if len(a.maps) != 2:
            p.error('drawsheet <map> <name>')
        for path in drawsheet.build(Bundle(a.maps[0]), a.maps[1], a.against):
            print(path)
        return 0
    if a.stage in ('agent-in', 'agent-out'):
        from . import advance, run, sandbox, session
        for m in a.maps:
            if a.stage == 'agent-in':
                from . import debrief
                try:
                    said = debrief.renew(Bundle(m), lambda: a.role != 'reviewer' or
                                         advance.next_step(Bundle(m))['step'] == 'review')     # a run that is over
                    if said:
                        print(said)
                    # not beside a `mapgen run`, nor while the run is archived
                    with run._flock(osys.run_lock(Bundle(m).root), wait=False):
                        folder = sandbox.build(Bundle(m), force=a.force, role=a.role, by=a.by)
                        print(f'{m}: {folder}')
                        if session.load(Bundle(m)).get('state') == 'ended':         # the sweep takes ended runs
                            session.set_state(Bundle(m), 'review' if a.role == 'reviewer' else 'build', end=None)
                        if a.role == 'reviewer':          # the pictures are ready when the reviewer starts (SPEC 29)
                            line, cells = sandbox.cut_cells(Bundle(m), folder)
                            sandbox.set_start(Bundle(m), a.role, folder, cells=cells)
                            print(f'{m}: {line}')
                except advance.Stop as e:
                    raise SystemExit(str(e)) from None
            elif a.role == 'reviewer':
                from . import review
                wrote = sandbox.take_out(Bundle(m), role=a.role)
                print(f'{m}: {review.summary(Bundle(m))}' + (f'; open findings to {", ".join(wrote)}' if wrote else ''))
                print_next(Bundle(m))
            else:
                try:
                    copied = sandbox.take_out(Bundle(m), role=a.role)
                except SystemExit as e:
                    if 'Recorded as' in str(e):                     # what comes next follows
                        print(e, file=sys.stderr)
                        print_next(Bundle(m))
                        return 1
                    raise
                print(f'{m}: {sandbox.took_line(Bundle(m), a.role, copied)}')
        return 0
    client = Client(a.client) if a.stage != 'compose' else None      # compose reads nothing of the game's
    if a.stage == 'regress':
        return 0 if regress(a.maps or REGRESS, client) else 1
    if not a.maps:
        p.error('give at least one map key')
    if a.stage == 'texprobe':
        from . import texture
        for m in a.maps:
            print(json.dumps(texture.probe(Bundle(m), client), indent=1, sort_keys=True))
        return 0
    for m in a.maps:
        if a.stage == 'setup':
            r = run_all(m, client)
        elif a.stage == 'compose':
            from . import compose
            final = not a.preview and not a.no_labels
            try:
                r = compose.build(Bundle(m), preview=a.preview, labels=not a.no_labels, role=a.role)
            except SystemExit as e:
                if final:                         # the role whose file it is runs again (SPEC 22.7)
                    from . import review
                    f = review.fail(Bundle(m), 'compose', [str(e)], 'compose failed')
                    print(f'{m}: compose failed, recorded as {f["id"]}')
                    print_next(Bundle(m))
                raise
            print(f'{m}: {r or "no drawing.svg, nothing composed"}' + (addon_line(Bundle(m)) if r and not a.preview else '')
                  + (hole_lines(Bundle(m).read_json('compose', 'preview.json')) if r and a.preview else ''))
            if r:                                 # tone points pushed apart (tone.py): said, never refused
                info = Bundle(m).read_json('compose', 'preview.json' if a.preview else 'compose.json')
                print(''.join(f'  {x}\n' for x in info['tone_notes']), end='')
            if r and final:
                from . import review
                review.passed(Bundle(m), 'compose')
                review.step_done(Bundle(m), 'compose')
        else:
            r = run_stage(a.stage, Bundle(m), client)
        if a.stage == 'setup':
            print('\n'.join([f'{m}: setup is done, frame to brief', *zonefile.style_lines(Bundle(m))]))
        if a.stage == 'check':                    # a report for the editors: it fails nothing (plan A.4)
            print(f'{m}: report {os.path.join(Bundle(m).root, "check", "report.md")} (gates for the editors: '
                  + ', '.join(f'{k} {"ok" if r["gate"].get(k) else "missed"}' for k in r['gate_enforced']) + ')')
    return 0
