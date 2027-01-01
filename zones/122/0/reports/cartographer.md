# Report, 122/0 (Ro'Maeve), round r0, cartographer

This run is for the ticket of 2026-12-31. Only the spots it names changed; the rest is the drawing of 2026-12-28.

## Remarks and findings

- **ticket-2026-12-31**: its F001 and F003 are done, see below. F002 is the decorator's, F004 is for compose.
- **F001**: the covered way at each round junction ends at the hall's mouth, sides and floor. The side across from the named one moved 3 px, to meet its wall.
- **F003**: the south edge of the land runs on at y 1452 to x 84 and x 1960, as a pale line.
- **F004**, only looked at: in my preview a dark patch still lies on the walk at about 295,1070, and one at about 98,1230. At 148,1060 there is next to nothing. I looked closely at the outer hall west only.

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

- `svgq.py finish` lists 37 drops with no line, the same as before this round; the tallest are 6.4 yalms, at 860,950 and 1188,950. I did not look into them, as no remark or finding names them.
- Whether the 12-yalm land is really out of reach. I measured the walls and ramps; I could not test it in the game.
- Built or natural: the stone is worn everywhere, and the split between the two is my choice.
- The dashed lower chambers make the outer side of each hall busy. If it reads badly, they are the first thing to thin out.
- The pale cliff lines follow the game map loosely; it draws more arcs than I kept.
