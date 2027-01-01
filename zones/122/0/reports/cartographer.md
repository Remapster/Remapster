# Report, 122/0 (Ro'Maeve), rounds r0 and r1, cartographer

This run is for the ticket of 2026-12-31. Only the spots that it and the findings name changed, and one more ledge (see F005); the rest is the drawing of 2026-12-28.

## Remarks and findings

- **ticket-2026-12-31**: its F001 and F003 are done, see below. F002 is the decorator's, F004 is for compose.
- **F001**: the covered way at each round junction ends at the hall's mouth, sides and floor. The side across from the named one moved 3 px, to meet its wall.
- **F003**: the south edge of the land runs on at y 1452 to x 84 and x 1960, as a pale line.
- **F004**, only looked at: in my preview a dark patch still lies on the walk at about 295,1070, and one at about 98,1230. At 148,1060 there is next to nothing. I looked closely at the outer hall west only.
- **F005** (r1): the 3-yalm step across the inner ring road has a ledge from wall to wall, in F-10 and J-10. A search of the height maps for more steps of this kind gave one: the side of the ramp south-west of the pool, in E-9 and K-9. It has a ledge too.
- **F007** (r1): the ledge of the raised strip runs on to where the step falls to about half a yalm.
- **F008** (r1): the six floors have the corners of their lines. No wall moved.

## What is drawn

- The west half is drawn from the traced lines and mirrored about x = 1024 for the east. The outer halls are the north halls reflected across the round junction; three alcoves that differ have their own outlines. I laid the drawing over the texture maps on both sides.
- Halls, causeway, plazas: built walls and laid floor. The ruins between them: natural walls and ground.
- More than the game map shows: the alcoves of the halls, the lower chambers (dashed where a floor lies over them), the chambers by the middle ring, and the tunnels (dashed sides).

## Moved or left out on purpose

- The flat land at about 12 yalms is paper, as on the game map. The walkable data has parts of it, but I found no way up.
- The groups for rooms 518, 522 and 523 are gone. People walk through all three and the game map draws them as open ground, so they are floor with walls.
- One bar across each hall instead of the game map's two: the data has only stubs of the second.
- The outermost alcoves are cut at the map's frame.
- Where an alcove's wall and the hall's wall stand 5 to 8 px apart, one line stands for both.

## Unsure

- `svgq.py finish` still lists 35 drops with no line. I looked at the tallest, at 860,950, in the height map: it is the top of the wall beside a wall line that is drawn. I did not go through the rest of its list one by one.
- That people can only get down the step of F005 comes from its height; I could not test it in the game.
- Whether the 12-yalm land is really out of reach. I measured the walls and ramps; I could not test it in the game.
- Built or natural: the stone is worn everywhere, and the split between the two is my choice.
- The dashed lower chambers make the outer side of each hall busy. If it reads badly, they are the first thing to thin out.
- The pale cliff lines follow the game map loosely; it draws more arcs than I kept.
