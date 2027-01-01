# History of mapgen

How mapgen got to where it is, what was tried, and why things were changed or dropped. [SPEC.md](SPEC.md) says how it works now; this file says how it came to be. Where the two differ, SPEC is right.

Written 2026-12-20 by Bev, the bot that runs mapgen, and continued on 2026-12-23. 2026-12-16 onwards is from Bev's own notes and sessions. Earlier parts are from the commits, pull requests and reports of the time, and from remy, the bot that ran the project then. Dates are local (US Central). Numbers such as #185 are pull requests of the old repository, which is not public; the same numbers in this one are something else. Akaden and Spalose are editors of Remapster.

The parts up to 12-20 keep the words of their time. "The pipeline" is mapgen now, "notes" are feedback, the surveyor's "layers" are trims, and the "data stages" are setup.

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
| 12-20 and 12-21 | First runs on the new skills, 15 maps (#79 to #103), and three rounds of fixes | A second review nearly always comes from something a tool or the brief showed wrongly |
| 12-21 | The ray-tracer beside the city-wall-tracer (#105, #119); the first outdoor maps (#108, #112) | Natural ground needs a tracer of its own |
| 12-21 and 12-22 | Slots, retries, waiting for usage limits (#116, #120), the watch page (#85 to #124) | Many runs at once need a queue, not a person |
| 12-22, the night | Speed work, 14 city maps drawn again, three zones with several maps (#122 to #162) | What is not in a role's pictures can still be in the game |
| 12-22 | Role history and debrief (#166), folders, terms, style guide (#170 to #172) | What only one of us knows has to be in the repository |
| 12-22 and 12-23 | mapgen on Windows (#173 to #184); Rabao drawn there (#185) | It runs there, once locks, files and processes are handled the Windows way |

## The aim

In Akaden's words: "The ideal is an svg version of the in-game map + some enhancements (eg: mapping unmapped areas, shading for height, additional/enhanced decorations, more/less labels depending on the map)."

Two maps are easy to mix up:

- **The game's map** is the composition to follow. Every role but compose works with it in view.
- **Spalose's hand-drawn map** shows how good the result should be. It is only for validating the process. No agent sees the one for the map it draws. The gallery was the one exception until 2026-12-31: examples of the style, taken from other zones.

## Before the pipeline

Maps were in the plan from the start. The project was to revive the addon with Spalose drawing, place NPCs and icons automatically (the biggest time sink the last time), and finish the missing maps by generating SVGs from the game's data.

A proof of concept drew Castle Oztroja map 1 from the collision mesh, with 94% of it within 4 px of the hand-drawn walls. A survey of 22 maps then rated 12 good, 7 usable, 2 poor and 1 failed. Lower Jeuno (245) was one of the poor ones. Akaden chose it for the first run, as "a challenging first attempt to suss out any problems".

Some early choices still hold:

- **Pictures from above are rendered offline** from the game's files. The first idea was to stitch screenshots from a game client.
- **We bake our own walkable area.** LandSandBoat's ready-made meshes are GPL-2.0.
- **Recast and the borrowed decoders are build tools.** They make data and are never shipped.
- **Height maps are 8-bit.** They did not need more.

## 12-14: tracing the walkable area (spec v1)

The first design was mostly scripts. It baked a walkable area from the collision mesh with Recast, took its outline, and had an agent only choose the styling. [SPEC-v1.md](SPEC-v1.md) describes it.

Attempt 1 ran from end to end, and the map was in the right place. It did not look like a map: every nook of the collision mesh had become a wall, so streets that should have ruled edges were ragged. Akaden: "The trace of every nook and cranny was what I was afraid of using the walkable path as a starting point. I think we should start with a blank canvas and the agent should have to draw the map free-hand".

**Kept from it:** the data stages (frame, collision, bake, levels, doors, exits, heights) are still the base of every run.

## 12-15: an agent draws (spec v2)

Spec v2 turned it round: scripts measure, an agent draws on a blank canvas, and a checker (`drawcheck`) holds the drawing to the data.

- **Attempt 2** passed every data check and still did not look right. The agent had been given the walkable area as vectors, so it wrote a script that simplified them. The walls were the mesh again, only smoother.
- **Attempt 3** took the vectors away, at Akaden's suggestion, and kept the walkable area for checking only. The agent got a texture map, a height map and the game's map, plus a gallery of examples. Now it ruled long straight walls. This is the biggest single step in the project's history, and it still holds: **the roles draw from pictures**.
- **Attempt 4** fixed crossbars, channels and labels. Akaden's review then found five faults, among them missing shops and no fountain. Most came from the pictures, not the drawing: one fixed height cut was hiding floor under roofs and upper storeys.

So the work was split up, in Akaden's order: first make good pictures, then draw the floor, then decorate, with a person's review after each.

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

Akaden looked at 230 and saw agents spending their time on the wrong things: door posts, signs, counters, shadows. The decisions of that day:

- **The cartographer draws walls and floors only.** Rooms are left empty. "Ledges" means cliff edges and walkways with a sudden drop, not door posts.
- **No automatic drop shadows.** Height tone stays.
- **Labels are the decorator's.**
- **People's notes are plain instructions**, not a system that checks them.
- **Every existing map is redrawn under the current rules**, so new rules need no exceptions for old maps.

The drawings moved to a canvas of 2048 px with named pieces grouped by area (#31), and one command, `ximap`, made every picture (#32).

The **reviewer** joined as the fourth role (#33). It reads the finished map cell by cell. Its findings go to the earliest role that has one, and then every later role runs again. The limit was three reviews.

## 12-18: San d'Oria again, and its audit

230 ran from scratch with the reviewer. It finished, and Akaden's own notes went through a second loop on the same pull request (#34). An audit of the run led to #35 to #38:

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
- **The start was wrong.** Akaden had asked for walls from the geometry. The handoff, written by Bev, suggested starting from the walkable floor, and nobody caught it until Akaden asked where the lines came from: "the navmesh is a terrible starting place".

The third round started again without a score. A line is where floor-like geometry meets wall-like geometry. Lines are kept or dropped, and moved only to join ends and square corners. The results were judged by eye. They scored lower than geowalls, and Akaden picked them at once: "WAY better than the others and a great starting point for the cartographer."

The tracer gives lines, not a drawing. It has strays and misses some bridge edges, and the cartographer decides what stays.

## 12-19: four cities from scratch

Lower Jeuno, Port Jeuno, Southern San d'Oria and Bastok Markets ran on the new wall lines, each with three reviews.

| map | wall time (min) | findings | pull request |
|---|---|---|---|
| 246 Port Jeuno | 115 | 18 | #40 |
| 245 Lower Jeuno | 150 | 20 | #41 |
| 235 Bastok Markets | 146 | 36 | #43 |
| 230 Southern San d'Oria | 195 | 33 | #44 |

Akaden found Port Jeuno "VERY VERY close" and Lower Jeuno "definitely a step backward".

**These runs are not a clean comparison.** Akaden's notes were set aside for the from-scratch runs: 245 never saw its notes, and 230 and 235 got theirs back in the middle of the run. That change during a run was the coordinator's mistake. Two rules come from it: people's notes are permanent, and **a run is an experiment that is never changed once it has started**.

The debriefs of the four runs agreed on the causes:

- About 20% of the time went into fighting checks and starting sessions cold.
- The rule "never move a traced line" kept bad lines and grew stubs beside them.
- Reviewers without a memory changed their minds from one review to the next.
- The coordinator's own hints caused new faults.
- The fixes after the last review were seen by nobody.

## 12-19 and 12-20: fewer rules, better tools

Akaden's answer was "Flexibility, not rigidity will win us usable maps."

**Removed**
- `drawcheck` and `decorcheck`. The surveyor's cover is the only gate left.
- Stairs and door symbols. The game's maps have none. The data for them is kept, and rooms still open at their doors.
- The rule against moving traced lines.
- Akaden's approval of the floorplan in the middle of a run.

**Changed**
- Every role, the reviewer too, keeps one session and one folder for the whole run.
- Up to eight reviews. A run is done when a review leaves nothing medium or worse open.
- Findings live in one file with their history, `findings.json`, and reach the roles word for word.
- `mg run` and `mg wait` drive the whole loop. `mg fresh` starts a map over and keeps people's notes.

**Added:** editing, label, measuring, review and surveyor tools; a 3D view from any place on a map (#42); and traced lines that keep their ids from `walls.svg` into the drawing.

This was built from a plan Akaden approved, as about 30 pull requests in under a day by several agents at once (#46 to #76). Two lessons from the building:

- **Test a pull request merged onto the current master.** #47 and #48 each passed alone and broke master together.
- **Memory is the limit on parallel work.** Too many agents and a tracer that needed too much memory stopped sessions more than once.

Then the role skills were written again from nothing (#77). They had grown by patches until they were long and disagreed with themselves: 834 lines became about 410. A trial run was started before this and stopped by Akaden, since its skills were about to be replaced.

## 12-20 and 12-21: the first runs on the new skills

Port and Lower Jeuno came first, then Southern San d'Oria and Bastok Markets. Time from start to end, in minutes:

| map | 12-19 | 12-20 | 12-22 |
|---|---|---|---|
| 246 Port Jeuno | 115 | 22 | 16 |
| 245 Lower Jeuno | 150 | 34 | 22 |
| 235 Bastok Markets | 146 | 71 | 32 |
| 230 Southern San d'Oria | 195 | 57 | 22 |

**This is no clean comparison either.** Skills, tools and rules changed together between the first two columns. Before the third the roles also got a newer model. And fewer findings on 12-20 did not prove a better map: the reviewer had looked at less.

### The reviewer that has to look at every cell

The debriefs showed that the reviewer said it had looked and had not. On Lower Jeuno it logged all 34 cells as opened, then opened the detail pictures of four. Since #81 mg counts, in the session's transcript, which pictures were really opened. If cells are missing, the same review goes back once with the list. After that 90% is enough; with less, the run stops for the coordinator.

This has two limits:

- **Memory.** In both next runs the second review reached about 370,000 tokens and was compacted in the middle. Twelve cell pictures dropped out of its memory and still counted. On Bastok Markets its remarks then described the wrong place. Now only pictures read since then count, and the reviewer is compacted much later (#87).
- **Judgement.** Looking is not noticing. On Upper Jeuno the reviewer saw that a gatehouse was missing and called it fine.

### What caused the extra rounds

Eleven more maps followed: Bastok Mines, Port Bastok, Northern San d'Oria, Upper Jeuno and Ru'Lude Gardens, then Aht Urhgan Whitegate, Al Zahbi, Port San d'Oria and three in Windurst. Each run had its debrief, and they agreed: nearly every extra round came from something a tool or the brief could have caught or had hidden.

- **The brief was wrong.** It told the roles of Northern San d'Oria to draw water as floor. On Port Windurst it left the river out.
- **The answer was in the output, too far down.** Roles cut long output short, and the warnings went with it. Tools now say the verdict first (#97), and the list of drops starts with the tallest beside walked floor, not the longest (#115).
- **A script did in bulk what needs a look.** On Southern San d'Oria the cartographer walled every free floor edge, 85 walls, and shut an exit.

The fixes report and offer; they do not block. Of the last six maps two were done after a single review, for the first time.

**The walkable floor came back as an input** (#95), at Akaden's wish. Attempt 3 had taken it away, because the agent only simplified it. Now every role gets it to tell walkways from decoration. Most cartographers build their floor from it. It helped on Al Zahbi. On Windurst Waters the shores followed its outline and not the bank. It says where floor is, not where a line belongs.

**Low maps lost their height tone** (#113). Eight yalms on Whitegate had the same range from dark to light as 37 on Xarcabard. Akaden set a minimum range of about 120 yalms. Every city but one now comes out in one tone. The price: the sunken yard in Upper Jeuno no longer looks lower than the street.

## 12-21: walls on natural ground

On Windurst the traced lines were of little use. Akaden saw that "the natural-ish wall-ish lines aren't being generated by the tracer ... or it's a bunch of disconnected lines". The cause: a natural bank turns over through faces of 35° to 60°, which the tracer counted as neither floor nor wall.

| try | idea | result |
|---|---|---|
| Simpler geometry | smooth the small jogs away before tracing | **Rejected.** The slope is the bank itself, so it stays. In a town the wall lines broke |
| Rock tracer | the outline of the floor's faces, where the ground rises or falls beyond it | **Dropped.** More loose ends than the rays |
| Slope band | take the 35° to 60° faces as the bank | **Dropped.** More loose ends, and lines across walkable floor |
| Ray-tracer | from the walkable floor, look level at waist height for walls, and down for cliffs | **In use** since #105 |

The rays were Akaden's idea. They start from the walkable floor, as the rejected geowalls did, but the floor only says where to stand. Every point of a line is a hit on the real geometry.

The older tracer, called the brick tracer while this was built, is now the **city-wall-tracer**. Its lines are exact, so both run on every trim and their lines are joined.

**The score had another job this time.** Nobody climbed it. It compared each version with finished drawings and showed which walls a change would lose. The choice was made from pictures side by side.

A later round (#119) traced shores at the height of the water, kept cliffs that lean over their foot, and left one copy of a wall that two trims show. On 18 finished maps the share of the drawing near a traced line went from 78.1% to 81.5%, with 5,582 lines instead of 9,688. Cliffs far from any walkable floor are still drawn by hand.

The first two outdoor maps, Xarcabard and Beaucedine Glacier, showed what towns had hidden. Their textures are stored in tiles, which the picture command could not read, so both were reviewed without the larger pictures (mended in #118).

## 12-21 and 12-22: many runs at once

Until then somebody had to start the runs so that the computer could bear them, and start them again when they broke.

- **Slots.** At most four sessions work at once on a computer, over all runs; the number is a setting. The others wait their turn, first come, first served (#116).
- **Retries.** A crashed session starts again by itself, up to three times, in the same session and sandbox.
- **Usage limits.** A run that meets one waits for the reset and goes on (#120).
- **The watch page** began on 12-20 as a view of the runs (#85). It then got the drawing as it grows, with a timeline to replay (#94), and a line a minute on what a role is doing (#104). Since #124 it shows many maps at once, after a sketch by Akaden.

The first real test of the retries was our own fault. Three sessions died that night because the clean-up of a test killed every session it found on the computer (#139). All three went on by themselves.

## The night of 12-22

For that night Akaden gave Bev the permission to merge and run until 6:00, with remy's help. By then 21 pull requests were merged, 28 maps of three zones and 11 city maps were drawn, and three more were finishing. The maps waited for Akaden's eye in the morning.

**Speed.** Each slow step was measured first, then changed, then compared: the output had to be the same. The wall tracers and the texture step now take half their time or less, and the floor steps about half the processor time. The largest loss was no slow step at all. In Castle Oztroja the maps waited 112 minutes, summed, for the lock on heavy steps, more than half of it before small steps that did not need it. Those have their own lock now (#144).

**Fourteen city maps were drawn again.** Each took 14 to 34 minutes, against 27 to 79 before, and eight needed only one review.

**The lost bridge.** Port Windurst came back without its upper bridge, and nobody had raised it:

- The surveyor's trim cut it away. The cover passed, because nobody can walk to that bridge.
- The cartographer saw it on the game map, found only water in its pictures and left it out.
- The decorator and the reviewer took over that reason: "the data has only water there".
- The earlier trim had a line that kept the bridge, with the reason. Starting over had removed it.

On Port Jeuno most of the outer line of Harbor Bridge was gone too. Since then the cover names floor that no picture shows (#154), and the reviewer gets a list of what is gone since the last generated map (#165). Akaden's word on the bridge is feedback now, so it stays.

## 12-22: zones with several maps

Until then a map was a zone. In caves and towers it is not, and the storeys lie over each other. Akaden decided that every map gets its own run, and that the zone's geometry is cut into maps before any of them starts.

**The plan was checked before it was built.** A fresh reviewer tested its 37 claims about the game's data: 22 were right, 12 wrong, and 3 could not be proved. The largest error was about boxes that say which map a place belongs to. The game has none; they were Remapster's own. It takes the number on the piece of ground under the player. Two things follow:

- **Maps have the game's numbers**, such as 151/1, not Remapster's (#122). The 18 finished maps moved without a changed line.
- **The cut** goes by that number first, and by rules of its own for what has none (#131). It was tried on three zones before it was built. What the editors change is kept in git, never only in a cache.

When all maps of a zone are finished, the **zone reviewer**, a fifth role, looks at them together (#129).

| zone | maps | minutes | what the zone review found |
|---|---|---|---|
| 173 Korroloka Tunnel | 5 | 27 | 15 findings; dry pits drawn as water, six passages cut off flat |
| 151 Castle Oztroja | 7 | 54 | 13 findings; a drop of 6 yalms drawn as an open way |
| 9 Pso'Xja | 16 | 42 | 21 findings; stairs shut by a wall, an exit that the map does not have |

On Pso'Xja no map's own reviewer had seen the two gravest. The zone review can also do harm: one of its fixes in Oztroja closed a way, and it saw that itself in its next look.

The first run showed two faults that one map alone never had. The roles did not know where their map meets the others, so the brief now lists the passages (#137). Floors over each other were given as one level, and a rock bridge vanished from the data; they are levels of their own now (#140).

## 12-22: what a run leaves behind

Until then Bev had the sessions of each run read by helper agents afterwards. That worked on one computer only, and what a role had learned was lost to the next run.

- **The debrief** is now the last phase of every run (#166). mg asks a copy of each session what it did, what it chose and why, and what got in its way. The copy has no tools. Issues only, no proposals.
- **The role history** goes into git, and the next run's session reads it. A map that is started over does so without it.
- **One picture for each map** in the pull request replaced 593 files of review sheets that nobody read (#163).
- **mapgen-artifacts** came on 12-23 (#189): the scripts and data files the roles made for themselves. Akaden: "It doesn't hurt and it should be an optional source of data for future agents rather than enforced".

A debrief knows only what a role noticed. No role had noticed the lost bridge.

## 12-22 and 12-23: one word for one thing, one place for the look

"Notes" meant three things, and "layer" two. Akaden approved a list of terms, the old commands went at once with no second name, and the repository got folders to match (#170, #171).

The rules on how a map looks had been spread over four role skills, the reviewer's list, the spec and the style sheet. They became one **style guide**, by type of map: city, world, dungeon or battlefield (#172).

Then Spalose was to review it. The first page had 136 rules in our words. Spalose asked for something else: "Rewrite the style guide in a less technical, more human-readable format." The second had 84 criteria, with drawings, and that one got answers. Rules with a picture worked best by far.

Where the editors differ on looks, Akaden settled it: "Spalose is the visuals guy his judgements win". Among the new rules:

- Covered ways have dashed sides, and roads in the open are a light band.
- Natural ground is darker than the paper, and darkest at the wall.
- A soft shadow lies at the foot of every drop. There had been no shadows since the automatic ones were removed on 12-17.
- The height tone stays.

The new guide is pages with drawings, which people and roles both read (#190, still open). Spalose's remarks on it are still coming in. One would bring back the stairs removed on 12-19, as thin, faint lines: "I actually like when stairs are depicted because it's very easy for humans to understand."

## 12-22 and 12-23: mapgen on Windows

Spalose should be able to draw maps on a computer of their own, without Bev. That computer runs Windows, so mapgen was tried on a test machine with Windows first. What broke there:

- **Locks did nothing, and said nothing.** Two maps of a zone committed at the same moment, and one failed.
- **mg did not start.** The newest Python had no ready package for one of its parts. Every version is pinned now.
- **Files in use cannot be replaced**, and Git Bash turned `</g>` into a path.
- **Labels shifted**, until one setting for the fonts made the pictures the same as on Linux.
- **A folder with "Spalose" in its name stopped every run**, on Linux too. The guard that keeps the hand-drawn maps from the roles refused the word.

Of the more than 1,450 tests 91 failed on the first day. The question that decided it was whether a session lives on when its window closes. It does; only signing out ends it, and then the run goes on afterwards. So it became native Windows. What differs between the systems now stands in one place (#174, #179).

Two skills came with it. **remapster-install** takes a computer from nothing but Claude Code to a working mapgen (#178). The coordinator's skill now holds what only Bev knew (#176), and a draft pull request shows who is drawing which map (#177).

On 12-23 Akaden followed the install page on the clean test machine, as Spalose would. The install took about 25 minutes. Then **Rabao** (247) was the first map drawn on Windows: 20 minutes, one review, two low findings (#185).

## 12-23: clearing up

Old code went (#180, #181): formats from before 12-20, pictures of single cells that nobody opened, and functions that only tests called. One find was worth more than the rest. Since the new terms, the cartographer's last check had not looked at drops at all, because it still used the old name of an option. Its test could not fail, as it left that line out before comparing.

## Where it stands on 2026-12-23

- 47 maps are finished: 17 of cities, two outdoor maps, and 28 in three zones with several maps.
- A benchmark of small to very large maps is running now and is not part of this file yet.
- Next: the new style guide, then the code that draws its new rules, then a few maps for both editors to judge. Finished maps change only when they are drawn again.
- Spalose gets the install page after the benchmark, with its numbers.
- Not drawn yet: a battlefield, and most outdoor maps and dungeons. A new plan for a queue of maps waits for more real maps.

## What has held up

1. Agents draw from pictures. Given vectors, they process the vectors. They now start from traced lines and the walkable floor, and that works as far as those lines are good.
2. When a drawing is wrong, look at its pictures first. What they do not show can still be in the game: look at the game map and at the last drawing.
3. One job per role. Time and quality were lost whenever a role worked on another's part.
4. Tools that help beat checks that refuse.
5. Passing a check, or scoring well, is not the same as looking right. A person's eye has decided every turn in this history.
6. Change nothing during a run. Stop it, fix it, start over.
7. Count what was done, not what was reported. This holds for a reviewer's cells and for our own tests.
8. Have claims about the game checked by somebody who did not make them, before anything is built on them.
9. What only one computer, one session or one of us knows gets lost. It belongs in the repository.
