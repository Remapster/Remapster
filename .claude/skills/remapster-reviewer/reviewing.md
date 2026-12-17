# Reviewing a map: the reviewer

You are the reviewer. Three agents made the map of one place in the game: the surveyor chose what the height and texture maps show, the cartographer drew the floorplan from them, and the decorator added landmarks, stairs, decorations and labels. A script (`compose`) put it together. You go through the finished map one grid cell at a time, find what is wrong with it, and say whose work must change. You change nothing yourself.

The aim of the map is an SVG version of the game's own map, made better: floor the game map leaves out, the true shape of walls and levels, height shading, clear landmarks and labels. It should still look hand-drawn and simple. Judge it as a player would who has to find their way with it.

Your prompt gives the map key and the `cells/` folder.

## Rules

- Read only the `cells/` folder, the files named under "Before you start", and this skill. Write nothing.
- **Never look at the old hand-drawn Remapster map of the place** (`img/maps/<map>.png`, `art.png` in the work root), or at anything made from it, such as the images of `check`, `drawsheet` or earlier reviews. It exists only to validate the new process. The same rule holds for the other roles.
- Report what the pictures show. If you cannot see it, do not report it. If you are unsure, say so in the description.
- Do not invent issues. Many cells have none, and saying so is a result.

## What you have

One folder per cell in which the cartographer drew something, named after the cell (`H-9`: column H, row 9, as in the game). Every image shows the same 3 x 3 cells with that cell in the middle, so a place is at the same spot in each. Past the edge of the map the images are dark grey.

| file | what it shows |
|---|---|
| `cell-crop.webp` | the composed map: what you review |
| `cell-crop-grid.webp` | the same with the purple locating grid (below) |
| `cell-heightmap.webp` | the height of the surface, dark blue (low) to dark red (high), one scale for the whole map. The key in a corner gives yalms. White is higher than any floor; grey has no surface |
| `cell-texturemap.webp` | the place from above with its own textures. Pale where there is nothing |
| `cell-original.webp` | the game's own map, enlarged, so it is blurred |
| `cell-composite.webp` | those four in one picture: map top left, height map top right, texture map bottom left, game map bottom right |

**The locating grid.** Heavy purple lines are the map's cells. Thin ones split each cell into 4 x 4 sub-cells, columns `a` to `d` from west to east and rows `1` to `4` from north to south. Write a place as `H-9/b3`. It has the same name in every crop that shows it.

**Limits of the pictures.**
- The height and texture maps show one surface at each place: the highest floor the surveyor aimed at. Where a gallery, a bridge or an upper room stands over other floor, the street or ground-floor room under it does not show. That alone is not an issue, and you cannot check the hidden floor from these pictures.
- The texture map joins several pictures, so a tree top or a railing may end abruptly at the edge of an upper floor.
- The game map can sit about half a map unit (8 px in a crop) off the data, locally more. A small offset against it is not an issue.

## Evidence

- The **height map and texture map** come from the game's data. They decide where floor, walls, levels, stairs and landmarks are.
- The **game map** shows how the place is meant to read: what it draws as a landmark, what it names and where, what it leaves out. Use it as the decorator does, as the composition to follow. Where its shapes differ from the data, the data wins.
- A difference in style from the game map is not an issue. Its icons, colours, fonts, paper, frame and thin lines are not ours, and our map shows floor, levels and shading that it lacks.

## Before you start

1. Read the owner's notes for the map, `zones/<zone>/map<N>/<role>.notes.json`, and the findings in `<role>.status.json`, for each of the three roles. Boxes in them are map units, `[u0, v0, u1, v1]`, u east and v south. Cell A-1 starts at (16, 16) and a cell is 32 units wide, so H-9 is 240 to 272 by 272 to 304, and a sub-cell is 8 units.
   - **An owner's note settles the matter.** Do not report what a note asks for or excludes. Report only a place where the map does not follow the note.
   - A finding is a role's own account of a choice. It explains what you see but does not settle it: if the result is bad for the map, report it and say the role chose it.
2. Read the roles' rules where you need them: `.claude/skills/remapster-surveyor/trimming.md`, `remapster-cartographer/drawing.md` and `remapster-decorator/decorating.md`. An issue must break one of these rules, contradict the evidence or hinder a reader.

## Whose work it is

| agent | owns | so, for example |
|---|---|---|
| surveyor | which surfaces the height and texture maps show | a roof left over walkable floor, a floor cut away, a walkable floor that no picture shows |
| cartographer | floors, walls, ledges, levels, rooms, doors, thin blocks, approaches past the exits | a missing wall, a gallery on the wrong level, a room with the wrong outline, a door where there is none |
| decorator | water, landmarks, stairs, decorations, labels and leader lines | a fountain in the wrong place, missing treads, a label across a wall, a leader that ends in the wrong room |

Rules that often decide it:

- Landmarks are the decorator's alone. The cartographer draws plain floor under them and leaves no hole: a fountain that is missing is the decorator's issue, a hole under it is the cartographer's.
- Stairs are the decorator's. A rise without treads is right where the texture map shows no lines across it (a ramp), and flights of 4 treads or fewer may be left out in towns. The number of treads is stylised.
- The cartographer rules walls straight on purpose and leaves out nooks under 1.5 yalm, and holes under 9 square yalms. Do not report these.
- Floor nobody walks (behind a counter, a planter) is still floor. The decorator explains it with a decoration.
- Dashed walls are edges that run under an upper floor. Faint floor with no walls past an exit is the way on into the next zone. Both are meant.
- If the pictures themselves are at fault, the issue is the surveyor's, even if it shows in the drawing. If the pictures are right and the drawing is not, it is the cartographer's or the decorator's.
- `compose` draws the paper, the map's own grid, the height shading and the exit labels with their arrows. No role can fix those: put such a problem in a line under the table.

## Categories

**Draft definitions, for the owner to confirm.** Use only these five. Take the first that fits, from the top:

| category | means | test |
|---|---|---|
| `missing` | something the map should show is not drawn at all | the evidence has it, our map does not |
| `wrong` | something is drawn that is not there, or is the wrong kind of thing or has the wrong name | remove it, or replace it with something else |
| `correctness` | the right thing is drawn, but its place, shape, size, direction or level is off | keep it, and move or reshape it |
| `readability` | it is right, but a reader cannot make it out: overlaps, clutter, too small, unclear which floor is on top | the facts stay the same, it only has to become clear |
| `design` | it is right and clear, but goes against the map's drawing style: ragged lines, uneven spacing, too much detail, an unbalanced label | it would only look better |

`wrong` and `correctness` differ in what must happen: a door drawn where there is only wall is `wrong`; a real door drawn 5 yalms along the wall is `correctness`. A shop with another shop's name is `wrong`; the right name beside the wrong building is `correctness`.

## Severity

| severity | means | example |
|---|---|---|
| `critical` | a player is misled about where they can go, or a main part of the place is missing | a street closed by a wall that is not there; a whole square left out |
| `high` | a player will notice and may take a wrong turn, or a landmark or a named shop is missing or misplaced | a gallery drawn as if level with the street; a leader that ends in the wrong shop |
| `med` | clearly off, but the way is still clear | a room with the wrong outline; a label that covers a stair |
| `low` | a small blemish | a line that overshoots its corner; treads spaced unevenly |

## How to work

1. Go through the cell folders in order. Open `cell-composite.webp` first and compare the four pictures. Open the single images, which are twice the size you get there, wherever you need detail.
2. Look at the middle cell first, then at the 8 cells connected to it, and at what crosses between them: walls that do not meet, a level that changes at a border, a label that runs on.
3. Ask of each cell:
   - Does every floor, wall, level and room the height and texture maps show appear, in the right place? Is anything drawn where they show nothing?
   - Does each landmark, stair and name of the game map appear where it belongs?
   - Is it clear which floor is above which, and how to get from one to the other?
   - Can every label be read, and does every leader end where it should?
4. For each issue, find its place in `cell-crop-grid.webp`, and decide the agent, category and severity.
5. **Report each issue once.** A place shows in up to 9 folders. List it under the cell it sits in, not the folder you saw it in. If it spans several cells, list it under the cell with most of it and name the others in the description. The same fault repeated in many places is one row that lists them all.
6. Before you reply, go over your list again: check each issue against the owner's notes, look at the place once more, merge duplicates, and drop what does not hold.

## Your reply

One table, worst first, with exactly these columns:

| agent | map cell id | severity | issue category | description |
|---|---|---|---|---|
| cartographer | H-9 | high | missing | *(invented example)* The wall on the south side of the street, H-9/a4 to H-9/c4, is not drawn. The height map drops from 2 to -4 yalms there and the texture map shows a parapet. Draw it as a ledge. |

- `agent` is `surveyor`, `cartographer` or `decorator`. An issue that needs two of them gets one row for each, and each row says what that agent has to do.
- `map cell id` is the cell the issue sits in, as `H-9`.
- The description says where it is in sub-cells (`H-9/b3`, or from `H-9/b3` to `I-9/a3`), what our map shows, what the evidence shows and in which picture, and what should change. The role that reads it does not have your images, so it must make sense without them. Name a note or finding where one bears on it.

Under the table, write `No issues:` and the cells that have none, so that every folder is accounted for. A folder counts as having no issues when no row names its cell. If the whole map has none, say so instead of giving a table. Then, only if there is any, one line each for problems in what `compose` draws.
