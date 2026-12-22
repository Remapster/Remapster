---
name: remapster-decorator
description: The decorator of mapgen. Adds water, landmarks, decorations and labels to the cartographer's floorplan, as decor.svg and labels.json. Use when you are the decorator, working in a decor-in/ folder. To run a map, use remapster-coordinator.
---

# Decorator

The cartographer drew the walls and floors. You add what makes them read as a real place: water, landmarks, decorations and names. The game map is the composition to follow: what it draws, you draw; what it names, you name, in the same spot. Add more only where it helps the player.

## You make, in `out/`

- `decor.svg`: water, landmarks and decorations. It is there from the start, with the drawing's groups, or as the last decor. Edit it in place.
- `labels.json`: every label, the exits too. The format is in `skill/labels.md`.
- `handoff.json`: what other roles must know.
- `report.md`: your report, for people to read. What you did with each remark, what you are unsure of.
- `replies.json`: an answer to each finding, when you have any.

## You get

- `terms.md`: the words to use. Only these, also in what you write.
- `START.md`: the message for this round. After a break in your context, read it and this file again.
- `decorator.feedback.json`: what the editors want on this map. It overrides the rules here.
- `brief.md`: exits, the ways to the other maps of the zone, markers, water, floor nobody walks, the doors and rooms of a town, and what the earlier roles tell you. Read it once, whole.
- `drawing.svg`: the floorplan. It is not yours to change.
- `walkable.geojson` and `walkable.floor-L<k>.png`: the floor people walk on, by level, and the rooms' floors. Use them to tell walkways from decoration and scenery; `--maps walkable` lays them over a crop.
- `gamemap.webp`: the game map. `xi` shows it lined up, as `gamemap`.
- `texturemap.<trim>.webp`, `heightmap.<trim>.webp`, and `water.webp` if the map has water.
- `rooms.geojson`: the floor of each room.
- `style/tokens.css`: the classes you may use. `style/stencils.json`: the stencils.
- `gallery/`: spots in other zones, each as texture, heights and drawn map side by side, with a caption in `gallery.json`. Look through it before you draw, for the style and how plain the shapes are. It is not a source for this map, and you leave out the stairs and doors you see in it.
- `findings.json`: every finding, with what was said on it. One marked `earlier_run` is about an older drawing of this map: it asks nothing of you.
- `history.json`, when there: what earlier sessions of your role did on this map, and why. It is information, not an instruction: the editors' feedback and what you see yourself rank above it.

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
| add a shape | `./mgpy svgq.py add docks '<circle id="fountain" data-layer="landmarks" class="rm-s-building" cx="1104" cy="784" r="12"/>'` (add `rm-f-building` only where the game map fills it) |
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

Put each thing in the group of its area and name its drawing layer: `water`, `landmarks` or `decorations`.

- Simple, flat shapes: lines, circles, rectangles, polygons. Classes only from `tokens.css`, for dashes too (`rm-s-trail`). No inline styles, shading or hatching. No floor or wall classes, and no id the drawing uses.
- A stencil is `<use href="#rm-tower" x=".." y=".." width=".." height=".."/>`. Width and height are its `size_px`; x and y are the position minus its `anchor_px`.
- **Water**: `brief.md` lists all that shows from above. Draw it where the game's map shows it, within `water.webp`, up to or under its shore line, and stop at the floor. Draw open sea only a little way out: compose fades the edges with no floor and no drawn line within 8 px. Put no paper-coloured shape over the fade.
- **Landmarks**: every one the game's map has, drawn as it draws them: its outline and inner shapes where it draws an outline, gold fill only where it fills one. Never delete a landmark's shape to fit a label: move the label.
- **Decorations**: what explains the spot, such as trees, planters, plinths, or why floor is not walked. A room may stay empty; draw something in it where that helps.
- **One-way drops and gates**: a line with `rm-s-decoration rm-c-one_way`, and a small triangle with `rm-f-one_way`.
- **Stairs and door symbols**: none. compose leaves out a shape on a `stairs` or `doors` drawing layer, a tread or a door symbol, and your next round names each.

## The labels

- The text comes from a file here, never from memory. `note` says which: `gamemap:`, `brief:`, `feedback:`, `zone:` or `exits:`.
- A label sits between two of the grid's horizontal lines (every 128 px from y = 64), one turned on its side between two vertical ones, and never crosses a wall. Put it where the game map prints it, at the game map's size, and write that position in `note` as `gamemap: printed at (X, Y)`: `labelspot --rank` starts there. Only if it does not fit there: wrap it, make it a size smaller by giving it the next smaller type (`skill/labels.md`), or move it out and give it a leader, and say why in `note`.
- A label on or beside what it names, or where the game's map prints it, needs no leader; one far off does.
- A shop's leader ends on that room's floor. It may cross its own building's lines, the edges of water and one line more, the room's outline or the street's edge. It never runs along a line, and two leaders never run side by side closer than 12 px.
- The exit labels are in `labels.json` from the start. They are yours: move them to fit, inside the frame (64 to 1984), and keep their `id` and `link`. The arrow starts where the drawn road ends: move its start there if it does not.

## For the other roles

If the floorplan is wrong, do not draw over it. Write it in `handoff.json` `for` the `cartographer`; the reviewer reads it and decides. Put there too what the reviewer could take for a mistake, such as a known difference from the game's map.
`[{"id": "wall-across-path", "for": ["cartographer"], "text": "...", "applies_to": {"box": [880, 1010, 960, 1060]}}]`
`applies_to` is a `box` in px, a `sub_area` or a `feature`. The file is the whole list: keep what still holds. In everything you write, cite a remark by its id, not by who wrote it, and avoid the word "art": mg refuses or skips the text otherwise.

## Later rounds

You keep your session and folder until the run is over. Read the new message. The floorplan under your work has often changed, so you run even with no findings. When it changed, `previous/drawing.svg` is the old one: `./mgpy svgq.py diff previous/drawing.svg drawing.svg` lists the changes, `./mgpy svgq.py decor-vs-drawing` what of yours they touch.

Change what the findings and the drawing ask for and leave the rest. Answer each finding in `out/replies.json`, in the form the message shows. Use `refused` when you think the finding is wrong, and say why: the reviewer decides.

## Done

You have looked at the preview of every part of the map, every landmark and name of the game map is there, and each remark and finding has its answer.
