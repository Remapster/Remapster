# Review r0 of 62/1, Halvung, for the regeneration ticket

All four remarks are followed. The five steps (B-7, E-7, H-5, M-6, G-12) have a ledge from wall to wall and a small red arrow towards the lower side. Nothing of the last run was lost. Two new findings, both low: one for the decorator, one for `compose`. F009 is fixed; F001 and F010, both low and for `compose`, are still there.

## What I am unsure of

- **F001, F009, F010.** `START.md` says no finding is open, but `findings.json` still has these three as open. I gave each its word.
- **one-way-g12.** It stands exactly where the remark puts it, and its tail touches the wall there. I ask for about 2 px south.
- **The way to 62/3.** The brief has a passage to 62/3 at (1612, 614), set by hand and not exact. The tunnel there ends in rock at -20 yalm in the 3D view, and no floor of 62/3 lies near it. The map shows a dead end, and I found nothing in the data that says how people get on from there.
- **The way to 62/2 at G-3.** The brief marks it as arrival only, by hand. I found no drop there in `stops.geojson`, so I did not ask for a red arrow.
- **The low rims.** Drops of 1.6 to 2.1 yalms in F-10, H-10 and elsewhere have no line. I judged them by their place along the walls and did not look at each in 3D.
- **The cauldron.** The drawing of 62/2 is not in this folder, so its size could not be compared.

## Routes

- 62/2 (B-7) to the hall in D-8, by C-7 and D-7: down the step, no way back up it; clear.
- 62/2 (E-7) to the same hall, by D-7: down the step, no way back up it; clear.
- D-8 to Mount Zhayolm (E-7), by E-8: clear.
- D-8 to Mount Zhayolm (C-11), by E-9, E-10 and D-11: clear.
- E-10 to Mount Zhayolm (F-9), by F-11, G-11, G-10 and F-10: clear.
- F-11 to Aydeewa Subterrane (H-14), by F-12, G-13 and H-13: clear. The loop by G-12 has its step to the west; raised the arrow's tail.
- G-11 to Wajaom Woodlands (I-13), by H-11 and H-12: clear; the road is lighter as it climbs again.
- G-10 to Mount Zhayolm (H-7), by H-9 and H-8: clear.
- H-9 to the hall in J-8, by the lower bridge in I-9 and the tunnel under the upper walk in I-8: readable with the dashes.
- J-8 to the hall in I-6, by J-7: clear.
- 62/2 (H-6) to I-5, by H-5: down the step to the east, no way back up it; clear.
- 62/2 (G-3) to J-5, by the great hall in H-4 and I-4: clear. The dead end in G-5 is closed.
- J-5 to L-6, by the lower bridge in K-5: clear; the upper tunnel crosses over the lower one in J-6.
- I-6 to K-6, by the upper bridge: clear. Its branch to Mount Zhayolm (J-7) has its arrow beside the road, as on the game map.
- L-6 to Bhaflau Thickets (N-5), by M-6: down the step to the east; clear. The way back round goes by M-7, L-7 and K-7.
- L-5 to the loop tunnel in M-5: a dead end under the main way; see above.
- K-8 to L-7, by L-8: clear.

## The checks

- `reach`: all 8 exits and the 6 ways to 62/2 are reachable, no islands.
- `doors`: the 11 without a line are the hatches of hanging cages, which are furniture.
- `lint`: the 4 stubs are the short walls beside gates.
- `drops`: the tool lists 184 beside walked floor without a line and 98 more with one just off. The tallest are edges of the lava sheets, which are no floor, and the insides of cages. I did not go through the whole list.
- `labels`, `leaders`, `decor-check`: nothing.
