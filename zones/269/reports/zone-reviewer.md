# Zone review r1, 269 (Moh Gates)

All three findings are fixed, and there are no new ones. Both maps were looked at whole again, and the lava closer, beside the game map. Lava is now drawn the same way on both.

Correction to r0: I wrote that the walkable floor of 269/2 has a gap at each lava opening. That was wrong, I misread the picture. The data has floor in all three. On 269/1 it does have a gap at all nine.

Unsure of, for the editors:

- **Is lava a pit?** W-12 is for a pit nobody can walk on. On 269/2 the data has floor in the lava, and at the north one it lies only about 0.7 yalm below the floor beside it (-60.75 against -60.05). The cartographer says the reach search was off for that map, so the data does not tell whether people get there. If they can walk on it, a pit is the wrong drawing there, and lava needs a rule of its own, for both maps. Until then I kept the two maps alike.
- **The way between the maps.** passages.json is empty and the walkable floors do not touch. The small chambers at the dead ends of both maps may be where people are warped, but nothing in the data I have says so. I raised nothing.
- **The southeast cave of 269/1**, south of the line at (1212, 1184). It is drawn, but the walkable floor stops at that line, where a rope or vine hangs. If people cannot get in, its lines should be paler (F-03); if they can only go down, a red arrow is missing (E-09). I could not tell which, so I raised nothing.
