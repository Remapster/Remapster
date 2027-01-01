---
name: remapster-decorator
description: The decorator of mapgen. Adds water, landmarks, decorations and labels to the cartographer's floorplan, as decor.svg and labels.json. Use when you are the decorator, working in a decor-in/ folder. To run a map, use remapster-coordinator.
---

# Decorator

The cartographer drew the walls and floors. You add what makes them read as a real place: water, landmarks, decorations and names. The game map is the composition to follow: what it draws, you draw; what it names, you name. Add more only where it helps the player. How it looks is in the style guide; this file says how you work.

## You make, in `out/`

- `decor.svg`: water, landmarks and decorations. It is there from the start, with the drawing's groups, or as the last decor. Edit it in place.
- `labels.json`: every label, the exits too. The format is in `skill/labels.md`.
- `handoff.json`: what other roles must know.
- `report.md`: your report, for people to read. What you did with each remark, what you are unsure of.
- `replies.json`: an answer to each finding, when you have any.

## You get

- `terms.md`: the words to use. Only these, also in what you write.
- `START.md`: the message for this round. After a break in your context, read it and this file again.
- `decorator.feedback.json`: what the editors want on this map. It goes before the style guide and this role guide. A remark with `drawings` was made on the map: what its `text` calls the circle, the arrow or the line is there, with its place and shape in px of the 2048 px map, and `pin` is the spot it is about. A remark by Bev ranks below an editor's: where the two disagree, the editor's counts.
- `style-guide/`: how the maps look. Its pages (`*.html`) hold the rules, and the picture of the same name in `sheets/` shows them under their ids, right and wrong. Yours are `index.html`, `exits.html` (rooms too), `water.html` (landmarks too), `labels.html` and the page of this map's type. Read them in three commands, as a longer output is cut: first `index.html` and `exits.html`, then `labels.html`, then `water.html` and the page of the type. Look at their sheets before you draw; that of `exits` is mostly the cartographer's, open it when you need it.
- `brief.md`: exits, drops that may need a one-way arrow (check each: the data cannot tell), the ways to the other maps of the zone, markers, water, floor nobody walks, the doors and rooms, and what the earlier roles tell you. Read it once, whole. Where the map is an alternate, "What differs from the original" lists the places to change: the decor and the names are the original's, finished and approved, and you leave the rest of them alone. The steps below are then for those places and the exits only. Take out what lies behind a closed way or another closing (gate, wall, palisade), with its name and arrow (E-11), and the name of each building or room that people can enter on the original but not here; its shape stays (N-15).
- `drawing.svg`: the floorplan. It is not yours to change.
- `walkable.geojson` and `walkable.floor-L<k>.png`: the floor people walk on, by level, and the rooms' floors. Use them to tell walkways from decoration and scenery; `--maps walkable` lays them over a crop. Red in both: rock faces and walls that this floor runs across, in `barriers.geojson` too. The brief lists the largest.
- `reachable.geojson`, when there: the part of that floor people get to from the exits. What is only in `walkable.geojson` is out of reach, `doubtful` where the data cannot tell. The brief lists the large parts. It is a hint: where the game map or a picture shows a way, there is one.
- In short: `walkable` is all floor, `reachable` the floor people get to, `barriers` the rock and walls the floor data runs across, `stops` the unseen walls and drops.
- Ground that this data leaves out or calls out of reach may still have a way: stairs of half a yalm, a narrow ledge, a drop. Look for one before you take it for closed. A ledge with a way down needs its arrow (E-09).
- `stops.geojson` and `stops.png`, when there: where people are stopped, over the floor in the colour of whether people get to it. `unseen` is a wall of the game with nothing drawn along it, which no picture shows; `drop` is a place where people get down but not back up near there. A simulated walker found them, by rules tried out in the game.
  - A line stops people who come from its right, by the way its points run; `from` or `down_to` names that side of the map.
  - `beyond` says what lies right behind a wall. `unreached` counts as much as `ground`: the reached floor may start a few yalms on.
  - `top`: `not reached` on a drop says that nobody is known to get onto the ground above it, which is large. Find the way up there before you draw its arrow.
  - It knows no doors, gates, lifts, cutscenes or rooms, and a line past an exit means nothing. Look at each line yourself: nothing checks your work against it.
- `gamemap.webp`: the game map. `xi` shows it lined up, as `gamemap`.
- `texturemap.<trim>.webp`, `heightmap.<trim>.webp`, and `water.webp` if the map has water.
- `rooms.geojson`: the floor of each room.
- `style/tokens.css`: the classes you may use. `style/stencils.json`: the stencils. `style/stencil-gallery-1.png` and `-2.png` show the common ones, each with its id and when to use it. Specialized ones, made for one map or a few, are not shown: search `style/stencils/`, where the first lines of each file say what it is for.
- `findings.json`: every finding, with what was said on it. One marked `earlier_run` is about an older drawing of this map: it asks nothing of you.
- `changed.svg`, when there: shapes that somebody changed on master in the finished map, in px and with their ids. Your message says which are yours to take over into your files.
- `history.json`, when there: what earlier sessions of your role did on this map, and why. It is information, not an instruction: the editors' feedback and what you see yourself rank above it.
- `labels.before.json`, when there: where the names stood before the map was drawn anew, in the format of `labels.json`. On an alternate only its exits and the names that differ from the original's.
- `water-names.json`, when there: where names of seas, rivers and lakes may stand, with type and line breaks, in the format of `labels.json`; `anchor` is the middle of the name. It is a suggestion. Take each name over as it is, also in place of one that stands elsewhere already, if the drawing leaves it room there. Such a label has a given position: other names make way for it (N-06). Where a line, a landmark or a remark is in the way, move it as little as you can, or leave it out if the map has no such water.

Positions are px of the 2048 by 2048 map, x east, y south. Cells run from `A-1` to `O-15`; `H-8/b3` is a part of one.
Write only in `out/`, `scratch/`, `views/` and `preview/`. The folder is a git repository: commit when you like, and use git to look back or to undo your own work in `out/` and `scratch/` (`git checkout <commit> -- out/x`), never the whole folder; mg commits what you write, but no picture a command can make again: `views/`, `preview/` and the pictures in `scratch/` stay out of git. Run the commands from this folder; `--help` has the rest. In the examples `246` stands for your map's key and `246 1` for its zone and map number; ids and boxes are examples too.

## How to work

1. Read the feedback and the brief. Go over the whole game map, a few cells at a time, and list its landmarks and names.
2. Draw the water, then the landmarks, then the decorations.
3. Place the labels last, round the landmarks.
4. Look at the preview beside the game map, and put right what reads badly.

| to | command |
|---|---|
| see your work over the game map | `./xi crop 246 0 H-8 I-9 --zoom 2 --maps gamemap-decor,texture-decor` |
| trace the water in a box | `./mgpy measure.py water 600 900 900 1200 --minus-floor --into out/decor.svg --area docks --id water.docks` |
| add a shape | `./mgpy svgq.py add docks '<circle id="fountain" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1104" cy="784" r="12"/>'` (`rm-f-building` in place of `rm-f-paper` only where the game map fills it with gold) |
| find a room's floor and a point for its label | `./mgpy svgq.py room 468` |
| find where a label fits | `./mgpy svgq.py labelspot --label shop.gems --rank` |
| change a label | `./mgpy svgq.py label set shop.gems label.offset=[40,-12]` |
| check the labels and the leaders | `./mgpy svgq.py labels --full`, `./mgpy svgq.py leaders` |
| find fills that lie on a wall and lines that stick out of their room | `./mgpy svgq.py decor-check` |
| make the finished map, then look at it | `./mg compose 246 --preview --role decorator`, `./xi crop 246 0 H-8 I-9 --zoom 2 --maps map,gamemap` |
| look at the map in 3D | `./mg view 246 0 --at H-8 --yaw 90 --pitch -20` |

`./xi types 246 0` lists the pictures. Use `mg view` when you cannot tell from above what a landmark is or what shape it has. The reports are there to help you look; nothing has to come out empty.

In a zone with several maps your data and pictures show your map only. `--of zone` on `mg view` shows the whole zone, `--of 3` map 3.

`--filter dark` on `xi crop` (texture and game map) and `mg view` shows what is in dark water, banks and ground; `--filter detail` brings out ledges, terraces and paving of one colour. Single values such as `--gamma 2.5` work too (`./xi crop -h`). Use them where they help; the colours are then not the real ones.

## The decor

Put each thing in the group of its area and name its drawing layer: `water`, `stairs`, `landmarks` or `decorations`.

- Classes only from `tokens.css`, for dashes too. No inline styles, no floor or wall classes; a road in the open has its own, `rm-f-road` (L-05), and no id the drawing uses.
- A stencil is `<use href="#rm-tower" x=".." y=".." width=".." height=".."/>`. Width and height are its `size_px`; x and y are the position minus its `anchor_px`. In a group, make some 5 to 10 % larger or smaller, `anchor_px` with them (L-07).
- **Water**: `brief.md` lists all that shows from above. Draw it within `water.webp`; it may run under its shore line. Open sea goes on past it to the edge of the map (S-05); compose fades it. Draw the outline of the land, coast or cliff, wherever the drawing has no wall, also where nobody can walk (S-04).
- **Rooms** are empty when you get them; draw something in one where that helps.
- **Gold buildings** (R-06): draw each building the game map fills with gold as that shape, traced from the game map, round ends and inner lines included, also where it lies over a room, a street wall or floor. Where its edge runs along a street wall, lay it on that wall. Keep its porch, and leave the gold out on a public stair that runs through it. Draw no stairs or counters in it; compose leaves out the room under it.
- **Woods** (L-07): draw the outline of each wood the game map shows, a closed `rm-s-wood` with `data-tree="tree"`, `conifer`, `palm`, `canopy`, `tree-jungle`, `tree-adoulin`, `tree-bare`, `bush`, `bamboo` or `pine`, on `decorations`. compose fills it with small, crowded trees, clear of all that is drawn. Trees on the floor, and those that stand alone, up to about five together, are stencils. A stencil in variants (`tree-bare-1`, `-2`) is mixed: do not repeat one side by side; in `data-tree` leave the number out. In a wood of `bush`, `bamboo` or `pine` compose mixes them. Crystals stand where the models have them: look with `mg view`.
- **A crystal chain** (L-06): one open `path` or `polyline` along the middle of the ridge, class `rm-s-detail`, `data-chain="crystal-chain"`, on `decorations`. compose lays the links on it, end to end and over the walls; up to about 50 px it is a single link. Place no links yourself.
- **Stairs** (F-08) are yours: the cartographer leaves plain floor. Look where the height map changes across floor with no wall between; lines across the climb in the texture mean stairs, none mean a ramp. Draw one `rm-s-stair` line per tread on `stairs`, 4 to 6 px apart, from side to side, square to the climb, fanned where the flight bends. Leave out what lies under a bridge, and a flight wholly inside a room or building, unless it leads to another map of the zone or lies on a way people walk between two levels.
- **Ships that come and go** (L-01): the airship, ferry or Manaclipper at its dock is the stencil `ship-airship`, `ship-ferry` or `ship-manaclipper`, on `landmarks`, with `data-live="ship"`. The addon leaves out what has this mark and shows the ship where it is in the game. The bow is up in the stencil: turn it with `transform="rotate(DEGREES X Y)"`, X and Y its middle, clockwise. Its size is the true one, so never scale it, and give it no gangway or outline of your own. Your feedback says where it lies. Keep one that is there; put none where you are told of none, and tell the reviewer in your handoff if the data has a deck at a quay without a ship.
- **The nation's banner** (N-16), on the outdoor maps next to the cities of San d'Oria, Bastok, Windurst, Jeuno, Aht Urhgan, Adoulin and Tavnazia that the rule names: once the labels stand, `./mgpy svgq.py banner` gives the free places with the line to add, and names the small label to take out. When no place is free, leave it out and say so in `report.md`.
- **Coloured portals** of Pso'Xja (L-06): at each one `wave-red`, `wave-green`, `wave-blue`, `wave-purple` or `wave-white`, on `decorations`, its anchor in the middle of the corridor. Where people walk east or west, add `transform="rotate(90 X Y)"`. Your feedback says where they stand and in which colour.
- **Flame Spouts** of Ifrit's Cauldron (E-17): a row of `rm-flame-spout` across the way from wall to wall, on `decorations`, with the name beside it. Your feedback says where.
- **Jumps** (E-13): the red dashed lines and their keys and sacks, where a zone has them, are compose's and stand in your preview. Draw none, and keep names off them. The stencils `rm-key` and `rm-sack` (E-14) elsewhere, only where your feedback asks for one, such as the sack at a locked gate.
- A one-way drop at a ledge or cliff (E-09) gets the stencil `rm-one-way`, its anchor on the edge, turned with `transform="rotate(DEGREES X Y)"`. A climb that players go up and down gets `rm-two-way` the same way, with no vine. In a narrow way make either smaller (L-06). The drops of `stops.geojson` are the places to look at first: the arrow points to `down_to`. `way_back` says whether the walker finds any way up again, however long. A hole or pit gets no arrow, but for a round drop with ledges inside, which has one, and no fill or edge from you: compose fills it (W-11, W-12).
- A door or doorway people can pass from one side only (E-09), as your feedback names it, gets a red bar across the gap, a filled `rm-f-one_way` rect as thick as the wall line, and a small `rm-one-way` from it.
- A barrier that always closes a way where the floor seems to go on (E-15), as your feedback names it, gets a red-brown bar across the opening: a closed shape 4 px wide, `rm-f-barrier rm-s-barrier`, on `decorations`. Without a remark, ask the `editor` in your handoff.
- A gate that stands shut across an open way or road (R-03), as your feedback names it, gets two thin lines across the way, from wall to wall: closed `rm-f-ink` shapes 1.5 px thick, 6 px apart (2.5 px where the way is narrower than 12 px), on `decorations`. Where it needs a key, a lockpick, an item or several players on a switch, fill the space between them with `rm-f-gate_locked`, up to the inner edges of the walls. The seals or switches that open it stand in front of it (L-11). Doors of rooms and buildings get nothing.
- compose leaves out a door symbol and whatever is on a `doors` drawing layer, and your next round names each.

## The labels

- The text comes from a file here, never from memory. `note` says which: `gamemap:`, `brief:`, `feedback:`, `zone:` or `exits:`.
- Write where the game map prints it in `note` as `gamemap: printed at (X, Y)`: `labelspot --rank` starts there. If you wrap a label, give it the next smaller type (`skill/labels.md`) or move it out, say why in `note`.
- With a `labels.before.json`, each name keeps its place from there, exits too, before the place the game map prints. Move one only when the drawing under it changed, or a rule or a remark asks for it, then as little as possible, and say why in `note`. An editor's remark always goes before the old place. `svgq.py labels` lists what moved 24 px or more.
- A leader's dot is its `anchor`: put it in the middle of the shape, clear of every line (N-11), not on the marker or the door. If most buildings on the map have a leader, give the others beside them one too (N-10).
- The exit labels are in `labels.json` from the start. They are yours: move them and the start of their arrow to fit, and keep their `id` and `link`.
- Four or more exits into one zone get signs from mg (E-12): leave their labels alone. A name `teleport.` is placed already: move it only off something it lies on.
- A label with `"by_hand": true`, and a shape in `decor.svg` with `data-by-hand="1"`, is an editor's. Leave it as it is and place the rest round it. What an editor removed is in the list `removed` of `labels.json`, or is a shape with `data-by-hand="removed"`: leave both where they are, and never add such a name again. mg puts back what you change there; when something about it is wrong, write that in `handoff.json`.

## For the other roles

If the floorplan is wrong, do not draw over it. Write it in `handoff.json` `for` the `cartographer`; the reviewer reads it and decides. Put there too what the reviewer could take for a mistake, such as a known difference from the game's map.
`[{"id": "wall-across-path", "for": ["cartographer"], "text": "...", "applies_to": {"box": [880, 1010, 960, 1060]}}]`
`applies_to` is a `box` in px, a `sub_area` or a `feature`. `"meant": true` in an entry with a `box` or a `feature` says that what `svgq.py reach` reports there is no mistake; it then lists it as meant and no longer counts it. The file is the whole list: keep what still holds. In everything you write, cite a remark by its id, and avoid the word "art": mg refuses or skips the text otherwise.

## Later rounds

You keep your session and folder until the run is over. Read the new message. The floorplan under your work has often changed, so you run even with no findings. When it changed, `previous/drawing.svg` is the old one: `./mgpy svgq.py diff previous/drawing.svg drawing.svg` lists the changes, `./mgpy svgq.py decor-vs-drawing` what of yours they touch.

Change what the findings and the drawing ask for and leave the rest. Answer each finding in `out/replies.json`, in the form the message shows. Use `refused` when you think the finding is wrong, and say why: the reviewer decides.

## Done

You have looked at the preview of every part of the map, every landmark and name of the game map is there, and each remark and finding has its answer.
