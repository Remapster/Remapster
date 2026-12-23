import json
D=['decorator','reviewer']
h=[
("east-stairs-drawn",D,"The staircase of the east hall is drawn, though the game's map leaves it out: a floor-L1 piece (landing and upper flight) with its edges as walls, because it drops up to 12 yalm. The upper flight runs over the hall floor: people come in by the north door at (1120,965) and walk on south under the line at y 979. That line is the edge of the stairs overhead, no wall. The gap at (1130,1024) is the foot of the stairs. The top at (1132,972) leads to map 9/5.",[1092,964,1148,1048]),
("open-pits",D,"The closed outlines without floor are open drops: north hall, west hall, the room at (1056,864) and the room at (864,1056). The outer line is the far wall, as on the game's map. Nobody walks there.",[836,836,1084,1084]),
("floor-hole",D,"The small square is a real hole in the floor, where people drop down; no pillar.",[1050,1178,1062,1190]),
("lift-circle",D,"The lift shaft is drawn as a circle of radius 57 from its wall ring; the data has no mesh for its floor. It is open only to the south room. The curve across that opening on the game's map is left out, because people walk through there.",[964,964,1084,1096]),
("north-west-room-closed",D,"The brief lists a way to 9/7 at (960,864). In 3D the west wall of this room is unbroken on the room's side, and the game's map draws it closed too. So the wall is closed, and the strip of floor behind it is left out.",[956,848,970,880]),
("stepped-passage-end",D,"The passage at the north-west runs on into map 9/5: its end is open on purpose and fades.",[890,848,928,880]),
("glacier-bend",D,"Past the zone line the way to Beaucedine Glacier is drawn straight and fading, as on the game's map. In the data it turns south at x 1395.",[1356,1136,1424,1168]),
("doorways-narrow",['reviewer'],"Doorways are drawn 10 px wide, as in the data. The game's map draws the whole alcove open.",[836,836,1212,1212]),
]
json.dump([dict(id=i,**{'for':f},text=t,applies_to={'box':b}) for i,f,t,b in h],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write("""# Pso'Xja 9/6, round 1

No notes and no findings this round.

## Drawn
- All rooms, halls and passages, on the traced lines; 2 px double walls became one line, pillars and jogs left out.
- The two stepped passages: walls closed along the floor edge.
- The lift shaft as a full circle, open to the south room.
- The open pits: outlined, without floor, as on the game's map.
- The staircase of the east hall, which the game's map leaves out.

## Moved or left out on purpose
- The slight bulge of the walkway edge in the north and west halls is a straight line, as on the game's map.
- `wall-tc7874` and `wall-t9813d`: edges of the partial floor data in the lift shaft, no walls.
- `wall-td9c2c`: the bend of the glacier passage past the zone line.
- The floor strip at (962,864), behind the closed west wall of the north-west room.

## Unsure
- The line at y 979 in the east hall is the edge of the stairs overhead. It crosses the way in from the north door and may read as a wall.
- The brief lists a way to 9/7 at (960,864); pictures and game map show a closed wall. A hidden way there is not ruled out.
- `_i9x` at (883,1056) covers a 51 px stretch of floor and is no normal doorway; the floor there is drawn plain.
""")
