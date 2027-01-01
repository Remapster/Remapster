# tools/mapgen

Draws Remapster's SVG maps from the game's own data. The words used here are the [official terms](../../.claude/skills/remapster-terminology/SKILL.md). The design is [`docs/mapgen/SPEC.md`](../../docs/mapgen/SPEC.md). To run a map, read the skill [`remapster-coordinator`](../../.claude/skills/remapster-coordinator/SKILL.md).

A map goes through setup, three roles that draw (surveyor, cartographer, decorator), `compose`, and a reviewer whose findings go back to them until none of medium severity or worse is open (SPEC 27).

## Setup

[`docs/mapgen/INSTALL.md`](../../docs/mapgen/INSTALL.md) has every step for Linux, macOS and Windows (only Linux is tested). `./mg doctor` says what is missing.

Machine settings go in `local.settings.json` at the repository root (git ignores it; copy it into each new worktree):

| key | what |
|---|---|
| `ffxi_dir` | the FFXI install, read-only (or `$FFXI_DIR`, or `--client`) |
| `workDir` | the work root, for everything written outside git (default `build/`; SPEC 24) |
| `workDirCapacity` | its size budget in GB, for pruning archives (default: the disk's) |
| `captureData` | the folder of the database of players' files, outside git ([tools/capturedb](../capturedb/README.md)) |
| `editorName`, `editorEmail` | who a run commits as (default: git's user) |
| `handDrawnMaps` | the folder of the hand-drawn maps (`100.png`, `153_2.png`), for the comparison in `mg edit` (default: none). The editor only shows them on this computer |
| `commitTrailer` | a line added to each of those commits |
| `heavyLock` | the machine's lock for heavy steps (default `/tmp/remapster-heavy.lock`) |
| `agentPlaces` | the machine's folder for the slots of the sessions (default `/tmp/remapster-agents`) |
| `uiBind`, `uiPort`, `uiLock` | `mg ui`'s address (default `127.0.0.1`), port (default 8790, any free one when that is taken) and lock (default `/tmp/remapster-ui.lock`) |

On Windows, what is in `/tmp/` here is in `%LOCALAPPDATA%\Remapster\`.

What an editor tunes for a PC has its defaults in `mapgen.settings.json`, which is committed. To change one on this PC, put the same key in `local.settings.json`; in a git worktree without that key, the main checkout's `local.settings.json` counts. `./mg config` shows the values in use, the file each comes from, and who has the slots now.

| key | default | what |
|---|---|---|
| `maxAgents` | 4 | the most sessions at once on this PC, over all runs in all workspaces: its slots. A run over it waits for a slot (SPEC 29). At a usage limit of the claude account all runs wait for its reset and go on by themselves |
| `agentRetries` | 3 | how often a session that crashed is started again before its run stops; `0`: never (SPEC 29) |
| `maxHeavyJobs` | 1 | the most heavy steps of `mg run` and `wait` at once, and maps that `mg q next` and `q compose` compose at once. A change holds for the next ones, without a restart. What a role runs itself is not counted |
| `maxLightJobs` | 2 | the most light steps of `mg run` and `wait` at once: compose, the reviewer's cells, the pictures of a zone's maps. They do not wait for a heavy one (SPEC 29) |
| `editor`, `bot` | none | who runs mapgen here, and the agent that does it for them: names for the role history and the debriefs in git (SPEC 34), no email address |
| `muteTickets` | `false` | `true`: the regeneration tickets that `mg q` opens, comments on, claims or releases send no GitHub notifications to the account `gh` is signed in with (SPEC 48). Each person decides for their own account |
| `progressEvery` | 60 | the progress notes (SPEC 29): seconds between two looks at the role's sandbox; `0`: none |
| `progressModel` | `claude-haiku-5-5` | the model that writes them; `false`: no model calls, notes counted from the diff |

Below, `<run>` is `<work root>/runs/<zone>/<id>/` and `<cache>` is `<work root>/cache/<zone>/<id>/`. The commands take a map as `<zone>/<id>`, `<id>` the number the game gives the map (`9/3`; `9-3` in branch and file names), or only the zone where it has one map (`246` is `246/0`). `151_1`, the way the first addon named its pictures, is the map with Remapster number 1: the commands look up the game's map in `zones/<zone>/zone.json` and say which it is ([SPEC section 32](../../docs/mapgen/SPEC.md#32-map-names-and-zonejson)).

Three wrappers at the repository root work from any folder: `./mg` (mapgen), `./mgpy` (Python with the packages the tools need) and `./xi` (ximap). `./mg` runs in the repository root wherever you call it, so give it absolute paths.

## Commands

Run a map (SPEC 27, 29; the coordinator skill says when):

| command | what it does |
|---|---|
| `./mg run 246` | take the run one step on, starting the next session; first, the open pull requests of other branches with the same map |
| `./mg wait 246` | go on until the run ends or stops; in the background |
| `./mg run 9` | a zone with several maps: run all that need drawing, then the zone review; in the background (SPEC 33) |
| `./mg advance 246 --done ROLE` | the same step for sessions started by hand |
| `./mg next 246` | what comes next, and why |
| `./mg q [--count N]` | the open regeneration tickets, GitHub issues for finished maps whose files, feedback or original changed on master: compose-only first, then the lowest number, with map, age and who claimed it (SPEC 48) |
| `./mg q next N` | take the first N free jobs, side by side; in the background. All free compose-only tickets together are the first job, done as `q compose` does them. Each other job is one ticket's run, the oldest first, in a checkout of its own |
| `./mg q compose [N]` | the composing alone: claim the free compose-only tickets, compose their maps and pictures without any session, and open one pull request that closes them; in the background |
| `./mg q regen 9/3 76 [--kind K] [--why T] [--fresh] [--alternates]` | open a ticket by hand for each map (a zone: all its maps, also those never drawn), or comment on its open one. `--kind` is the work it needs: `compose-only`, `review-loop` or `full-regeneration`, and the larger one wins (its name on a line of its own in a member's comment, such as `review-loop`, asks for one too). `--why` reaches the roles and without `--kind` means full-regeneration, `--fresh` draws from nothing, but for the places of the labels |
| `./mg q regen --all`, `--type dungeon,city`, `--event abyssea` `[--except 222,9/3] [--dry-run]` | the same for finished maps, chosen by type and theme. When a change to mapgen needs it: the skill `map-generation-changes` |
| `./mg q claim 246`, `./mg q release 246` | claim one ticket and start nothing; give it back |
| `./mg q tag <pull request>` | put the label `mapgen-pr` on a pull request with maps that mapgen generated: without it their merge opens new tickets. |
| `./mg accept 246 surveyor --by WHO --why W`, `./mg reruns 246 --cap N --by WHO` | the coordinator's: accept a failed trim (`reviewer`: a review of too few cells); set how many extra rounds a failed role or step gets in a review loop |
| `./mg review 246 --by WHO` | a new review loop on a finished map; `--again` sends a reviewer that looked at too little back once more |
| `./mg feedback add 246 --role R --by WHO --id ID --kind K --text T --why W` | add a remark to a role's feedback |
| `./mg findings list\|reply\|render 246` | the map's findings |
| `./mg decide 246 --what W --why Y --by WHO` | log a decision for the editors |
| `./mg feedback 246`, `./mg stale 246` | check the feedback and status files; the roles whose inputs changed since they ran. Both list what waits for an editor's merge |
| `./mg feedback pending 246 --role R --by WHO --what WHY` | note in a role's status file that its work waits for an editor |
| `./mg feedback approve 246 --role R --by WHO --what ANSWER` | an editor's approval by hand; a merged PR needs none (SPEC 21) |
| `./mg timings 246` | times and costs |
| `./mg ui` | start the page that shows the runs (below) and print its URL; `run` and `wait` start it too |
| `./mg picture 246` | the PR's picture of the map, `renders/map.webp` in its folder, with the paper sheet that `map.svg` only links to (SPEC 47) |
| `./mg fresh 246 --by WHO` | start the map over, keeping the editors' feedback, the findings and the places of the labels (`--force`, here and for `archive`: its session is dead) |
| `./mg archive 246`, `./mg archive --sweep` | archive a run; every ended run whose map PR has merged, then prune old archives |
| `./mg stop 246` | stop a run on purpose: its session is ended and not retried. `./mg run 246` goes on. `./mg stop 9` stops a zone run |
| `./mg edit [246 9/3 ...]` | the map editor: change the labels, title, compass, signs, stencils and shapes of finished maps in the browser, and write remarks ([for editors](../../docs/map-editor.md), [for code](../../docs/mapgen/EDITOR.md)) |
| `./mg build 82`, `./mg patch 82 [--update]` | of an alternate: build its `drawing.svg` and `decor.svg` from its original and `alternate.patch`; put your edits of the two into the patch. `--update` brings in what the original changed since (SPEC 46) |
| `./mg alternates [--late]` | the alternates on `origin/master`; `--late`: only those whose original has changed since. `git fetch` first |
| `./mg config` | the settings in use on this PC, where each comes from, and who has the slots now |
| `./mg doctor [--smoke]` | what this machine lacks; `--smoke` also asks claude for an answer |
| `./mg agent-in\|agent-out 246 --role R` | one role's sandbox by hand (`run` does this) |

Data and tools:

| command | what it does |
|---|---|
| `./mg install [fonts] [rsvg] [recast]` | install what needs no administrator: the fonts for this user, from this checkout, and rsvg-convert and Recast, downloaded into `build/third_party/`, every file checked against a SHA-256 pinned in the repository (`librsvg.lock.json`, `pins/`, `downloads.py`; docs/mapgen/INSTALL.md). Without a name, all three. `--force` downloads, unpacks and builds again what is there |
| `./mg build-recast` | fetch and build Recast into `build/third_party/` (checked against a pinned SHA-256), with zig c++ or `$CXX` |
| `./mg setup 246` | setup: the steps `frame` to `brief` |
| `./mg artifacts 246` | write the map's `mapgen-artifacts/` from a run that was over before runs did that themselves; commits nothing (SPEC 34) |
| `./mg debrief 246` | ask the roles of a run that stopped and will not go on what got in their way, and close it (SPEC 34) |
| `./mg compose 246 [--preview --role R]` | `map.svg` from the roles' files, with a warning when the addon could not draw it (SPEC 41); `--preview` from a sandbox, into its `preview/` |
| `./mg title 246`, `./mg title 9`, `./mg title --finished [--dry]` | finds the place of the title on a map, on a zone's finished maps, or on every finished one, and writes `title.json`; compose the maps after it (SPEC 43). A run does it itself |
| `./mg compass 246`, `./mg compass 9`, `./mg compass --finished [--dry]` | the same for the compass and `compass.json` (SPEC 45). A few zones get none, as on the hand-drawn maps (`WITHOUT` in `compass.py`). `./mg title` does it for a map that has a compass, and a run does it itself |
| `./mg signs 51`, `./mg signs --finished [--dry]` | finds the places of the signs at four or more ways into one zone, of their box, and of the names at vortices and Maws, and writes `signs.json`; compose the maps after it (SPEC 57). A run does it itself |
| `./mg levels [9 ...] [--dry]` | works out which level each map of a zone lies on, 0 the lowest, writes it to `zone.json` and prints a table with the heights (SPEC 43). `./mg title` and a run do it for their zone |
| `./mg levels 9/2 9/6 --set 2`, `./mg levels 9/2 --auto` | sets the level of these maps by hand, which nothing changes after that, and takes it back. It names the maps that need `title` and `compose` for it |
| `./mg compose-addon 246 [--out DIR]` | what the addon draws the map from, out of `map.svg` alone: an SVG without pictures and a JSON with its labels, in the work root's `addon/`; commits nothing (SPEC 41) |
| `./mg compose --target bg-wiki 246` | the finished map as a PNG for BG-Wiki, with its vortices, Cavernous Maws, chests and coffers, in the work root's `targets/bg-wiki/`; commits nothing. `--target addon` is `compose-addon` (SPEC 56) |
| `./mg compose --target dat 246` | the finished map as a PNG in all colours and as the DAT of the game's own map window, in the work root's `targets/dat/`; commits nothing. Needs the game and [`mapdat`](../mapdat/README.md) for the DAT (SPEC 59) |
| `./mg datpack [--out DIR]` | all finished maps as map files of the game, checked, in one zip for XIPivot, by default in `build/datpack/`; commits and publishes nothing. Needs the same, and a clean checkout ([docs/dat-pack.md](../../docs/dat-pack.md), SPEC 60) |
| `./mg pack png --out DIR`, `./mg pack svg --out DIR` | all finished maps as zips to download, as pictures in all colours or as SVG without pictures, and `packs.json`; commits and publishes nothing. Needs a clean checkout, and no game. Maps named after it make a trial. `./mg pack dat --out DIR` is the same as `datpack` (SPEC 61) |
| `./mg tone 246 [--lowest H] [--main H] [--highest H] [--clear]` | the heights the floor colours run between: show them, or set them in the cartographer's drawing (SPEC 23) |
| `./mg check 246` | the report against the game map and SPEC 13's checks; it fails nothing, and a run no longer makes it by itself |
| `./mg regress` | setup and `check` on 151/1, 230, 235, 100 and 245 against `baselines.json` |
| `./mg extract -h`, `./mg trim -h` | the surveyor's tools (SPEC 16) |
| `./mg zones [<zone> ...]` | writes `zones/<zone>/zone.json` again from the client and `zones/<zone>/first-addon.json`; keeps the names, marks and types the editors gave |
| `./mg zones 85 --type dungeon [--look L] [--wade on\|off]` | the type of a zone, or of one map (`85/1`), which the style guide goes by (SPEC 37). A map takes it when it is next drawn from the start |
| `./mg cut <zone>` | gives each object of a zone to one of its maps, finds where the maps meet, and lists what an editor should look at (SPEC 32). A map's steps do it themselves when it is missing |
| `./mg cut <zone> move <hash or id> ... --to 3 --by WHO --why ...` | gives objects to another map in `zones/<zone>/geometry_patch.json`; `unmove`, and `map` / `unmap` for a map the game does not have (from 101) |
| `./mg move-names [--go]` | gives this computer's runs, caches and archives the map names of 2026-12-22 (below) |
| `./mg new-terms [--go]` | gives a branch's `zones/` files and this computer's caches the terms of 2026-12-22 (below) |
| `./mg view -h` | a perspective picture (below) |
| `./mg drawsheet 246 NAME`, `./mg texprobe 246` | a local side-by-side sheet; the texture probe of SPEC 7 |
| `./mg workdir` | print the work root |
| `./xi crop 246 0 H-8 I-9 --zoom 2 --maps texture,gamemap-overlay` | pictures of any part (SPEC 26) |
| `./xi crop ... --filter dark`, `--filter detail`, `--gamma 2` | the texture and game map in other tones, to see into dark water and banks, or ledges and paving; also on `./mg view` and `./mg extract view` (SPEC 26) |
| `./mg filters [246 ...] [--json]` | which filters the roles used, on what and how often, over all runs and archived ones |
| `./mgpy tools/mapgen/agent/svgq.py list -f FILE --box 800 900 900 1000` | the SVGs by element (SPEC 28) |
| `./mgpy -m unittest discover -s tools/mapgen/tests -t .` | the tests |

## ui: a page that shows the runs

`./mg ui` prints the URL of a page (default http://127.0.0.1:8790/) that shows every run of the work roots it knows, a board of three lanes, and below it the map picked:

- **Top: completed maps**, cards in a row, the latest in front and the others behind it with a strip showing; a run not at work (stopped, or a folder with no `run.json`) is among them with a dashed edge. A card gives the map's total time, setup and debrief included, and its reviews.
- **Middle: the maps at work**, a row each with four rectangles in the roles' order. An idle one shows its sessions' wall time and its last round (r0 is the first, then one more for each time the reviewer sent it back), or a dash when it has not run. The role at work fills the rest of the row and glows: its name, time and round, and under them its newest progress note (SPEC 29) on one line, which scrolls sideways when it does not fit, waits and starts again, and pauses under the mouse.
- **Bottom: the queue**, in the order the runs get their slots (`places.py`): a crashed session's retry first, with an orange outline, then first come, first served. A card has the colour of the role it waits for; a wait for a usage limit says when it goes on. A run between two sessions (compose, the reviewer's cells, setup) has no ticket yet and comes after those that have one.
- The title names the zones (their `zone.json`) with their number of runs, and how many slots are in use. Where the computer asks for less motion, nothing scrolls or pulses.
- **Setup and debrief** have a rectangle of their own colour before and after the roles. While it runs, setup names its step (cut, geometry, floor, texture, brief) and the debrief how many sessions answered, and how many of its copies wait for a slot (they take slots in the same line as the roles' sessions, and count among the slots in use); once over, each shows its time. A zone's cut and the zone run's debrief are on the zone review's row. A zone's map whose reviews are over is among the completed maps, and its debrief rectangle fills when the zone's debrief is done; after a zone run that failed it shows that part's time, and the next part comes with the zone run's next debrief. A map in line for its setup waits for the setup. In a narrow window the rectangle at work goes on a line of its own under the row.
- **The map picked.** Click a row or a card (`#<work root>/<zone>/<id>` links to it); the view stays on the map when its session finishes. Its state, its four roles when it has no row at work, and the run's earlier progress notes, oldest first.
- **The map.** The SVG the role at work is editing, redrawn as it changes: the surveyor's traced `walls.svg` (over the texture map), the cartographer's `drawing.svg`, the decorator's `drawing.svg` and `decor.svg` (each with its own toggle), and `map.svg` once composed. Elements added or changed since the last version flash thick and green and fade over 5 s; removed ones flash red and vanish (neither where less motion is asked for). Scroll to zoom toward the cursor and drag to pan; the zoom bar has a whole-map button. The texture map, height map, traced walls and the grid can be turned on.
- **Timeline.** It lies under the map and holds every version the server saw of those files, of all its roles, oldest left, coloured by role. Drag it, step with the arrow keys or press Play to replay them with the same highlights. Live goes back to the newest.
- **Pictures.** The crops, previews and camera views in the sandboxes' `views/` and `preview/`, newest first and large beside the map (mg's cut of the reviewer's cells is left out). A picture deleted on disk drops out. Clicking a picture whose sidecar, name or cell gives a box zooms the map to that box; so does a finding's cell.
- **Findings** raised, closed and reopened per review, then the run's warnings and decisions.

It reads the run folders and writes only `<run>/history.jsonl`: every 2 s it looks at those SVGs of each run that has not ended and keeps each new version, LZMA-packed, mostly as line edits of the one before. The timeline goes with the run when it is archived. The page's one action extracts an archived run back into `runs/`, refused while the map has a run there.

There is one server per machine. The first `mg run` or `mg wait` starts it in the background and prints the URL. It stops 15 minutes after no run is at work, and `mg ui` starts it again. Every checkout that starts it or finds it running adds itself to `/tmp/remapster-ui.repos`, so runs from all work roots show up. It binds to localhost; set `uiBind` to `0.0.0.0` to reach it from another machine. The page has no login, so do that only in a network you trust. Its log is `/tmp/remapster-ui.log`. It never serves anything under `addons/remapster/img/maps`, an `art.*` file, a `ref/` folder, or anything outside the run folder, the map's cache and its `zones/` folder. The SVGs it draws inline lose their scripts and event attributes first.

To try the page without a role at work, run `./mgpy -m tools.mapgen.tests.demo_ui 20`: a rehearsal run on a made-up map, where each fake session takes 20 s while it edits its SVG a step at a time and leaves pictures. It uses the server of this checkout's `uiLock`, so set `uiLock` and `uiPort` in `local.settings.json` to keep it off the machine's own server.

## Data steps

Each needs the ones before it; `frame` alone resets what later steps add to `frame.json`.

| step | what it makes |
|---|---|
| `frame` | the map's frame and scale |
| `collision`, `bake`, `reach` | the collision, Recast's walkable spans for the zone and each room, and what is reachable, by level and piece |
| `features` | the RID boxes and markers, zone-line destinations, exit ornaments |
| `walkable`, `heights` | the floor, rooms, unreached and water pieces and their edges; the height maps |
| `barriers`, `drops` | for the brief: rock faces and thin walls that the walkable floor runs across, and drops that people cannot walk back up (SPEC 52) |
| `stops` | the unseen walls, and the drops people cannot get back up, from a simulated walker (SPEC 53) |
| `reachable` | the part of the walkable floor that people get to from the exits, from the same walker (SPEC 54) |
| `render`, `texture` | the top-down views and level cuts; the texture maps |
| `refs` | the game map and its shift against the data |
| `brief` | the facts and feedback the cartographer reads |

## Wall lines

`extract` traces the wall lines the cartographer starts from (`walls.svg`, SPEC 30) with two tracers, both on every trim:

- **city-wall-tracer**, for built walls: exact lines, where a floor and a wall of the game's geometry meet.
- **ray-tracer**, for natural walls and cliffs: lines through the points that rays hit, sent out from the edge of the walkable floor. Where the zone's data has water, it adds the **shore**: where the ground meets the water (`data-kind="shore"`).

A wall that several trims show is in `walls.svg` once; `data-also` names the other trims that have it.

A trim in `trim.json` may change how, in its optional `tracing` object; the defaults do for most maps. `./mg trim -h` lists the settings (those that begin with `city_` are the city-wall-tracer's, the others the ray-tracer's), `./mg extract walls 246 --preview --trim L0 --try waist_yalm=0.6` tries one without saving it, and `./mg trim 246 set L0.tracing.waist_yalm 0.6` saves it.

## Where things go

- **Committed**, in `zones/<zone>/<id>/` ([`zones/README.md`](../../zones/README.md)): the data files, `trim.json`, `drawing.svg`, `decor.svg`, `labels.json`, `title.json`, `compass.json`, `signs.json`, `map.svg`, `renders/map.webp`, `<role>.feedback.json` (the editors'), `<role>.status.json`, `<role>.history.json`, `findings.json`, `reports/<role>.md`, `mapgen-artifacts/`. An alternate has `alternate.patch` in place of `drawing.svg` and `decor.svg` ([SPEC 46](../../docs/mapgen/SPEC.md)). Also the `generated` section of `zones/<zone>/<id>/ornaments.json`, and per-map settings in `zones/<zone>/<id>/settings.json` (`params`; `seeds`, more places from which setup looks for walkable floor; `block`, boxes that nobody walks through; `sea_as`, the map whose pattern of the sea this one takes; `hidden`, ids `compose` hides).
- **`<cache>`**, rebuilt from the DATs: texture maps, game map, collision, bake, heights, renders and the replay of `trim.json` (`extract/`).
- **`<run>`**: the sandboxes, `run.json`, `sessions/`, `brief.md`, `check/`, `review/`, `pr/`, `maps/`.

Renders and decoded images are Square Enix data: they stay in the work root, never in git or on GitHub. `collision.py` and `mmb.py` are GordianXI-derived (MIT) and Recast (Zlib) is fetched at build time: [`THIRD_PARTY.md`](THIRD_PARTY.md).

The tests write into a temporary work root. Those that need `rsvg-convert`, OpenGL, Recast, the game or an older commit skip without it.

## After an update: the names of 2026-12-22

A map's folders are now `<zone>/<id>` with the game's number, not `<zone>/map<N>`. Git moves `zones/`. Your own runs, caches and archives are not in git, so each computer moves them once:

1. Let running maps finish, or stop them (`./mg stop <map>`). Then `git pull`, in every worktree you still use.
2. `./mg move-names` shows what it would rename. It changes nothing.
3. `./mg move-names --go` does it. It refuses while a run, an archiving or a heavy step is at work. Nothing is deleted; if it stops half way, run it again. A folder it cannot place stays where it is and is listed.
4. If the page with the runs was open, stop it as the command says; the next `./mg run` or `./mg ui` starts the new one.

Until then `mg` does not see the old folders, and says so when a map has some. A branch from before the move still uses the old names: merge `master` into it first.

## After an update: the terms of 2026-12-22

Commands, files and settings got their [official terms](../../.claude/skills/remapster-terminology/SKILL.md). The old commands are gone (`mg notes` is `mg feedback`, `mg all` is `mg setup`). Git changes `zones/`. The rest each computer does once:

1. Let running maps finish, or stop them. Then `git pull`, in every worktree you still use.
2. In `local.settings.json` rename `owner` to `editor`, `ownerName` to `editorName` and `ownerEmail` to `editorEmail`, where you have them. `./mg doctor` names an old key that is left.
3. `./mg new-terms` shows what it would change in `zones/` and in the caches, `./mg new-terms --go` does it. On an up-to-date `master` only the caches are left. Without it nothing breaks, but the next command makes the pictures of every map's trims again.
4. On a map's branch from before the change: merge `master` first, then `./mg new-terms --go`, then commit.
5. If the page with the runs was open, stop it; the next `./mg run` or `./mg ui` starts the new one.

Old runs and archives still open. One thing is no longer shown: a debrief of a run that was still open at the change has no report of its roles.

## view: a perspective picture from a spot on a map

`./mg view <zone> <map> --at X,Y|CELL --yaw DEG [--pitch DEG] [--fov DEG] [--size WxH] [--level Ln | --height YALMS] [--out PATH]` renders the map's FULL textured geometry (every placed mesh of it, roofs and overhangs included, not the trims of `extract`; sky meshes left out) through a perspective camera, with `texture`'s render state (vertex colour x 2 x texture, alpha test, blended submeshes drawn last), the depth test and no cut. In a zone with several maps it shows the map's own geometry; `--of zone` shows the whole zone's, `--of 3` map 3's. Use it to see what the maps flatten: a wall against a low edge, what is under an overhang, a ledge against a ramp, which way stairs run, stacked levels.

- `<zone> <map>`: `246 0` (or `246/0`); the map's `frame.json` turns its pixels into world coordinates.
- `--at X,Y`: pixels of the map's 2048 x 2048 drawing (x right, y down; map units x 4), as in `drawing.svg`. Or a cell (`H-8`) or sub-cell (`H-8/b3`): its middle.
- `--yaw`: degrees clockwise from the map's top: 0 looks up the map (north on the drawing), 90 right, 180 down, 270 left.
- `--pitch`: degrees, 0 level, negative looks down (-90 straight down, the map's top at the picture's top, as the texture map), positive up. Default 0.
- `--fov`: the horizontal field of view in degrees (default 90); the vertical one follows from `--size` (default 1024x768).
- The camera stands 1.5 yalms over the lowest walkable floor at the pixel: the lowest of the level height rasters (`<cache>/heights/L<k>.npy`, else the committed `heightmap.L<k>.webp`) and the bake's reached floor spans there (`nav/`), which also hold a room under a walkway of the same level. `--level Ln` stands on level n's floor as its height map shows it (the level's top floor there; in a room, which the height maps leave out, the bake's floor of a room of that level); `--height` sets the camera's own height in yalms (world up, the height maps' units) and is needed where no walkable floor lies under the pixel (the error names the nearest floor). The command prints every floor at the pixel.
- `--filter dark|detail`, `--gamma`, `--brightness`, `--contrast`, `--saturation`, `--local-contrast`: other tones for the picture (SPEC 26); its name, sidecar and bottom line say so.
- Output: `<work root>/runs/<zone>/<id>/views/view_<X>_<Y>_yaw<..>_pitch<..>_<low|Ln|h..>.png` and a `.json` sidecar with the camera, the floors at the pixel and the timings; `--out` may name another PNG outside the repository (inside it only under the work root); in a sandbox it must be in its `views/` or `scratch/`, and a relative one is the sandbox's. The renders are Square Enix data: never commit them or attach them to GitHub.
- Speed: the first view of a map decodes the zone and sub-area DATs into `<cache>/scene.pkl` (the untrimmed scene `extract` caches too, keyed by the zone and sub-area DATs), about 1 s on 245 and 246; after that a view takes about half a second plus Python's start.
- Limits: there is no sky, fog or lighting beyond the vertex colours: where no mesh is (the open dock pits of 246, past the zone's edge) the picture shows a flat sky colour; blended surfaces (water, decals) are drawn in texture order, not back to front; faces are not culled, so a camera inside a wall sees through it. A pixel at a room's edge can put the camera in its wall: move it a few pixels in.
