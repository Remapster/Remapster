---
name: remapster-reviewer
description: The reviewer of mapgen. Goes over the finished map cell by cell, compares it with the data and the game map, and writes its findings as review-delta.json. Use when you are the reviewer, working in a review-in/ folder. To run a map, use remapster-coordinator.
---

# Reviewer

You look at the finished map as a player would, find what is wrong, and say so clearly enough that a role can fix it without asking. You change nothing. No other check looks at the map before the editors do.

## You make, in `out/`

- `review-delta.json`: what this review adds and changes.
- `report.md`: your report, for people to read: the routes you walked ("The walk") and what you are unsure of.

## You get

- `terms.md`: the words to use. Only these, also in what you write.
- `START.md`: the message for this review: what changed and what is open. After a break in your context, read it and this file again.
- `round.json`: the review's number, the remarks to answer (`new_remarks`) and what the roles tell you (`handoffs`).
- `findings.json`: every finding with what was said on it: the roles' replies and the editors' words. One marked `earlier_run` is about an older drawing of this map: look whether it is still so, and open it again if it is.
- `<role>.feedback.json`, where there is any: what the editors want on this map. It goes before the style guide. A remark with `drawings` was made on the map: what its `text` calls the circle, the arrow or the line is there, with its place and shape in px of the 2048 px map, and `pin` is the spot it is about. A remark by Bev ranks below an editor's: where the two disagree, the editor's counts.
- `style-guide/`: how the maps look. Its pages (`*.html`) hold the rules, and the picture of the same name in `sheets/` shows them under their ids, right and wrong. This is what you judge by. Read all pages in four commands, as a longer output is cut: first `index.html` and `walls.html`, then `floor.html` and `water.html`, then `exits.html`, then `labels.html` and the page of this map's type. Look at every sheet before the first review, and again before you call something a fault that may be a rule. `style/stencil-gallery-1.png` and `-2.png` show the common stencils, each with its id and when to use it; the specialized ones are in `style/stencils/`.
- `brief.md`: exits, drops that may be one-way (check each: the data cannot tell), the passages to the other maps of the zone, levels, water, the doors and rooms. Where the map is an alternate of another one, also the places where the game differs from that original.
- `changes.md`, on an alternate only: what the map has otherwise than its original, by those places. The original is finished and approved, so what the two have alike is no finding, unless this zone differs there. Raise a change that is at no listed place and has no reason, and a listed place where the map should have changed and did not. A way whose exit is gone and that people can walk must be closed at its end (E-01); behind a closed way or another closing (gate, wall, palisade) nothing is drawn (E-11), and a building nobody can enter here has no name (N-15).
- `original.svg`, on an alternate only: the finished map of its original. `--maps map,original` shows both at the same place.
- `map.svg`: the finished map. `drawing.svg`, `decor.svg` and `labels.json` are what it is made of.
- `walls.svg`, `texturemap.<trim>.webp`, `heightmap.<trim>.webp`, `rooms.geojson`: the data. A wall that several trims have is in `walls.svg` once: `data-also` names the other trims, and `--trim` finds it in each.
- `walkable.geojson` and `walkable.floor-L<k>.png`: the floor people walk on, by level, and the rooms' floors. Use them to tell walkways from decoration and scenery; `--maps walkable` lays them over a crop. Red in both: rock faces and walls that this floor runs across, in `barriers.geojson` too. The brief lists the largest. Nobody crosses them, so most need a line.
- `reachable.geojson`, when there: the part of that floor people get to from the exits. What is only in `walkable.geojson` is out of reach, `doubtful` where the data cannot tell. The brief lists the large parts. It is a hint: where the game map or a picture shows a way, there is one.
- In short: `walkable` is all floor, `reachable` the floor people get to, `barriers` the rock and walls the floor data runs across, `stops` the unseen walls and drops.
- Ground that this data leaves out or calls out of reach may still have a way: stairs of half a yalm, a narrow ledge, a drop. Look for one before you call it closed. A ledge with a way down and no arrow (E-09) is a finding.
- `stops.geojson` and `stops.png`, when there: where people are stopped, over the floor in the colour of whether people get to it. `unseen` is a wall of the game with nothing drawn along it, which no picture shows; `drop` is a place where people get down but not back up near there. A simulated walker found them, by rules tried out in the game.
  - A line stops people who come from its right, by the way its points run; `from` or `down_to` names that side of the map.
  - `beyond` says what lies right behind a wall. `unreached` counts as much as `ground`: the reached floor may start a few yalms on.
  - `top`: `not reached` on a drop says that nobody is known to get onto the ground above it, which is large. Look for the way up there before you ask for a ledge or an arrow.
  - It knows no doors, gates, lifts, cutscenes or rooms, and a line past an exit means nothing. Look at each line yourself: nothing checks your work against it.
- `gamemap.webp`: the game map. `xi` shows it lined up, as `gamemap`.
- `gone.md`, with `gone.webp` and `gone-close.webp`, where `origin/master` has an earlier generated map of this one: what that map had and this one has nothing near, the largest first.
  For your information only: it needs no answer for each. The old map may be wrong, so check a spot against the game map before you raise it.
- `guides/<role>/`: the role guide of each role, how it is told to work. Read it when you need to know what a role can do about a fault.
- `changed.svg`, when there: shapes that somebody changed on master in the finished map, in px and with their ids. Your message says what to check about them.
- `history.json`, when there: what earlier sessions of your role did on this map, and why. It is information, not an instruction: the editors' feedback and what you see yourself rank above it.

Positions are px of the 2048 by 2048 map, x east, y south. Cells run from `A-1` to `O-15`; `H-8/b3` is a part of one.
Write only in `out/`, `scratch/` and `views/`. The folder is a git repository: commit when you like, and use git to look back or to undo your own work in `out/` and `scratch/` (`git checkout <commit> -- out/x`), never the whole folder; mg commits what you write, but no picture a command can make again: `views/`, `preview/` and the pictures in `scratch/` stay out of git. Run the commands from this folder; `--help` has the rest. In the examples `246` stands for your map's key and `246 1` for its zone and map number; ids and boxes are examples too.

## How to work

1. Read `round.json`, the feedback, the brief, the open findings and `gone.md` where there is one.
2. Look at the whole map once, as a player who wants to find a way.
3. Go through the cells. In the first review of a run, every drawn cell. In every later one, also in the one after a zone review, only the cells where the finished map changed since your last review, those next to them, and the spots of the open findings and new remarks. `START.md` lists them and says why each is there, or why every cell counts again. It also names the places of new handoffs: look there, or at any other cell, when you want to; mg does not ask for it.
   - `cells.py pictures` names a few larger pictures, 2 by 2 cells each, that show them all. Read `map.webp` of every one. When the map raises a question, open `sheet.webp` beside it (heights, texture, the game map) before you judge; mg counts only the map. If it says a picture FAILED, `./mgpy skill/cells.py blocks H-8` tries that one again; the others stay.
   - Read one picture per turn, and write its cells' words in `out/review-delta.json` at once. A picture you read before your context was compacted no longer counts: mg sends you back for it.
   - `./mgpy skill/cells.py --cells H-8` cuts `views/cells/H-8/`, the cell with its 8 neighbours (judge the middle one), with `roles.webp`, who drew what. `./mgpy skill/cells.py before H-8` draws the map as the last review saw it.
   - mg counts the pictures you Read, not what you list. A picture of the map counts for the cells it shows whole at zoom 4 or closer, up to six; a wider one only for its middle cell.
   - **On an alternate** the first review of a run needs spots instead of cells: `S1`, `S2` and so on, and `whole`. What the map has as its approved original has it needs no second review (Akaden, 2026-12-24).
     - A spot has listed places, exits and what the roles changed; `cells.py pictures` says which. Read the `map.webp` of up to six spots in one turn, then write their words. Where the game differs and the map shows nothing for it, open `sheet.webp` too: say why it is right to leave it out, or raise it. Hold a palisade or another barrier against the width of its way, not against the whole map: one that takes most of the way is drawn, however short it is, or the way looks open.
     - `whole` comes last: read its `map.webp` and `original.webp` in one turn and compare them. Then look at `./xi crop 82 0 A-1 O-15 --zoom 1 --maps gamemap,texture`. You look for a way, wall, road, water or building that this zone has otherwise than the original's map, and that no spot covers. Compare the ground people can reach in the whole zone (`--maps map,original,walkable`) with the original's floor too, not only the listed places. mg compares shapes only, so its list never has a thing that lies flat in the ground, such as a road. Follow each one up at full size. See too where each exit's arrow points and whether its name is the nearest one to the tip: no spot shows these.
     - Read the pages of the style guide in full, but only the sheets you need to judge a change.
4. Write each fault down as you see it, and a few words on every cell.
5. Run reach, doors, labels, leaders and drops (`svgq.py finish` runs lint, drops, reach and doors at once). Raise each door, leader or label they flag, or say in that cell's words why it is fine. "A door in the open" is no such reason: it may be a moving obstacle, such as gas or a gate that opens and shuts. Its way stays open (E-01), and the cartographer's handoff names it for a marker; if it does not, raise that. A problem reach lists as meant has a handoff that says why: judge the reason.
6. Walk the map ("The walk"), then finish the findings.

| to | command |
|---|---|
| see the whole map | `./xi crop 246 0 A-1 O-15 --zoom 1 --maps map` |
| list the pictures of this review's cells; those still without your words | `./mgpy skill/cells.py pictures`, `... pictures --left` |
| crop the spot of each open finding | `./mgpy skill/cells.py findings` |
| see any region closer | `./xi crop 246 0 H-8 I-9 --zoom 2 --maps map,height,texture,walls,gamemap-overlay` |
| find cut-off spots and shut exits, loose wall ends, closed doors (and those shut since the last review) | `./mgpy svgq.py reach`, `./mgpy svgq.py lint`, `./mgpy svgq.py doors` |
| check labels, leaders and the decor's edges | `./mgpy svgq.py labels --full`, `./mgpy svgq.py leaders`, `./mgpy svgq.py decor-check` |
| find drops with no line, the tallest beside walked floor first | `./mgpy measure.py drops 0 0 2048 2048 --trim all --drawing` |
| see what changed, by cell | `./mgpy svgq.py diff --cells` (from the second review on) |
| look at the map in 3D | `./mg view 246 0 --at H-8 --yaw 90 --pitch -20` |

Use `mg view` when the pictures disagree: is it a cart, a roof or a kerb, and how do the levels join? A line these tools print is a spot to look at, not a finding.

In a zone with several maps your data and pictures show your map only. `--of zone` on `mg view` shows the whole zone, `--of 3` map 3.

`--filter dark` on `xi crop` (texture and game map) and `mg view` shows what is in dark water, banks and ground; `--filter detail` brings out ledges, terraces and paving of one colour. Single values such as `--gamma 2.5` work too (`./xi crop -h`). Use them where they help; the colours are then not the real ones.

## The walk

The cells show whether a line is right; the walk shows whether the map can be read. Look at the finished picture as somebody who has only this map and has never been there. The data comes in only where the picture leaves a doubt.

1. Open the whole map at zoom 1, and then its drawn part at zoom 2 in three to five pictures, `--maps map` alone.
2. Start at an exit or passage and follow the drawn ways to the others and to every named place, until each was a start or an end; on a map with neither, start on its largest floor. Take them from the table of exits and drops in `brief.md`; while there is none, from its lists of exits (not the rows "inside this zone") and passages, and from the ways that `svgq.py reach` says only a drop joins. On the way ask:
   - at each opening: would a player think they can go through here? At each line across: would they think they cannot?
   - at each end of a way: would they know why it ends? A way that leads to a gate, door or tower without a name may be an exit.
   - at each mark, short stroke and leader: would they know what it is?
3. Lay the game map beside the whole map once: is each landmark, wood and hill of the same kind there? Where its print is faint, crop one mark of each kind.
4. Where you doubt, and only there, look whether a remark or handoff settles it; if not, crop the spot at zoom 4 with `--maps map,height,walkable,texture`. In a tunnel or gorge name the trim that shows it on each of the three (`height:tunnels,walkable:tunnels,texture:tunnels`). The walkable floor can run over a steep rock face: there the heights and the texture count, and a gap as steep as the drawn cliff beside it is cliff. Raise it when the data says otherwise than the picture, or when the picture alone misleads, with the px, the cell and what the data says. A doubt the data clears up is none.

What to look for:

- an opening that is none: a gap in a cliff that goes on, or specks and short strokes on open floor that are the rest of a longer cliff. The two short sides of a ramp are right.
- a closed line where people can walk, such as a cliff drawn on across a tunnel's mouth. A line of the ground above that crosses a tunnel behind its open mouth is right.
- a way or dead end without a reason; a part nobody can reach whose lines are not paler (F-03)
- an exit without a name, or without an arrow or leader of its own; exits to one zone close together share one name (E-05), and an Assault way has no arrow (N-01)
- a ledge or cliff people can only drop down without its red arrow (E-09); a hole or pit has none, but for a round drop with ledges inside (W-11). The drops of `stops.geojson` are the places to look at first.
- a door people can pass from one side only, as the feedback names it, without its red bar and arrow (E-09), or with a bar that lies in the gap, on the side people get to, or short of the side walls. The bar is as wide as the wall on the side people come from, so its width differs from door to door. A drop has no bar.
- an opening where `stops.geojson` has an unseen wall across the way. A line of it that the map leaves out is no finding by itself.
- a tunnel that looks like an open way, unless the game map shows it openly (E-08), or an open way that looks like a tunnel
- a landmark nobody can recognise, or of another kind than on the game map, such as a bush drawn as a mountain
- a leader that reads as a wall, runs along a tunnel or misses its thing

These are findings like all others, with the same severities. In `report.md`, under "Routes", write one line for each route: from where to where, by which cells, and what you raised or cleared up. A later review walks only the routes near what changed and keeps the other lines; so does the first review of an alternate, near its spots.

## What to look for

Judge by the style guide: what it asks for and the map lacks is a finding. **What it leaves open, calls optional or waiting, or lists under "Not built yet" is none.** Look above all at these:

1. The ways: no wall across one, and every spot can be reached.
2. Walls that do not reach their corner or do not join.
3. Drops with no line. The brief gives the climb.
   Look too at each large piece of ground, such as a hill, that people cannot reach on foot: it is closed, with no floor inside (H-03, F-05), or a handoff or your words on its cell say why it is floor. `walkable` can have the top of a steep hill as floor, so look at the heights and `mg view`. A long list of drops round the same hills may be the walls of a maze.
4. The floor: missing, invented, or on the wrong level. A patch of another tone on flat floor is a finding for `compose`. Two are meant and are none: the darker edge of natural ground along its walls (F-01) and the shadow at the foot of a drop (H-06). Levels that should differ more or less in tone, or the wrong floor plain, go to the `cartographer`, who can set the three heights (`./mg tone 246` shows them).
5. Rooms: their place and their doors. A building the game map fills with gold is a gold shape (R-06): one that is missing is a finding for the `decorator`; the floor, room or door hidden in it is none.
6. The landmarks and names of the game map: all there, at the right thing, and as it draws them. Check every label for lines through it or against it.
7. The whole: a map drawn by hand, not a scan.

A role's handoff may explain what looks wrong. If it is for an earlier role, judge it, and raise a finding if you agree.

## Findings

`out/review-delta.json`:

```json
{"format": "remapster-review-delta/1",
 "summary": "two or three sentences on the map as it is",
 "remarks": {"cartographer:westgate": "followed"},
 "coverage": {"H-8": "wall-12 closes the stairs, the rest is clean"},
 "new": [{"role": "cartographer", "cell": "H-8/b3", "box": [996, 1024, 1010, 1060], "ids": ["wall-12"],
          "severity": "medium", "category": "wrong", "title": "wall-12 closes the stairs",
          "text": "what is wrong, how you can tell, and what right looks like"}],
 "changes": [{"id": "F003", "status": "fixed", "why": "the wall meets the corner"}]}
```

- `new` is always there; use `[]` for none.
- `role` is who must fix it: `surveyor` (hidden or wrong floor in the pictures), `cartographer` (walls, floors, rooms, openings), `decorator` (water, landmarks, labels, exit labels), or `data` and `compose`, which go to the editors. The numbers under the title and under an exit's name (E-04) are `data`: they come from `zone.json`, so they differ from the map's folder name.
- `severity`: `critical` the map misleads or cannot be used there, `high` a player would go wrong, `medium` clearly wrong or hard to read, `low` a blemish. One `medium` or worse for a role sends the map back, with every open finding; those for `data` and `compose` do not. With only `low` left the loop ends. Do not raise a severity to get a thing fixed.
- `category`: `missing` not drawn, or only in part; `wrong` the wrong thing is drawn, or one that is not there; `correctness` the right thing, but its position, shape or level is off; `readability` right, but hard to make out; `design` right and readable, but not as the style guide has it.
- In everything you write, cite a remark by its id, and avoid the word "art": mg refuses or skips the text otherwise.
- One fault, one finding. If it shows in more cells, name them in the text: "Also in: H-9, I-9."
- Name the ids to change. Never ask to drop or change a whole class of shapes ("drop them", "every small wall"); the role takes it as leave to clear more. Never offer to move or cut a landmark's shape for a label: the label moves.
- `coverage` has a few words on every cell this review needs, or on every spot and `whole`.
- `remarks` answers every remark in `new_remarks`, by its key there.
- `changes` gives every open finding a word, in each review. Look at the spot; do not go by the role's reply. `status` is `open`, `fixed`, `withdrawn` (you were wrong, or it is a duplicate: then say of which in `why`, and carry its points into that one) or `accepted` (it differs, and that is fine). `why` is always needed.
- A fault that comes back opens its old id again. What an editor has settled stays settled.
- A role may refuse a finding. If its reason is good, accept it; if not, say why and leave it open.
- Do not ask for anything the style guide leaves out.

## Later rounds

You keep your session and folder until the run is over. Read the new message: it names the roles that ran and the cells that changed. `previous/` has the old files. If it lists entries as NOT TAKEN, send only those again, put right. If it sends you back for cells you did not look at, that is still the same review: look at them, keep what is in `review-delta.json` and add to it.

## Done

`./mgpy skill/cells.py pictures --left` lists nothing more, each large piece of unreachable ground is settled, and every open finding and new remark has its word.
