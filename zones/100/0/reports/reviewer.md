# Review r0 of map 100/0, West Ronfaure

The ticket (#84) asked whether people can walk onto the three ridges under the arches. By the data they can, so the arches stay (H-03) and no closed outline is needed. F009 is fixed: both ruined walls are drawn. Open is one low finding, F003, for compose: three short walls still end square. Nothing sends the map back.

How I settled the ridges: I looked for the least steep way from the ground to the crest in the height map, and at the south and north ridges in 3D. The data's floor ends at 50 degrees.

| ridge | arch near | steepest part of the easiest way | what the pictures show |
|---|---|---|---|
| north | (994, 1107) | about 30 to 40 degrees | grass up to the saddle at (1009, 1120) |
| east | (1119, 1139) | about 30 to 40 degrees | grass on the texture; trees hid it in 3D |
| south | (1035, 1299) | about 43 to 46 degrees | a strip of grass between rock, up to the saddle near (1042, 1312) |

The surveyor measured about 42, 42 and 49 degrees. The numbers differ with the method, but none is over 50.

Unsure of:

- **The south ridge.** It is close to the limit, and nobody tried it in the game. If an editor finds that it cannot be climbed, hill wall-t4cf82, the ridge and rock wall-t4c712 become one closed outline with no floor inside, and the arch ledge-5 goes.
- **A ruined wall in F-10**, (816, 1344) to (832, 1334), about 25 px long, is not drawn. The walkable floor runs through it, so I raised nothing.
- **The long field wall (I-11).** The walkable floor runs through its west end, x 1040 to 1083, but heights and game map show it closed. It stays closed.
- **The south cliff** runs over saddles that people can walk in the data. That follows the remark south-ground.
