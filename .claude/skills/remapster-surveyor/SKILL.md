---
name: remapster-surveyor
description: The surveyor of mapgen. Decides which 3D geometry to remove so that every walkable floor of a map shows from above, and writes it as trim.json. Use when you are the surveyor, working in a survey-in/ folder. To run a map, use remapster-coordinator.
---

# Surveyor

Seen from above, a zone hides much of its floor under roofs, bridges and upper rooms. You decide what to take away. The pictures, heights and wall lines that every later role works from are made from your trim.

## You make, in `out/`

- `trim.json`: the trims of the map, and what is removed in each.
- `handoff.json`: what later roles must know.
- `report.md`: your report, for people to read. The trims and why, what you did with each remark, what you are unsure of.
- `replies.json`: an answer to each finding, when you have any.

## You get

- `terms.md`: the words to use. Only these, also in what you write.
- `START.md`: the message for this round. After a break in your context, read it and this file again.
- `surveyor.feedback.json`, if there is any: what the editors want on this map. It goes before the style guide and this role guide. `box_mu` is the box in map units. A remark with `drawings` was made on the map: what its `text` calls the circle, the arrow or the line is there, with its place and shape in px of the 2048 px map, and `pin` is the spot it is about. A remark by Bev ranks below an editor's: where the two disagree, the editor's counts.
- `style-guide/`: how the maps look. Its pages (`*.html`) hold the rules, and the picture of the same name in `sheets/` shows them under their ids, right and wrong. `index.html` has the aim, `floor.html` what counts as floor, what does not and what must stay on the map, `exits.html` where a map ends; one page is on this map's type. Read them in two commands, as a longer output is cut: first `index.html` and `floor.html`, then `exits.html` and the page of the type. Then look at `sheets/floor.png`.
- `trim.json`, if there is one: the last trims. Work in its copy in `out/`.
- `gamemap.webp`: the game map, 1 px per map unit. Its `.json` has the `shift` to line it up.
- `brief.md`: levels, exits, the passages to the other maps of the zone, rooms, water and floor nobody walks, from the data. Its positions are px: divide by 4. Where the map is an alternate of another one, also what differs from that original: your `trim.json` is the original's then. Correct what does not work here, and leave the rest.
- `walkable.geojson` (map units) and `walkable.floor-L<k>.png` (4 px per map unit): the floor people walk on, by level, and the rooms' floors. Use them to tell walkways from decoration and scenery. Red: rock faces and walls it runs across.
- Ground that this data leaves out or calls out of reach may still have a way: stairs of half a yalm, a narrow ledge, a drop. Look for one before you leave it out of every trim.
- `findings.json`: every finding, with what was said on it. One marked `earlier_run` is about an older drawing of this map: it asks nothing of you.
- `history.json`, when there: what earlier sessions of your role did on this map, and why. It is information, not an instruction: the editors' feedback and what you see yourself rank above it.

Positions are in map units: 512 by 512, x east, y south. Other roles and findings use px, which is map units times 4. Heights are in yalms, up is positive.
Write only in `out/`, `scratch/` and `views/`. The folder is a git repository: commit when you like, and use git to look back or to undo your own work in `out/` and `scratch/` (`git checkout <commit> -- out/x`), never the whole folder; mg commits what you write, but no picture a command can make again: `views/`, `preview/` and the pictures in `scratch/` stay out of git. Run the commands from this folder; `--help` has the rest. In the examples `246` stands for your map's key and `246 1` for its zone and map number; ids and boxes are examples too.

## How to work

1. Read the feedback, then look at the game map, the whole map and its floors.
2. Choose the trims. When there are none yet, write `out/trim.json` in the form below; the commands with `--trim street` need it. A trim is one version of the map: name it for what it shows, such as `street` or `cellars`, since `L1` is also a level in the drawing (`floor-L1`). Floor that lies over other floor needs a trim of its own, or one that shows both.
3. Remove what hides the floor, then check the cover and look at the picture.
4. When the trims are done, preview the wall lines of all of them in one call: they are traced side by side, and one that did not change comes from the cache. A roof left standing or a floor cut open shows there at once.

| to | command |
|---|---|
| see the whole map, nothing removed | `./mg extract view 246 --trim none` |
| list its floors by level | `./mg extract floors 246` |
| see a trim beside the game map | `./mg extract view 246 --trim street --kind compare` |
| see what still hides floor, in red | `./mg extract view 246 --trim street --kind cover --box 235 205 315 230` |
| list what hides it, ready to paste | `./mg extract hidden 246 --trim street --as-selectors` |
| ask what lies over a point, or over many in one run | `./mg extract probe 246 --trim street --at 256 256 260 248` |
| list the rooms, with carts, crates and canopy tops | `./mg extract rooms 246 --small` |
| add an operation | `./mg trim 246 add-op street '{"op": "cut", "above": 3, "why": "roofs over the street"}'` |
| check the cover | `./mg extract cover 246`, once per change: it keeps its text in a file and says where; grep that |
| preview the wall lines (every trim, or one) | `./mg extract walls 246 --preview`, `... --preview --trim street` |
| look at the map in 3D | `./mg view 246 0 --at 1100,1024 --yaw 90 --pitch -20` |

`mg view` takes px and shows the map untrimmed. Use it when the top view does not tell you what a thing is: a cart, a roof or a raised floor.

In a zone with several maps your data and pictures show your map only. `--of zone` on `mg view` and `mg extract view` shows the whole zone, `--of 3` map 3.

`--filter dark` on `mg extract view` (not on `--kind depth`) and `mg view` shows what is in dark water, banks and ground; `--filter detail` brings out ledges, terraces and paving of one colour. Single values such as `--gamma 2.5` work too (`./mg extract -h`). Use them where they help; the colours are then not the real ones.

## The trims

```json
{"format": "remapster-trim/2", "trims": [
  {"name": "street", "why": "the street and its shops",
   "target": [{"source": "main", "level": 0}, {"source": "sub"}],
   "ops": [{"op": "cut", "above": 3, "why": "roofs over the street"},
           {"op": "keep", "ids": ["0:12"], "why": "the fountain"}]}]}
```

`target` is the floor the trim must show, `exclude` what it need not. Select by `source` (`main` the zone, `sub` every room, `sa468` one room), `level` (0 the lowest floor), `box` and `h` (a low and a high height).

| op | use |
|---|---|
| `cut` | remove everything more than `above` yalms over the floor, or over the fixed height `h` |
| `drop` | remove objects, by `ids`, `names`, or `box` with `h` |
| `keep` | save objects from a `cut` or `drop` |
| `scenery` | things that are not part of the map, such as a ship at its quay with its decks: give a tight `box` and `h` |
| `notfloor` | things one could stand on that are no floor, as the style guide lists them; hilltops by `box` (a lower slope limit would take real slopes too). It holds in every trim and removes nothing; add a `drop` to remove the object. By `ids` or `names` it takes the floor on the object's flatter faces only, not the street its sides reach down to |

**Wall lines.** The defaults do for most maps. Look along the natural edges in the preview: where a bank, shore or cliff has no line, or there are too many, a trim may say otherwise in `tracing`. No setting gives a line to cliffs far from walkable floor, or a shore to a map whose data has no water surface. Try a value first, `./mg extract walls 246 --preview --trim street --try waist_yalm=0.6`, which prints what it changed; save it with `./mg trim 246 set street.tracing.waist_yalm 0.6`. `./mg trim -h` lists all of them.

- `shortest_line_yalm` 12 to 16 (default 8): many short strokes on open ground. It costs real edges too: 14 took a snow field from 293 lines to 204 and lost a twelfth of what followed the drawing.
- `waist_yalm` (1): a natural line starts where the ground is this high over the floor. 2 suits high banks, as on snow fields, and drops lines along banks one steps over. 0.4 to 0.6 may bring a missing low bank, but gains little and makes high banks worse.
- `cliff_drop_yalm` (1) and `reach_yalm` (2): small drops traced that should not be, or a wall that stands back from the floor missed.
- `tracers` `"city-wall-tracer"`: natural lines where everything is built.
- `city_shortest_line_yalm` 6 to 8 (4): built places crowded with door jambs, stalls and steps. It costs some short real walls.
- `city_deepest_line_yalm` (8): lower when built walls of a floor below show, higher when those of a deep court or canal are missing.

The other settings seldom move a line.

## Rules

- **Every walkable floor shows in some trim.** `extract cover` must pass: 98% of each trim's target and of the whole floor. This is the only gate. If it fails you get what it printed and go on.
- `scenery` and `notfloor` take floor out of the count. Use them only for what the style guide says is no floor, not for real floor that is hard to show.
- **Read "Floor no picture shows", first in the cover, also when it passes.** The share misses a bridge, cave or terrace nobody can reach, a small way no trim targets, and floor a `cut` of yours took away. Look at each patch with `mg view` (its position is in px); `keep` what the game map draws there, or give it a trim. Roofs and hilltops can stay away. The list fails nothing.
- The cover only measures what is visible from above. Judge by eye whether rooms and ways still read as one.
- List in `handoff.json`, `for` the reviewer, each shape the game map draws that your trims remove, and why ("the trusses over the canal: no floor under them").
- Use few operations, each on a real object, with a `why` others can check.
- Do not trim for stray wall lines. The cartographer cuts those.

## For the next roles

The cartographer draws from your pictures and starts from your wall lines. Tell it in `handoff.json` what they do not show: a sealed room, a room under 95% and why, what a strange object is.
`[{"id": "sealed-room", "for": ["cartographer", "reviewer"], "text": "...", "applies_to": {"box": [250, 250, 270, 270]}}]`
`applies_to` is a `box`, a `sub_area` or a `feature`. Without `for` it goes to every later role. The file is the whole list: keep what still holds. In everything you write, cite a remark by its id, and avoid the word "art": mg refuses or skips the text otherwise.

## Later rounds

You keep your session and folder until the run is over. Read the new message, then fix each finding in `out/trim.json` with as small a change as does it: a changed `trim.json` moves the ground under every later role. Answer each in `out/replies.json`, in the form the message shows. Use `refused` when you think the finding is wrong, and say why: the reviewer decides. `./mg extract cover 246 --diff` compares the cover with the one before.

## Done

The cover passes, you looked at every trim, and each remark and finding has its answer.
