# Notes, map 9/15

## Run of 2026-12-31, round 0
For the regeneration ticket about the exit to Promyvion - Vahzl. One finding, no remarks.
- F005, done: the stair corridor goes on past its exit at (704, 960), north to y 912, and fades out (floor-16). Nothing else in the drawing changed.
- The name and the arrow are the decorator's. The handoff says where they belong.
- Handoff: stair-corridor and stairs-west are brought up to date. corridor-tone is taken out, as the tone seam is gone (F002).
- This replaces two older points below: the fade that was tried and undone at this end, and the doubt about what lies past it.

Unsure:
- That this end is the exit is concluded from the open arch and from the brief, which has no other open end for it. The brief's own spot, (770, 1048), is set by hand and lies behind solid wall. Nobody has tried it in the game.
- `svgq.py finish` lists one gap, at (717, 960): two corridors 6 px apart, which is meant. It also lists seven drops of 1.2 to 2 yalms with no line, and none needs one: five are the rails and posts beside the stairs of the hall's middle platform (W-05), two are on the pit floor, where the pit is filled.

## Run of 2026-12-27, round 0
For the regeneration ticket. No findings and no remarks.
- Holes and pits: the hall's dark floor at -64 is now a pit (W-12), in three closed parts with `data-pit`. Its floor is taken out, and compose fills it. Shapes and places of the platforms are unchanged.
- No hole was seen in the floor of any room in the hall trim, so no `data-hole` is set.
- Exits: the ways past the west and east corridors now run to x 896 and x 1154, about as far as the game map draws them.
- Walls and floors: all ground is laid stone, so the straight walls and the laid floor stay. The styles inside the file are those of today.
- Rooms: none. The brief lists none, and the chambers are floor with walls (R-02).
- Labels are the decorator's. The handoff asks for "Elevator" at both lifts, and says where stairs are.
- Tone: other heights were tried and -78 / -48 / 42 kept. The stair corridor then gets darker as it goes down.
- Tried and undone: a fade at the open end of the stair corridor. F-04 shows floor that ends plainly with the data.

Unsure:
- The walk along the hall's south wall belongs to map 9/14's data. It stays because F001 settled it; F-04 and Z-02 speak for a short way only.
- The side walls of the stair corridor end square at (704, 960) in the preview. W-10 wants them tapered, which is compose's work.
- The climbing west and east corridors get no lighter tone from compose.

## Round 3
- F001, done: the side stairs lead to one walk along the whole south wall, over the pit, with a parapet at y 1050. Two passages open south from it to map 9/14 and fade out. The walk lies past this map's data and is taken from the whole-zone view. This replaces the short turns drawn in round 2.

## Round 1
First drawing. There were no notes and no findings.

## Drawn differently from the game's map
- The hall's platforms, bridges and lifts have edges, with a pit at -64 between them.
- The stair corridor west of the hall is added.
- The hall is open to the two passages in the north and to the corridors in the west and east.
- Three doorways are narrow, as in the data.

## Moved or left out on purpose
- Platform edges run on the outer side of the parapets; the traced lines were partly on the inner side.
- The landings at the hall's west and east doors are moved 2 px, to line up with the corridor walls.
- Left out: half-round wall columns, the piers and lift bases in the pit, the border of the dark tiles (no step), posts, and traced lines on the stair corridors' vault ribs.
- The upper west corridor goes on 13 px past its data, to clear the corridor under it.

## Unsure
- What lies past the end of the stair corridor at (704, 960). It is left open.
- Whether players ever stand on the pit floor.
