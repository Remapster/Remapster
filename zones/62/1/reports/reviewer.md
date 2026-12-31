# Review r1 of 62/1, Halvung, for the regeneration ticket

Both findings of r0 are fixed: the lower tunnel's wall at J-7 is whole (F013), and the red arrows at H-5 and M-6 have about 2 px free (F014). I looked at the 27 cells this review needs and found nothing new. F001, F010 and F012, all low and for `compose`, are still there.

## What I am unsure of

- **J-7, the short way.** It is 25 px long, less than the 32 px of E-02, and begins 12 px before the exit line. The lower tunnel leaves no room for more, and the sign covers its end.
- **`compose` and short ways.** The cartographer reports that a way up to about 22 px long gets no sides and no fade. I did not try that myself.
- **The arrows at H-5 and M-6.** They now stand 2 px off the spots in the remarks. The arrows at E-7 and B-7 stand exactly on theirs, with about 1 px and 1.5 px free by the decorator's measure; I did not raise those.
- **The way to 62/2 at G-3.** The brief marks it as arrival only, set by hand. `stops.geojson` has no drop there, so I asked for no red arrow.
- **The low rims.** Drops of 1.6 to 2.1 yalms along the walls have no line. I did not look at each in 3D.

## Routes

- 62/2 (B-7) to the hall in D-8, by C-7 and D-7: down the step, no way back up it; clear.
- 62/2 (E-7) to the same hall, by D-7: down the step, no way back up it; clear.
- D-8 to Mount Zhayolm (E-7), by E-8: clear.
- D-8 to Mount Zhayolm (C-11), by E-9, E-10 and D-11: clear.
- E-10 to Mount Zhayolm (F-9), by F-11, G-11, G-10 and F-10: clear.
- F-11 to Aydeewa Subterrane (H-14), by F-12, G-13 and H-13: clear. The loop by G-12 has its step to the west, and its arrow is now clear of the wall.
- G-11 to Wajaom Woodlands (I-13), by H-11 and H-12: clear; the road is lighter as it climbs again.
- G-10 to Mount Zhayolm (H-7), by H-9 and H-8: clear.
- H-9 to the hall in J-8, by the lower bridge in I-9 and the tunnel under the upper walk in I-8: readable with the dashes.
- J-8 to the hall in I-6, by J-7: clear; the wall beside the exit sign is whole again.
- 62/2 (H-6) to I-5, by H-5: down the step to the east, no way back up it; clear.
- 62/2 (G-3) to J-5, by the great hall in H-4 and I-4: clear. The dead end in G-5 is closed.
- J-5 to L-6, by the lower bridge in K-5: clear; the upper tunnel crosses over the lower one in J-6.
- I-6 to K-6, by the upper bridge: clear. Its branch to Mount Zhayolm (J-7) ends at its sign; clear.
- L-6 to Bhaflau Thickets (N-5), by M-6: down the step to the east; clear. The way back round goes by M-7, L-7 and K-7.
- L-6 to 62/3, by the gate in L-5: open, the short way behind it is dashed and fades out; clear.
- K-8 to L-7, by L-8: clear.

## The checks

- `reach`: all 8 exits and the 6 ways to 62/2 are reachable, no islands. It did not see the gap at J-7 in r0, which only the finished map had.
- `doors`: the 11 without a line are the hatches of hanging cages, which are furniture.
- `lint`: the 4 stubs are the short walls beside gates.
- `drops` (run in r0 only): 282 beside walked floor have no line within 2 yalms, 98 of them with one just off. I looked at the first 38 of the list by their places only: they are mostly straight edges of the lava sheets and spots inside pools and cages.
- `labels`, `leaders`, `decor-check`: nothing.
