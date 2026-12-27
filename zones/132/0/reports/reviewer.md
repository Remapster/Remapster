# Review r0 of 132/0, Abyssea - La Theine

No findings. I looked at all 14 spots and at the whole map beside its original, the game map and the texture map.

## What I am unsure of

- **Gap in the ledge at H-9 (1034,1215 to 1051,1211).** It stays open: in 3D a grass ramp climbs through it. But the rock face beside the ramp drops up to 3.9 yalms from about x 1040 to 1054 and has no line there. The way is only a few px wide, so a line would make it look shut. The original has the same gap.
- **Low ruined walls at H-9 (1000,1160 to 1064,1186).** About 1.3 to 2.6 yalms high, seen in 3D. The map does not draw them, nor does the original or the game map. The table lists no change there, so I take them to be in both zones; I have no geometry of the original to check that.
- **The marker maw_abyssea_right (620,358)** lies on the rock, about 8 px west of the drawn wall. The wall follows the foot of the rock, so I do not doubt the wall, but the marker's place may need a look.
- **The Ephemere.** This zone's game map prints no names. The name is kept from the original, and nothing here confirms it. Its leader crosses three lines, as on the original.

## The checks

- lint: one loose end that the original does not have, ledge-t0554a, at the gap above.
- reach: three closed gorges, all meant. Their tunnels are gone in the game, so the reason holds.
- doors, labels, decor: nothing. leaders: only the one the original has too.
- drops: 5321 with no line beside walked floor. The data counts the rock round the plateau as walked floor. I did not go through them one by one; I read the tallest in the list and measured those at the H-9 gap.
