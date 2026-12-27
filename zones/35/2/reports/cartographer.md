# The Garden of Ru'Hmet, map 35/2: cartographer, rounds r0 and r1

There is no feedback on this map.

## Round r1
- **F001, fixed:** the ramp and the round platform in the central shaft are floor now, and the pit runs round them.
- **F003, partly:** the ramps in the ten hexagons have a line on each side. The lines stop about 5 px short of where the drop begins; longer ones were joined to the walls by compose and shut the floor beside the ramp.
- **F004, refused:** `mg tone` does not take a range under 120 yalms. The closest setting changed no colour at the points I compared, so no heights are set.

## How it is drawn
- The map repeats a few kinds of room. I measured each kind once and set it at its places, turned or mirrored (`scratch/build.py`). The lines are my own and carry no traced ids.
- All floor is laid floor, all walls are built walls.
- The five towers are floor with walls and not rooms, as the surveyor advised and the game map shows.
- All 11 doors in the brief are open. The openings are 10 to 12 px, for doors of 9 px.

## Moved or left out on purpose
- The gallery side rooms share one line with their neighbours; the data has two walls 2 to 3 px apart. Some of these walls moved by up to 3 px.
- Side rooms are plain chamfered squares; their small niches are left out.
- Left out: false doors in walls, wall fittings, the four columns in the middle hall, small bulges in the shafts of the long halls.
- The inner square of the corner plazas has no line: it is about 1 yalm lower, by a slope.
- Traced lines inside the hexagons are not used; the surveyor calls them wrong.

## Checks
- `lint` lists the free ends of ledges beside ramps, which are meant, and eight 2 px pieces of wall at the bridge ends.
- `reach` counts the five towers as islands; they are marked as meant.
- `drops` still lists places with no line. I looked at the list and its positions, not at each place: the tallest are the columns of the middle hall and wall edges, and most of the rest lie in the hexagons.

## Unsure
- **Hexagons at the ends of the towers.** The ring platform stands about 4.5 yalms over the lowest floor round it. Its edge has no ledge, only the sides of the ramp have.
- **Shafts as pits.** The views of maps 0, 1 and 3 were empty under the long hall I looked at. The floor at the bottom of the long halls is paved, so if people do walk there on some map, these are holes and not pits.
