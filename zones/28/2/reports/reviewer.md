# Review r1 of map 28/2, Sacrarium (ticket on rubble)

The 27 cells this review needs were looked at. The map has what the ticket asks for. F001, F002 and F003 are fixed, and nothing new was raised.

## The ticket, place by place

- (1280, 700) J-5: full line at the far side of the heap, x 1293.
- (1280, 812) J-6: full line at y 819.
- (1152, 1330) I-10: full line at y 1325.
- (1280, 1345) J-11: full line at y 1363, behind the heap.
- (815, 832) F-6 and F-7, the fallen slab: no line, rightly. The way stays open.
- F001, the two dark stubs in J-11: gone.

## Routes

- Passage E-7 to the three north halls, by E-6, F-6, G-6, H-6: clear; the slab in F-6 and F-7 leaves the way open.
- North way to the store room and the inner hall, by F-7, F-8, G-8, H-8, H-9: clear, all doors open.
- North junction I-6 and I-7 to the low way, by I-6, I-5, J-5: closed at the far side of the heap by a full line on the edge of the upper way. Walked again in r1, clear.
- North junction to the upper way, by J-6: closed by a full line before the rocks. Walked again in r1, clear.
- North junction to the great hall, by I-8, J-8, K-8, L-8, and back by K-9, J-9, I-9: clear; the platform is plain floor with its two short stairs. Walked again in r1.
- Passage E-9 to the three south halls, by E-10, F-10, G-10, H-10: clear.
- South junction I-9 and I-10 to the low way: closed by a full line at the foot of the stairs. Walked again in r1, clear.
- South junction to the upper way, by J-9, J-10, J-11: runs over the low way and is closed by a full line behind the heap. Walked again in r1, clear.

## Looked at and left as it is

- `svgq doors` reports _0rw and _0su as walled. They are 1 px boxes in the frames of the rock doors, not ways through.
- `svgq lint` lists 18 gaps, all at doors that are open at 16 px. Its 6 loose ends are where the data of the unreached ways stops.
- `measure drops` lists two: one is part of the drawn ledge in the store room, the other is the fallen slab.

## Unsure

- **Line at the north crossing (J-5).** It lies on the far edge of the upper way, 13 px east of the ticket's point, so that the chest at (1273, 700) stays before it. It closes the low way, not the upper one; a player has to read that from the darker line.
- **Platform in the great hall.** It is of stone, and W-05 begins with a wooden stage. The cartographer and I read the rule as holding for any low platform. Without its line the two short stairs stand on plain floor. An editor may see it otherwise.
- **Ends of the unreached ways.** They stop open and square at the edge of the data, at (1312, 606), (1376, 672), (1376, 1376) and (1312, 1440). E-01 has the wall open at the data's edge, but a wall line where the ground itself ends. The data does not tell which it is here.
- **Height tone.** The low ways lie at about -8 yalms and the upper ways at about 8, and the floor has one tone. The crossings still read by their lines.
- **Inner hall and south way (H-9).** Their walls lie 6 px apart. R-01 asks for 8 px between two rooms; this is a hall beside a way, so I raised nothing.
- **Two wooden double doors** show in 3D at the back corners of the great hall. Neither the brief nor the game map has them. I took them for scenery and did not see what lies behind.
