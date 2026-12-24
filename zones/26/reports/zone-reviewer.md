# Zone review r0 of 26, Tavnazian Safehold

Three findings: one high (26/2, cartographer), one medium (26/1, cartographer), one low (26/1, decorator).

Looked at: the three maps whole beside the game map, closer crops of the ring on all three maps and of the halls on 26/1 and 26/2, and 3D views of the arches, the stairs and two of the doors.

What I am unsure of:

- **Stairs from 26/1 to 26/2.** The game map of 26/2 draws no gap at the arch. The floor, the texture and the 3D view all show it open, so I ask for one. The width of about 15 px is read from the floor's edge.
- **Short ways behind doors.** I looked in 3D behind one door on each map: both end in black after about 24 px. That they are the same at the other doors I take from the floor's shape. If the editors prefer the dashed way of 26/1, then 26/2 is the one to change; the style guide speaks for 26/2.
- **West way of 26/1**, at (898, 1160): it ends in black at 36 yalms and `passages.json` lists nothing there. It lies above the south street of 26/2 but is other floor, much higher. The game map fades it out too, so I raise nothing.
- **Dashed stub of the stairs on 26/1** (wall-3, wall-4) is about 20 px long, less than the 32 px of E-02. It lies under the ring and shows the direction, so I leave it to that map's reviewer.
- `passages.json` lists several more spots round the ring. I take them for places where the floors only touch or lie above each other, as the inner arches have railings. I did not look at each in 3D.
