# Review r1 of map 61/0, Mount Zhayolm

12 of 12 cells looked at. The one finding for a role is fixed, and nothing is new. What is open is for compose and data, so nothing sends the map back.

| finding | for | severity | now |
|---|---|---|---|
| F013 | decorator | medium | fixed: the teleport to Aht Urhgan Whitegate has its name |
| F014 | compose | medium | open: the numbers of the signs z1p6 (G-7) and z1p0 (M-7) lie on a wall and on the coast |
| F016 | data | medium | open: the jump from the south tip to the south islet is not shown |
| F015 | compose | low | open: the signs of z1p6, z1p4 and z1pg lie on walls |
| F007 | compose | low | open: wall-8 and wall-9 end square |

The ticket is met for seven of the nine numbers. F014 is the rest of it.

## The ticket

Halvung has nine exits here, so the finished map shows signs with a number (E-12), not names with a second line. The decorator placed the names as the ticket asks, but none of them is on the finished map. mapgen places the numbers, so what is left to do there is for compose.

- Clear and close to their sign: z1p2, z1p4, z1p8, z1pa, z1pc, z1pe, z1pg.
- Not clear: z1p6 (on wall-1) and z1p0 (on the coast wall-112).

## Routes

- z1pa to the north-west canyon and on east to the middle canyons: G-6, G-7, H-7, I-7. Clear.
- z1pm to the canyon south of the tunnel: G-6, G-7. It runs under the canyon; the dashes show it. Clear.
- z1p6 to the canyon with the ramparts: H-7, H-8, G-8. The way is clear; its sign and number lie on the rampart, raised.
- North canyons to the ramparts and through the gates: I-7, I-8. The gates read as ways through. Clear.
- z1p4 by the covered way to J-8 and the south canyon: I-9, I-8, J-9, J-8. Clear; its sign lies on wall-33, raised.
- South canyon to the south tip: H-9, I-9, I-10. The tip gives no hint of the way to the islet, raised.
- J-7 by the covered way to K-8: ledge-7 and its red arrow show the drop to the east. Clear.
- z1p2 to L-8 and by the covered way to L-6: K-8, L-8, L-7. Clear.
- L-6 to z1p0: L-7, M-7. The way is clear; its number lies on the coast, raised.
- J-7 to the small room in K-6 and on to Lebros Cavern: the name explains the way that fades out. The teleport in the room has its name since r1. Clear.
- z1pc through the north canyon of Vozold Island to both ways to Navukgo Execution Chamber: E-6, D-6, C-7, D-7, D-8. ledge-6 and its red arrow show that the way from the upper chamber goes west only. Clear.
- South-west canyon of Vozold Island to z1pe and z1pg: C-8, C-9, D-9, D-10. Clear.
- z1p8 to the floor of the west islet: F-9. Clear.
- The game map beside ours: both volcanoes, the islands and all coasts are there and of the same kind.

## What I am unsure of

- **The jump.** I do not see jumps.json here. I conclude that it lacks this pair only because map.svg draws no jump and no key.
- **The teleport.** Its place is set by hand and not exact. The data has a lid of 4 by 4 yalms (_1p5) beside it, which I take to be the platform. I did not see it in the pictures. The new name stands beside the room, so it is right even if the place is a few px off.
- **The numbers.** I judged them by the finished map. If compose changes how it places signs, all nine need another look.
- **The two drops in the covered ways** were not walked on this map, as the remarks say; the heights agree with them.
- **The names Halvung and Navukgo** stay as accepted in F001 and F004.
