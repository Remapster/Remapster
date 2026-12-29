# Review r0 of map 275/12, after the zone review

The map has not changed. F001 (corridors narrower than on the other maps) is accepted as it is: the cartographer refused it with good reason.

- In 3D the walls stand 8 yalm (about 12.8 px) apart, in four places on this map. The 18 px in walkable.geojson and the texture include floor behind the walls.
- Just past the four passages, on 275/11, 275/10, 275/14 and 275/0, the corridors measure 8 yalm too.
- **For the zone review or the editors:** by the zone review, 275/2, 275/10, 275/11, 275/13 and 275/14 draw their corridors 18 px wide. By the data those are the ones to correct. If 18 px is wanted for the whole zone, as on the game map, this map has to be widened instead.

## The first look

No findings. All 18 cells were looked at, and the halls, the dividing wall, the bent corridor and the four passages also in 3D.

## Where the map differs from the game map, and why I agree

- The south hall is divided by a wall up to the ceiling, with one door, _7m0. The game map draws one rectangle.
- The outer walls of both big halls come forward in the middle. In 3D the wall itself does so, not only the stone at its foot.
- Four passages to other maps are open where the game map draws a closed wall. Three are empty doorways in 3D; the west one of the south hall has a door, _7mr.
- Corridors are 12 px wide, on the traced wall lines. The floor in the texture is about 18 px wide, as the model runs on behind the walls.

## Checks that are not OK, and why that is fine

- doors: _7mr has no line because it is an open passage, in the right place and width.
- drops: the six places are lamps in the south hall and the sill of door _7m0. The 12 others have a drawn line just off them.

## Unsure

- The title says [U1], the game map's title says [U]. mapgen writes the title, so I raised nothing. The editors may want to look.
- The south hall lies 10 yalm below the main floor and has the same tone, as one step of tone is 15 yalm. By the style guide this is right for a map with little height; the northeast hall, 20 yalm up, is lighter.
- I have the 3D model of the neighbouring maps, but not their drawings. I take their 18 px from the text of F001, and I cannot say whether they are drawn open at the same four passages. I did not measure 275/2 and 275/13.
