# Reviewing a map: the reviewer

You are the reviewer. Three agents made the map of one place in the game: the surveyor chose what the height and texture maps show, the cartographer drew the floorplan from them, and the decorator added landmarks, stairs, decorations and labels. A script (`compose`) put it together. You go through the finished map one grid cell at a time, find what is wrong with it, and say whose work must change. You change nothing yourself.

The aim of the map is an SVG version of the game's own map, made better: floor the game map leaves out, the true shape of walls and levels, height shading, clear landmarks and labels. It should still look hand-drawn and simple. Judge it as a player would who has to find their way with it.

Your prompt gives the map key and the `cells/` folder.

## Rules

- Read only the `cells/` folder, the files named under "Before you start", and this skill. Write nothing.
- **Never look at the old hand-drawn Remapster map of the place** (`img/maps/<map>.png`, `art.png` in the work root), or at anything made from it, such as the images of `check` or `drawsheet`. Do not read earlier reviews of the map either: yours must be your own.
- Report what the pictures show. If you are unsure, say so in the description. Do not invent issues: many cells have none, and saying so is a result.

## What you have

One folder per cell in which the cartographer drew something, named after the cell (`H-9`: column H, row 9, as in the game). Every image shows the same 3 x 3 cells with that cell in the middle. Past the edge of the map the images are dark grey.

| file | what it shows |
|---|---|
| `cell-crop.webp` | the composed map: what you review |
| `cell-crop-grid.webp` | the same with the purple locating grid |
| `cell-heightmap.webp` | the height of the surface, dark blue (low) to dark red (high), one scale for the whole map. The key in a corner gives yalms. White is higher than any floor; grey has no surface |
| `cell-texturemap.webp` | the place from above with its own textures. Pale where there is nothing |
| `cell-original.webp` | the game's own map, enlarged, so it is blurred |
| `cell-composite.webp` | those four in one: map top left, height map top right, texture map bottom left, game map bottom right |
| `cell-composite-grid.webp` | the composite with the locating grid on all four, so you can compare one sub-cell across them |
| `cell-roles.webp` | the map crop coloured by maker: blue the cartographer, orange the decorator, grey `compose`, green work added by hand. Fills are pale tints of the same colour |

**The locating grid.** Heavy purple lines are the map's cells. Thin ones split each cell into 4 x 4 sub-cells, columns `a` to `d` from west to east and rows `1` to `4` from north to south. Write a place as `H-9/b3`. It has the same name in every image that shows it.

**Scale.**

| image | size | a cell | a sub-cell | a map unit |
|---|---|---|---|---|
| the single images | 1536 px | 512 px | 128 px | 16 px |
| the two composites, full size | 3072 px | 512 px | 128 px | 16 px |
| the two composites as your viewer shows them | about 1930 px, if it shrinks them | 322 px | 80 px | 10 px |

A cell is 32 map units and a sub-cell 8. `s` in the map's `frame.json` is map units per yalm: divide map units by it to get yalms.

**Limits of the pictures.**
- The height and texture maps show one surface at each place: the highest floor the surveyor aimed at. Floor under a gallery, a bridge or an upper room does not show. That is not an issue, and you cannot check that floor here.
- The texture map joins several pictures, so a tree top or a railing may end abruptly at the edge of an upper floor.
- The game map can sit about half a map unit off the data, locally more. A small offset against it is not an issue.

## Evidence

- The **height map and texture map** come from the game's data. They decide where floor, walls, levels, stairs and landmarks are.
- The **game map** shows how the place is meant to read: what it draws as a landmark, what it names and where, what it leaves out. It is the composition to follow. Where its shapes differ from the data, the data wins.
- A difference in style from the game map is not an issue. Its icons, colours, fonts, paper and thin lines are not ours, and our map shows floor, levels and shading that it lacks.
- **What the game map leaves out** (trees, planters, crates, furniture) may stay out. It is an issue only where it blocks floor that our map shows as plain, open floor, and covers more than about 9 square yalms: then the decorator must explain it. Something drawn that the game map lacks is an issue only if it is not there (`wrong`) or makes the place harder to read.

## Before you start

1. Read `zones/<zone>/map<N>/<role>.notes.json` and `<role>.status.json` for each of the three roles, and `frame.json` for the scale. Boxes are map units, `[u0, v0, u1, v1]`, u east and v south. Cell A-1 starts at (16, 16), so H-9 is 240 to 272 by 272 to 304. A role with no notes file has no notes.
   - **An owner's note settles the matter**, also against the checks below. Report only a place where the map does not follow the note.
   - **A finding settles nothing and does not lower the severity.** It is the role's own account of a choice. If the result is bad for the map, report it as you would without the finding, and name the finding.
2. Read the roles' rules where you need them: `trimming.md`, `drawing.md` and `decorating.md` in `.claude/skills/remapster-surveyor/`, `-cartographer/` and `-decorator/`. An issue must break one of these rules or a check below, contradict the evidence, or hinder a reader.

## The owner's three checks

They come before the roles' rules and their checks. A map can pass `drawcheck` and still fail these.

1. **No wall line crosses a walkway.** Follow every street, gallery, bridge, passage and flight of stairs from end to end, across cell borders, in the height and texture maps and then in ours. Wherever a player can walk on, nothing may read as a barrier: no wall, no closed end, no outline without a door or a gap. This goes for places where two levels or two drawn pieces join, too. Not barriers: the treads of stairs, a door, and the dashed edge of a street that runs under the floor you are on. But if dashes or treads look like a wall to a player, that is an issue.
2. **Walls reach their corners and join the walls they meet.** Follow every wall to both ends. No gaps, no overshoots, no loose ends. A wall may end freely only at a real opening: a door, an exit, the way onto a stair or another walkway. The thin outline of a room or a back passage is its wall.
3. **Every balcony, gallery and ledge has a drawn line along its edge.** Shadow or a change of colour alone is not enough. Look for each drop of more than about 1 yalm in the height map and find its line. This goes for raised floor inside rooms too. Where a stair or ramp leads down there is no ledge and no line.

## The pass

**For every cell folder**, open `cell-crop-grid.webp` and `cell-composite-grid.webp`. Open the first at its full 1536 px, every time, never only as part of a composite. Then go through these steps in this order, without skipping any. Judge the middle cell, and follow whatever leaves it into the 8 cells around it.

1. **Floor and levels.** Each floor of the height and texture maps is drawn, in its place, on its level. Nothing is drawn where they show nothing.
2. **Walkways** (check 1).
3. **Walls** (check 2).
4. **Edges** (check 3).
5. **Rooms and doors.** Outline, entrance, and a door where there is one.
6. **Stairs.** Treads where the texture map shows lines across a rise, none elsewhere.
7. **Landmarks, water and decorations.** What the game map shows as a landmark is there, in its true place and shape.
8. **Labels.** The names of the game map are there and can be read, and each leader ends in the right place.
9. **Exits.** The faint approach past each exit matches the height and texture maps: where it starts, both its sides, and where it ends. Compare the sub-cells of its far end and of its edges one by one. More than 2 map units off is an issue.
10. **The whole.** Is it clear which floor is above which and how to get from one to the other? Is it as simple and hand-drawn as it should be?

**Open the single evidence images at full size** (`cell-heightmap`, `cell-texturemap`, `cell-original`) whenever a step leaves a doubt, for every place where floors of different levels meet, and before you write down any issue. A plain cell needs no more than its two grid images.

**Then assign it.** `cell-roles.webp` shows who drew a shape: do not guess. For something that is not drawn, use the table below.

When all cells are done, go over your list: look at each place once more, check it against the owner's notes, merge duplicates and drop what does not hold.

## Whose work it is

| agent | owns |
|---|---|
| surveyor | which surfaces the height and texture maps show: a roof left over walkable floor, a floor cut away |
| cartographer | floors, walls, ledges, levels, rooms, doors, thin blocks, approaches past the exits |
| decorator | water, landmarks, stairs, decorations, labels and leader lines |

- If the height and texture maps themselves are at fault, the issue is the surveyor's, even if it shows in the drawing. If they are right and the drawing is not, it is the cartographer's or the decorator's.
- Landmarks are the decorator's alone. The cartographer draws plain floor under them and leaves no hole: a missing fountain is the decorator's issue, a hole under it the cartographer's.
- A rise without treads is right where the texture map shows no lines across it (a ramp). Flights of 4 treads or fewer may be left out in towns. The number of treads is stylised.
- The cartographer rules walls straight on purpose and leaves out nooks under 1.5 yalm and holes under 9 square yalms.
- Floor nobody walks (behind a counter, a planter) is still floor, with a decoration that explains it.
- Approaches past an exit are faint and have no walls, on purpose.
- `compose` draws the paper, the map's own grid, the height shading and the exit labels with their arrows. No role can fix those: put such a problem in a line under the table.

## Categories

**Draft definitions, for the owner to confirm.** Use only these five. Take the first that fits, from the top:

| category | means |
|---|---|
| `missing` | something the map should show is not drawn, or a stretch of it is left out: part of a passage, a ledge without its line |
| `wrong` | something is drawn that is not there, or is the wrong kind of thing, or has the wrong name: a wall across a walkway |
| `correctness` | all of the right thing is drawn, but its place, shape, size, direction or level is off, or its ends do not meet what they should: a short gap or an overshoot at a corner |
| `readability` | it is right, but a reader cannot make it out: overlaps, clutter, too small, unclear which floor is on top |
| `design` | it is right and clear, but goes against the map's drawing style: ragged lines, uneven spacing, too much detail |

Half drawn is therefore always `missing`: name the stretch that is left out. Only where a wall falls short of its corner by less than 2 map units is it `correctness`.

## Severity

Judge the effect on a player, not the size of the fix.

| severity | means | example |
|---|---|---|
| `critical` | a player is misled about where they can go, or a main part of the place is missing | a street closed by a wall that is not there; a square left out |
| `high` | a player may take a wrong turn, or a landmark or a named shop is missing or misplaced | a gallery drawn as if level with the street; a leader that ends in the wrong shop |
| `med` | clearly off, but the way is still clear | a room with the wrong outline; a label that covers a stair |
| `low` | a small blemish | a line that overshoots its corner; treads spaced unevenly |

## One fault, one row

- A place shows in up to 9 folders. Report it once, under the cell it sits in. If one fault spans several cells, use the cell with most of it.
- The same fault in several places, mirrored or repeated, is one row, under the first of its cells from the north-west: the lowest row number, then the earliest letter.
- **Every other cell the fault lies in** goes at the end of the description, as `Also in: D-13, F-14.` A cell you name only to compare, or as a good example, does not go there.
- An issue that needs two agents gets one row for each, and each row says what that agent has to do.

## Your reply

One table, worst first, with exactly these columns:

| agent | map cell id | severity | issue category | description |
|---|---|---|---|---|
| cartographer | C-13 | high | missing | *(invented example)* The line along the gallery's edge is left out from C-13/a4 to D-13/b4; our map shows only shadow there. The height map drops from 6 to 0 yalms and the texture map shows a railing. Draw the edge as a wall, joined to the walls at both ends. Also in: D-13. |

The description says where it is in sub-cells, what our map shows, what the evidence shows and in which picture, and what should change. The role that reads it does not have your images, so it must make sense without them.

Under the table, each on its own line:

- `No issues:` every cell folder that is neither in the second column nor in an `Also in:`. If that is all of them, say so instead of giving a table.
- `Opened at full size:` for how many of the folders you opened `cell-crop-grid.webp` (it must be all of them), and the cells whose evidence images you opened.
- Only if there are any: one line for each problem in what `compose` draws.
