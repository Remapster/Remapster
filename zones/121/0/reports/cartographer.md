# The Sanctuary of Zi'Tah (121/0), cartographer, r1

A run for a regeneration ticket. I went on from the finished drawing. r0 did the new remark; r1 answers two findings.

**hollows-with-water: done in r0.** wall-4 (E-8), wall-5 (G-8), wall-6 (G-10) and wall-7 (I-10) no longer have `data-pit`. Their lines did not move, there is no floor inside, and the decorator fills them with the pond colour.

**F016, the three small pools: fixed.** The pools in F-8, G-9 and H-11 are cut out of the floor from wall to wall. Each has two pale shores across the way (wall-11 to wall-16), so the ways still read as open. The walls beside them got a point where a shore meets them and moved by half a px at most. The handoff asks the decorator to fill the pools. Until then they show the colour of the land.

**F017, the shelves in the northern arm: fixed.** ledge-1 and ledge-2 are out, and the floor runs to the outer walls as before. With ledge-1 gone, F001 has no line left to keep.

**close-dead-ends: kept.** The three covered ways are unchanged, and so are the lines of F002, F003 and F010.

**Unsure.**
- The shelves in the northern arm are up to about 3 yalms high in places, a little more than the 2 yalms W-05 names. I followed the finding, as they are narrow and the game map draws only the outer line.
- The pool in F-8 is up to 18 px wide, because the drawn way has a nook there. The water in the data is about 7 px wide.
- The four ponds are smaller than the hollows in the pictures. The brief also has water just outside their lines, at (660, 1034), (910, 1046), (919, 1260) and (1193, 1231). The remark keeps the lines in place, so that water does not show.
- Whether players drop down the bank at ledge-3 in the game (open since an earlier run).

**Checks.** I looked at the preview of the three pools and of the northern arm. `svgq lint` finds nothing. `svgq reach` names the inside of the guard house and the exit to Dragon's Aery, cut off by ledge-3; both are meant, and the other four exits are reached. `svgq finish` also lists 440 drops with no line, 8 more than before ledge-1 and ledge-2 went; I did not go through them.
