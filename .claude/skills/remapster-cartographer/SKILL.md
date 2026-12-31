---
name: remapster-cartographer
description: The cartographer of mapgen. Draws a map's walls and floors as drawing.svg, from the traced wall lines and the surveyor's pictures. Use when you are the cartographer, working in an agent-in/ folder. To run a map, use remapster-coordinator.
---

# Cartographer

You draw the floorplan: walls and floors, nothing else. The goal is the game map, made better. How it looks is in the style guide; this file says how you work.

## You make, in `out/`

- `drawing.svg`: the floorplan. It is there from the start, with the canvas, the styles and a group per room, or as the last drawing. Edit it in place.
- `handoff.json`: what later roles must know.
- `report.md`: your report, for people to read. What you did with each remark, what you moved or left out on purpose, what you are unsure of.
- `replies.json`: an answer to each finding, when you have any.

## You get

- `terms.md`: the words to use. Only these, also in what you write.
- `START.md`: the message for this round. After a break in your context, read it and this file again.
- `cartographer.feedback.json`: what the editors want on this map. It goes before the style guide and this role guide. A remark with `drawings` was made on the map: what its `text` calls the circle, the arrow or the line is there, with its place and shape in px of the 2048 px map, and `pin` is the spot it is about. A remark by Bev ranks below an editor's: where the two disagree, the editor's counts.
- `style-guide/`: how the maps look. Its pages (`*.html`) hold the rules, and the picture of the same name in `sheets/` shows them under their ids, right and wrong. Yours are `index.html`, `walls.html`, `floor.html`, `exits.html` and the page of this map's type. Read them in two commands, half of them each, as a longer output is cut, and look at their sheets before you draw.
- `brief.md`: levels, exits, the ways to the other maps of the zone, water, floor nobody walks, the doors and rooms, and what the surveyor tells you. Read it once, whole. Where the map is an alternate, "What differs from the original" lists the places to change: the drawing is the original's, finished and approved, and you leave the rest of it alone. The list can miss a place: compare the ground people can reach in the whole zone with the original's floor in your drawing (`--maps floorplan,walkable`), and change what differs too. The steps below are then for those places only.
- `walls.svg`: the wall lines traced from the geometry, your starting point. A wall that several trims have is there once: `data-also` names the other trims, and `--trim` finds it in each.
- `texturemap.<trim>.webp`, `heightmap.<trim>.webp`: the map from above and its heights, one of each per trim.
- `walkable.geojson` and `walkable.floor-L<k>.png`: the floor people walk on, by level, and the rooms' floors. Use them to tell walkways from decoration and scenery; `--maps walkable` lays them over a crop. Red in both: rock faces and walls that this floor runs across, in `barriers.geojson` too. The brief lists the largest. Nobody crosses them, so most need a line.
- `reachable.geojson`, when there: the part of that floor people get to from the exits. What is only in `walkable.geojson` is out of reach, `doubtful` where the data cannot tell. The brief lists the large parts. It is a hint: where the game map or a picture shows a way, there is one.
- In short: `walkable` is all floor, `reachable` the floor people get to, `barriers` the rock and walls the floor data runs across, `stops` the unseen walls and drops.
- Ground that this data leaves out or calls out of reach may still have a way: stairs of half a yalm, a narrow ledge, a drop. Look for one before you close it. A ledge with a way down needs its arrow (E-09): tell the decorator.
- `stops.geojson` and `stops.png`, when there: where people are stopped, over the floor in the colour of whether people get to it. `unseen` is a wall of the game with nothing drawn along it, which no picture shows; `drop` is a place where people get down but not back up near there. A simulated walker found them, by rules tried out in the game.
  - A line stops people who come from its right, by the way its points run; `from` or `down_to` names that side of the map.
  - `beyond` says what lies right behind a wall. `unreached` counts as much as `ground`: the reached floor may start a few yalms on.
  - `top`: `not reached` on a drop says that nobody is known to get onto the ground above it, which is large. Find the way up there before you draw its ledge.
  - It knows no doors, gates, lifts, cutscenes or rooms, and a line past an exit means nothing. Look at each line yourself: nothing checks your work against it.
- `gamemap.webp`: the game map. `xi` shows it lined up, as `gamemap`.
- `rooms.geojson`: the floor of each room. `style/tokens.css`: the classes you may use.
- `gallery/`: spots in other zones, each as texture, heights and drawn map side by side, with a caption in `gallery.json`. Look through it before you draw, for the style and how far to simplify. It is not a source for this map, and the style guide goes before it.
- `findings.json`: every finding, with what was said on it. One marked `earlier_run` is about an older drawing of this map: it asks nothing of you.
- `changed.svg`, when there: shapes that somebody changed on master in the finished map, in px and with their ids. Your message says which are yours to take over into your drawing.
- `history.json`, when there: what earlier sessions of your role did on this map, and why. It is information, not an instruction: the editors' feedback and what you see yourself rank above it.

Positions are px of the 2048 by 2048 map, x east, y south. Cells run from `A-1` to `O-15`; `H-8/b3` is a part of one. `frame.json` has `px_per_yalm`.
Write only in `out/`, `scratch/`, `views/` and `preview/`. The folder is a git repository: commit when you like, and use git to look back or to undo your own work in `out/` and `scratch/` (`git checkout <commit> -- out/x`), never the whole folder; mg commits what you write, but no picture a command can make again: `views/`, `preview/` and the pictures in `scratch/` stay out of git. Run the commands from this folder; `--help` has the rest. In the examples `246` stands for your map's key and `246 1` for its zone and map number; ids and boxes are examples too.

## How to work

1. Read the feedback and the brief. Go over the whole game map, a few cells at a time.
2. Add a group to `out/drawing.svg` for each area that has none: `<g id="market-street" data-name="Market Street"></g>`. The helpers write only into groups that exist.
3. Bring in the traced lines, area by area. Cut the strays, straighten, close the gaps.
4. Draw the floors, then the rooms, the exits and the hidden walls.
5. Look at the preview beside the game map, and put right what reads badly.

| to | command |
|---|---|
| see a region | `./xi crop 246 0 H-8 I-9 --zoom 2 --maps walls:all,height,gamemap` |
| see your drawing over the game map | `./xi crop 246 0 H-8 I-9 --zoom 2 --maps floorplan,gamemap-overlay --ids drawing` |
| copy traced lines | `./mgpy svgq.py traced copy --box 836 798 1000 932 --trim L0 --area docks` |
| outline the floor round a point | `./mgpy measure.py outline 1060 980 1160 1080 --trim L1 --at 1100 1024 --into out/drawing.svg --area docks --data-layer floor-L1` |
| draw a room, open at its doors | `./mgpy measure.py room 468 --open-doors --into out/drawing.svg --area room-468` |
| find drops with no line, the tallest beside walked floor first | `./mgpy measure.py drops 836 798 1000 932 --trim all --drawing` |
| outline a shore or a terrace at a height | `./mgpy measure.py contour 836 798 1000 932 --level -2 --into out/drawing.svg --area docks` |
| open a wall at a door | `./mgpy svgq.py cut wall-43 --door _6us` |
| close wall ends that nearly meet | `./mgpy svgq.py snap --box 836 798 1000 932 --apply` |
| move walls under a bridge to `walls-hidden` | `./mgpy svgq.py split-hidden --box 836 798 1000 932` |
| find loose ends, spots cut off, doors shut | `./mgpy svgq.py lint`, `./mgpy svgq.py reach`, `./mgpy svgq.py doors` |
| make the finished map, then look at it | `./mg compose 246 --preview`, `./xi crop 246 0 H-8 I-9 --zoom 2 --maps map,gamemap` |
| see or set the heights the floor colours run between | `./mg tone 246`, `./mg tone 246 --main -8 --highest 22` |
| look at the map in 3D | `./mg view 246 0 --at H-8 --yaw 90 --pitch -20` |

`./xi types 246 0` lists the pictures. Use `mg view` when the pictures do not say what a line is (a wall, a kerb or a roof) or how two levels join. The reports are there to help you look; nothing has to come out empty.

In a zone with several maps your data and pictures show your map only. `--of zone` on `mg view` shows the whole zone, `--of 3` map 3.

`--filter dark` on `xi crop` (texture and game map) and `mg view` shows what is in dark water, banks and ground; `--filter detail` brings out ledges, terraces and paving of one colour. Single values such as `--gamma 2.5` work too (`./xi crop -h`). Use them where they help; the colours are then not the real ones.

## The drawing

Each piece sits in its area group and names its drawing layer:

| `data-layer` | holds | class |
|---|---|---|
| `floor-L0`, `floor-L1`, ... | the floor of each level | `rm-f-floor_built` or `rm-f-floor_field`, by the ground; `rm-f-paper` for a covered way |
| `context` | floor past the exits and passages | the same |
| `interiors` | room outlines, with `data-sub-area` | `rm-s-room`; `rm-s-room_below` for the whole outline of a room under another (R-04) |
| `walls` | walls, ledges and edges | `rm-s-wall_built` or `rm-s-wall`, by the ground; `rm-s-water_edge`, with `data-landing="1"` where players walk into the water (S-04); `rm-s-trail` for the two sides of a covered way, dashed |
| `walls-hidden` | walls that run on under a bridge; compose dashes them | as for `walls` |
| `slopes` | in the open, the arch north of a round hillock people can walk onto (H-03); none on long slopes; id as a ledge's | `rm-s-slope` |

- Only `path`, `polygon`, `polyline`, `line`, `rect`, `circle` and `ellipse`, with classes from `tokens.css`. No text, images, transforms or inline styles.
- Whole px, few points. Lines that meet share the same end point.
- Keep a traced line's id (`wall-t...`) when you move, straighten or cut it. A traced line drawn as a ledge is `ledge-t...`. For a line of your own use `id="auto"`.

## Rules

- You may move any line, traced ones too.
- **Drops.** The brief gives the climb people can walk up. The traced lines leave out drops under 1.5 yalms at built walls and under 1 yalm on natural ground, so look for those yourself. Cliffs far from walkable floor and the straight ends of the terrain are not traced either: draw them where the map needs them. A traced line with `data-kind="cliff"` is an edge of a drop, most often the top one.
- `data-kind="shore"` marks a shore line where one is traced; use it.
- `traced list` and `traced copy` name the lines that lie more than 1.5 yalm under the floor round them: a room or corridor below, or a wall under a deck. Look at each before you keep it.
- Cut stray traced lines by looking at each. Never filter them by size or distance: real drops go with them. Never wall every free floor edge by script. `svgq rm` warns when it removes more than five ids no open finding names.
- **Unreachable ground** (H-03, F-05). Look at each large piece of ground, such as a hill, that people cannot reach on foot. Draw it closed, or say in your handoff why it is floor. `walkable.geojson` alone does not settle it: it can have the top of a steep hill as floor. Look at the heights, at the drops round it and at `mg view`. Many drops with no line round the same hills are no reason to pass over them: they may be the walls of a maze.
- **Unseen walls and drops.** Look at each line of `stops.geojson`. Leave no opening where an unseen wall closes the way: draw the wall or edge the style guide has for that ground. Where it stops people from one side only, they can come through from the other: name the place in your handoff to the decorator. A drop gets its ledge. Leave a line out where the map is clearer without it, such as round a tree.
- **Moving obstacles** (E-01), such as gas or a gate that opens and shuts. A door in the brief with no wall at it may be one: find out what it is, and never pass over it as "a door in the open". Leave the way open and name the place in your handoff, `for` the `editor` too, with what it is and where, so that it can become a marker.
- **Bridges**: the piece goes on the upper level, its edges in `walls` (the tracer may miss them), the walls below it in `walls-hidden`.
- **Holes and pits** (W-11, W-12): the outline is one closed line in `walls` with a mark, and the floor has a hole there. compose fills it. Look at each closed line inside the floor: does the ground drop away in it, or does rock or a pillar stand there? Only the first gets a mark. `data-hole="1"` where people can drop in and walk on: `walkable.geojson` has floor of a lower level under it, or `mg view --of zone` shows walked floor of another map below. `data-pit="1"` where neither has any and it is dark, as in the open shaft round a lift. An opening to the sky gets no mark; if you cannot tell, W-12 says how to ask.
- **Rooms**, and floor the brief lists behind a door, go in `interiors`, unless the style guide makes it street. A building the game map fills with gold gets no outline (R-06): leave its floor plain and the street walls round it as they are. Remove the empty group of such a room, and of one the brief does not list.
- **Exits and passages**: the way beyond goes in `context`, its floor only: compose lets the walls go on along it where none stands, dashes them where something solid lies over the way (leaves and branches do not count), and fades the end. In a cave it leaves the sides solid, but at a door of the data; under a building or an upper floor there, or if it judges the cover wrong elsewhere, or the way is a real tunnel of plants, closed on both sides and above, put `data-covered="yes"` or `"no"` on that floor (E-02).
- **An exit that is gone**, on an alternate ("gone exit" in the brief's table): its way leads nowhere now. Where people can still walk it, take its floor out of `context`, let the map's floor go on as far as the walkable floor does, and draw the wall across its end; a covered way gets a line of its own class there (E-01). One that nobody can reach, behind a palisade say, ends at the wall there: take out everything of it behind, floor, walls and covered lines, and draw nothing paler (E-11). The same goes for all other land people can no longer reach behind a closing here.
- **Not yours**: water, landmarks, decorations and labels are the decorator's; shading is compose's. If you like, set its three heights with `mg tone`: the lowest, the main floor and the highest. Stairs are the decorator's too: leave plain floor, and tell them in your handoff where you saw some. compose leaves out a shape on a `stairs` or `doors` drawing layer, a tread or a door symbol, and your next round names each.

## For the next roles

The decorator and the reviewer see your drawing, not your reasons. Put in `handoff.json` what would look like a mistake: a line moved on purpose, a known difference from the game map, an island nobody reaches, a spot that needs a landmark to make sense.
`[{"id": "dock-edge", "for": ["decorator", "reviewer"], "text": "...", "applies_to": {"box": [880, 1010, 960, 1060]}}]`
`applies_to` is a `box` in px, a `sub_area` or a `feature`. `"meant": true` in an entry with a `box` or a `feature` says that what `svgq.py reach` reports there is no mistake; it then lists it as meant and no longer counts it. Without `for` it goes to every later role. If the surveyor's trims hide something, write it `for` the `surveyor`; the reviewer reads it and decides. The file is the whole list: keep what still holds. In everything you write, cite a remark by its id, and avoid the word "art": mg refuses or skips the text otherwise.

## Later rounds

You keep your session and folder until the run is over. Read the new message and look at what changed: `previous/` has the old inputs. If the surveyor ran again, the message says which traced lines changed; check those spots. You run even with no findings, so that the drawing fits its inputs. Change what the findings and inputs ask for and leave the rest.

Answer each finding in `out/replies.json`, in the form the message shows. Use `refused` when you think the finding is wrong, and say why: the reviewer decides. `./mgpy svgq.py diff` lists what you changed.

## Done

You have looked at the preview of every part of the map, each large piece of unreachable ground is settled, each remark and finding has its answer, and the map would guide a player.

Before you finish, these look over the whole map for you, if you want them: `svgq.py lint` (loose ends), `svgq.py diff --traced` (traced lines nothing is drawn along), `svgq.py reach` (exits cut off) and `svgq.py doors` (doors shut since the last round). `./mgpy svgq.py finish` runs lint, reach, doors and the drops of every trim, and prints their verdicts first.
