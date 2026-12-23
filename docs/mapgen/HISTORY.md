# History of the map pipeline

How the pipeline got to where it is, what was tried, and why things were changed or dropped. [SPEC.md](SPEC.md) says how it works now; this file says how it came to be. Where the two differ, SPEC is right.

Written 2026-12-20 by Bev, the bot that runs the pipeline. 2026-12-16 onwards is from Bev's own notes and sessions. Earlier parts are from the commits, pull requests and reports of the time, and from remy, the bot that ran the project then. Dates are local (US Central). "The owner" is Akaden.

## In short

| when (2026) | what | what it taught |
|---|---|---|
| 12-13 and 12-14 | Addon fixes, ornament survey, icon gatherers, draft style sheet (#1 to #7) | The game's own data can place much of what was placed by hand |
| 12-14 | Spec v1, Lower Jeuno attempt 1 | A traced walkable area is not a map |
| 12-15 | Spec v2, attempts 2 to 4 | An agent should draw, and from pictures, not vectors |
| 12-15 | Surveyor, cartographer, decorator; Lower Jeuno approved (#8) | Bad pictures make bad drawings; split the work |
| 12-15 and 12-16 | First runs of three more cities (#9 to #11) | Checks that name one fault at a time never converge |
| 12-17 | The reviewer, 2048 px canvas, one picture command (#26 to #33) | Somebody has to look at the finished map |
| 12-18 | San d'Oria from scratch (#34), its audit (#35 to #38), two attempts at a wall tracer | Most of the time goes into things a tool could do |
| 12-19 | Wall lines from the textured geometry (#39), four cities from scratch (#40, #41, #43, #44) | The pipeline works, but its rules get in its own way |
| 12-19 and 12-20 | Checks removed, new tools and loop (#46 to #76), new role skills (#77) | "Flexibility, not rigidity will win us usable maps" |

## The aim

In the owner's words: "The ideal is an svg version of the in-game map + some enhancements (eg: mapping unmapped areas, shading for height, additional/enhanced decorations, more/less labels depending on the map)."

Two maps are easy to mix up:

- **The game's map** is the composition to follow. Every role but compose works with it in view.
- **Spalose's hand-drawn map** shows how good the result should be. It is only for validating the process. No agent sees the one for the map it draws. The gallery is the one exception: examples of the style, taken from other zones.

## Before the pipeline

Maps were in the plan from the start. The project was to revive the addon with Spalose drawing, place NPCs and icons automatically (the biggest time sink the last time), and finish the missing maps by generating SVGs from the game's data.

A proof of concept drew Castle Oztroja map 1 from the collision mesh, with 94% of it within 4 px of the hand-drawn walls. A survey of 22 maps then rated 12 good, 7 usable, 2 poor and 1 failed. Lower Jeuno (245) was one of the poor ones. The owner chose it for the first run, as "a challenging first attempt to suss out any problems".

Some early choices still hold:

- **Pictures from above are rendered offline** from the game's files. The first idea was to stitch screenshots from a game client.
- **We bake our own walkable area.** LandSandBoat's ready-made meshes are GPL-2.0.
- **Recast and the borrowed decoders are build tools.** They make data and are never shipped.
- **Height maps are 8-bit.** They did not need more.

## 12-14: tracing the walkable area (spec v1)

The first design was mostly scripts. It baked a walkable area from the collision mesh with Recast, took its outline, and had an agent only choose the styling. [SPEC-v1.md](SPEC-v1.md) describes it.

Attempt 1 ran from end to end, and the map was in the right place. It did not look like a map: every nook of the collision mesh had become a wall, so streets that should have ruled edges were ragged. The owner: "The trace of every nook and cranny was what I was afraid of using the walkable path as a starting point. I think we should start with a blank canvas and the agent should have to draw the map free-hand".

**Kept from it:** the data stages (frame, collision, bake, levels, doors, exits, heights) are still the base of every run.

## 12-15: an agent draws (spec v2)

Spec v2 turned it round: scripts measure, an agent draws on a blank canvas, and a checker (`drawcheck`) holds the drawing to the data.

- **Attempt 2** passed every data check and still did not look right. The agent had been given the walkable area as vectors, so it wrote a script that simplified them. The walls were the mesh again, only smoother.
- **Attempt 3** took the vectors away, at the owner's suggestion, and kept the walkable area for checking only. The agent got a texture map, a height map and the game's map, plus a gallery of examples. Now it ruled long straight walls. This is the biggest single step in the project's history, and it still holds: **the roles draw from pictures**.
- **Attempt 4** fixed crossbars, channels and labels. The owner's review then found five faults, among them missing shops and no fountain. Most came from the pictures, not the drawing: one fixed height cut was hiding floor under roofs and upper storeys.

So the work was split up, in the owner's order: first make good pictures, then draw the floor, then decorate, with a person's review after each.

- The **surveyor** removes the geometry that hides floor.
- The **cartographer** draws floors and walls.
- The **decorator** adds landmarks, labels and, at that time, stairs.

With the surveyor's pictures, the share of walkable floor that shows went from 93.4% to 98.9%, and every room came through. The next drawing had 85% of its walls within 4 px of Spalose's, against 67% for attempt 4. Lower Jeuno was approved on 12-15, after one label was corrected, and merged with #8. The same day brought notes files for people's wishes, role skills, sandboxes for each role, and approval by merging the map's pull request.

## 12-15 and 12-16: three more cities

Port Jeuno (246), Southern San d'Oria (230) and Bastok Markets (235) were stress tests.

- **246** finished.
- **230 and 235** failed the cartographer three times each and stopped there. The drawings were close; `drawcheck` would not pass them.

These were tests of the process, not maps to keep. All three pull requests (#9 to #11) were closed and their tool fixes merged one by one (#12 to #20). Later runs replaced the maps. An audit of the sessions found:

- 88 to 94% of an agent's time was the model writing, mostly working out polygons point by point in its head.
- `drawcheck` named only the worst spot. Fixing it made the next one appear.
- A failed attempt started again from nothing.
- One agent found it could run `agent-out` as a free check, and did so about 17 times.

#21 answered these: every problem listed, retries that go on from the last attempt, `measure` to trace outlines, and tracing allowed. #22 gave the water to the decorator, set the height tone from the main floor, and stopped counting ship decks as floor. #23 moved renders and run folders out of the repository into a work root.

The queue for many maps ("phase 2", `SPEC-queue.md`, #25) was specified then. It was never built, and on 2026-12-22 Akaden dropped the plan: much of it had come about in another way, and a new one waits until some real maps have run. The old text is in git (648f235b).

## 12-17: clearer roles, and a reviewer

The owner looked at 230 and saw agents spending their time on the wrong things: door posts, signs, counters, shadows. The decisions of that day:

- **The cartographer draws walls and floors only.** Rooms are left empty. "Ledges" means cliff edges and walkways with a sudden drop, not door posts.
- **No automatic drop shadows.** Height tone stays.
- **Labels are the decorator's.**
- **People's notes are plain instructions**, not a system that checks them.
- **Every existing map is redrawn under the current rules**, so new rules need no exceptions for old maps.

The drawings moved to a canvas of 2048 px with named pieces grouped by area (#31), and one command, `ximap`, made every picture (#32).

The **reviewer** joined as the fourth role (#33). It reads the finished map cell by cell. Its findings go to the earliest role that has one, and then every later role runs again. The limit was three reviews.

## 12-18: San d'Oria again, and its audit

230 ran from scratch with the reviewer. It finished, and the owner's own notes went through a second loop on the same pull request (#34). An audit of the run led to #35 to #38:

- `svgq`, so that agents stop writing their own SVG scripts
- `mg advance`, which moved a run on by one command
- the `mg`, `mgpy` and `xi` wrappers
- review pictures made in about a quarter of the time
- notes whose positions keep their units; a position in pixels had been read as map units

## Finding the walls: what was tried

Drawing walls by hand was the slowest part, so four ways to give the cartographer lines were tried between 12-17 and 12-19.

| try | source | result |
|---|---|---|
| Line extractor | the game's map image | **Rejected.** It found most lines on 35 city maps, but rounded sharp corners and wobbled on straight walls |
| Cartographer's tracer | floor edges in the height maps; the texture map tells built floor from natural | **Paused.** Good on plain streets after two rounds, a jumble in crowded places such as the Tanners' Guild |
| Geowalls | edges of the walkable mesh, adjusted to collision faces; improved by agents against a score | **Stopped** after two rounds. The score rose, the lines did not get good |
| Textured geometry (`geolines`) | where floor-like and wall-like faces meet in the visible meshes | **In use** since #39 |

**Why geowalls failed is worth remembering.**

- **The score was wrong.** It measured how much of the drawn line lay near the lines of the game's map. Drawing the same wall twice raised it, so the first round's best versions were tangles. The second round punished duplicates and crossings. The tangles went, but lines were still jagged and broken.
- **The start was wrong.** The owner had asked for walls from the geometry. The handoff, written by Bev, suggested starting from the walkable floor, and nobody caught it until the owner asked where the lines came from: "the navmesh is a terrible starting place".

The third round started again without a score. A line is where floor-like geometry meets wall-like geometry. Lines are kept or dropped, and moved only to join ends and square corners. The results were judged by eye. They scored lower than geowalls, and the owner picked them at once: "WAY better than the others and a great starting point for the cartographer."

The tracer gives lines, not a drawing. It has strays and misses some bridge edges, and the cartographer decides what stays.

## 12-19: four cities from scratch

Lower Jeuno, Port Jeuno, Southern San d'Oria and Bastok Markets ran on the new wall lines, each with three reviews.

| map | wall time (min) | findings | pull request |
|---|---|---|---|
| 246 Port Jeuno | 115 | 18 | #40 |
| 245 Lower Jeuno | 150 | 20 | #41 |
| 235 Bastok Markets | 146 | 36 | #43 |
| 230 Southern San d'Oria | 195 | 33 | #44 |

The owner found Port Jeuno "VERY VERY close" and Lower Jeuno "definitely a step backward".

**These runs are not a clean comparison.** The owner's notes were set aside for the from-scratch runs: 245 never saw its notes, and 230 and 235 got theirs back in the middle of the run. That change during a run was the coordinator's mistake. Two rules come from it: people's notes are permanent, and **a run is an experiment that is never changed once it has started**.

The debriefs of the four runs agreed on the causes:

- About 20% of the time went into fighting checks and starting sessions cold.
- The rule "never move a traced line" kept bad lines and grew stubs beside them.
- Reviewers without a memory changed their minds from one review to the next.
- The coordinator's own hints caused new faults.
- The fixes after the last review were seen by nobody.

## 12-19 and 12-20: fewer rules, better tools

The owner's answer was "Flexibility, not rigidity will win us usable maps."

**Removed**
- `drawcheck` and `decorcheck`. The surveyor's cover is the only gate left.
- Stairs and door symbols. The game's maps have none. The data for them is kept, and rooms still open at their doors.
- The rule against moving traced lines.
- The owner's approval of the floorplan in the middle of a run.

**Changed**
- Every role, the reviewer too, keeps one session and one folder for the whole run.
- Up to eight reviews. A run is done when a review leaves nothing medium or worse open.
- Findings live in one file with their history, `findings.json`, and reach the roles word for word.
- `mg run` and `mg wait` drive the whole loop. `mg fresh` starts a map over and keeps people's notes.

**Added:** editing, label, measuring, review and surveyor tools; a 3D view from any place on a map (#42); and traced lines that keep their ids from `walls.svg` into the drawing.

This was built from a plan the owner approved, as about 30 pull requests in under a day by several agents at once (#46 to #76). Two lessons from the building:

- **Test a pull request merged onto the current master.** #47 and #48 each passed alone and broke master together.
- **Memory is the limit on parallel work.** Too many agents and a tracer that needed too much memory stopped sessions more than once.

Then the role skills were written again from nothing (#77). They had grown by patches until they were long and disagreed with themselves: 834 lines became about 410. A trial run was started before this and stopped by the owner, since its skills were about to be replaced.

## Where it stands on 2026-12-20

- The new loop has run from start to end on both Jeuno maps with stand-ins for the agents.
- The first real runs on the new tools and skills, 246 and 245, started on 12-20. Their result is not part of this file yet.
- Still to come: the other cities again, then field, dungeon and multi-floor maps, and the queue of phase 2.

## What has held up

1. Agents draw from pictures. Given vectors, they process the vectors.
2. When a drawing is wrong, look at its pictures first.
3. One job per role. Time and quality were lost whenever a role worked on another's part.
4. Tools that help beat checks that refuse.
5. Passing a check, or scoring well, is not the same as looking right. A person's eye has decided every turn in this history.
6. Change nothing during a run. Stop it, fix it, start over.
