# Review r0 of map 28/2, Sacrarium (ticket on rubble)

All 49 cells were looked at. The map does not have what the ticket asks for: only compose ran, and the drawing is the old one. For the cartographer: one medium finding (four ways closed by rubble have no wall line), one low finding (line along the low platform in the great hall), and F001, still open.

## The ticket, place by place

- (1280, 700) J-5, (1280, 812) J-6, (1152, 1330) I-10, (1280, 1345) J-11: rocks fill the way, no line across. Raised as one finding, with the two ends of each line.
- (815, 832) F-6 and F-7, the fallen slab: about 9 px of reached floor stay free. No line, rightly.
- F001, the two dark stubs in J-11: still there.

## Routes

- Passage E-7 to the three north halls, by E-6, F-6, G-6, H-6: clear; the slab in F-6 and F-7 leaves the way open.
- North way to the store room and the inner hall, by F-7, F-8, G-8, H-8, H-9: clear, all doors open.
- North junction I-6 and I-7 to the low way, by I-6, I-5, J-5: looks open under the crossing, but the heap closes it. Raised.
- North junction to the upper way, by J-6: looks open at the rocks, but is closed. Raised.
- North junction to the great hall, by I-8, J-8, K-8, L-8, and back by K-9, J-9, I-9: clear; the platform's front reads as a wall. Raised as low.
- Passage E-9 to the three south halls, by E-10, F-10, G-10, H-10: clear.
- South junction I-9 and I-10 to the low way: looks open at the rocks, but is closed. Raised.
- South junction to the upper way, by J-9, J-10, J-11: looks open at the crossing, but the heap closes it. Raised.

## Looked at and left as it is

- `svgq doors` reports _0rw and _0su as walled. They are 1 px boxes in the frames of the rock doors, not ways through.
- `svgq lint` lists 18 gaps, all at doors that are open at 16 px. Its 6 loose ends are where the data of the unreached ways stops.
- `measure drops` lists two: one is part of the drawn ledge in the store room, the other is the fallen slab.

## Unsure

- **Line at the north crossing (J-5).** The heap lies under the upper way. I asked for a full line along the far edge of the upper way, x 1293, so that the chest at (1273, 700) stays in front of it. A line at x 1280, as the ticket's point has it, would be dashed under the upper way and hard to read.
- **Platform in the great hall.** W-05 names a wooden stage, hut floor or platform. This platform is of stone, so an editor may want to keep its line.
- **Ends of the unreached ways.** They stop open and square at the edge of the data, at (1312, 606), (1376, 672), (1376, 1376) and (1312, 1440). E-01 has the wall open at the data's edge, but a wall line where the ground itself ends. The data does not tell which it is here.
- **Height tone.** The low ways lie at about -8 yalms and the upper ways at about 8, and the floor has one tone. The crossings still read by their lines.
- **Inner hall and south way (H-9).** Their walls lie 6 px apart. R-01 asks for 8 px between two rooms; this is a hall beside a way, so I raised nothing.
- **Two wooden double doors** show in 3D at the back corners of the great hall. Neither the brief nor the game map has them. I took them for scenery and did not see what lies behind.
