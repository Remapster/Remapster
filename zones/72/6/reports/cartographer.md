# Report, map 72/6, round r0 (regeneration ticket)

**This round:** the outer wall of the low terrace west of the entrance hall is now pale. Nothing else in the drawing changed.

**Remarks**
- ticket-2026-12-31: done. `wall-tde800`, the whole outer wall of the terrace, has `data-unreached="1"`; the preview shows it pale. The ledge, the walls of the entrance hall and the floor are as before. I drew no arrow, and the handoff now tells the decorator that none belongs there.

**Corrected in the handoff:** it said that people can drop down to the terrace. They cannot: an unseen wall stands on the edge.

**Still holds from the last run**
- The ledge between the two halls, the two columns and the four narrow doorways are more than the game map shows.
- The west wall is one smooth curve along the row of arches. The terrace, parapet and rocks outside it are only seen, and left out.
- The way past the exit has solid, fading sides (`data-covered="no"`). The corner behind it, which ends at a shut door, is left out.

**What the checks say**
- `lint`: nothing. `reach`: two places, both meant in the handoff.
- `doors`: _20r and _20s lie far off this map's floor; _208 has its opening.
- `drops`: steps of 1 yalm at the platform at (980, 980), which are no ledges, and one place at (990, 1080) beside the drawn south wall.

**Unsure**
- The two columns on the terrace keep full lines, as the remark names the outer walls only. I cannot see the other maps of the zone from here: if their columns there are pale, these should be too (Z-01).
