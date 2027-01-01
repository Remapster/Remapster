# Review r0 of map 5/102, Uleguerand Range (regeneration ticket)

All three remarks can be seen on the finished map, but for one point: the way past exit z05a is still pale, like the high tunnel (new, compose). The signs for Bearclaw Pinnacle are there (F001 fixed) and the name Xarcabard is gone (F002 fixed). Two low blemishes are left: the tone at the high tunnel's two mouths (F007, compose) and the blunt ends of its sides at the south mouth (new, cartographer).

## Routes

- North cave: the sign of z056 (H-6) by I-5 and J-5 over ledge-1 to the junction in K-6. Clear; both arms of the junction fade out.
- North cave: the dead ends in H-5 and I-5 and the loop in I-6 and J-6. Clear.
- Central cave: the sign of z058 (I-7) by H-7 and H-8 to the way out at (1034, 997). Clear.
- Central cave: from the junction at (1072, 944) over ledge-3 to z05c (I-7). One way only, as the arrow says.
- Central cave: z05c by I-8 over ledge-2 and out to the west (H-9). Clear; the end at (1152, 1037) is a dead end.
- East cave: the sign of z054 (K-7) to the T in K-6, and by K-8 and L-8 over ledge-4 to the south. Clear.
- South cave: the sign of z052 (J-9) round the loop and by J-10 and K-10 over ledge-5 to the way out in J-11. Clear.
- West cave, low: the way in at (820, 1223) by F-9 and G-9 to the sign of z05a (G-8). It can be followed by its dark pieces and covered lines up to the high wall at (880, 1102); behind it the pale tone misleads: raised.
- West cave, low: the way in at (698, 1103) under the middle tunnel to the dead end at (781, 1047). It no longer looks like a niche. The covered lines are short, as most of its sides lie under walls above.
- West cave, middle: the way in at (698, 1074) by F-8 and F-9, and the bend under the high tunnel to the way out at (846, 1223). Clear; the dashes show that it comes from the west.
- West cave, high: the west mouth at (737, 1072) by the loops of F-8 and G-9 to the south mouth at (848, 1186). Clear; the blunt ends at the south mouth and the breaks in tone at both are low.

## Unsure

- Who can put the tone at z05a right. I gave it to compose, as the height map has no height there and the cartographer found no way in the drawing. That compose takes the height from the high floor beside it is inferred from the heights, not seen in its code. A finding for compose does not send the map back, so an editor has to decide whether the map waits for it.
- Whether the south mouth has room for ends that taper, more than 6 px from the dashes. If not, the finding can be refused.
- Whether the shafts from the surface need a marker, as the cartographer asks: the style guide has no rule for it, so nothing is raised.
- START.md says that no finding is open, but findings.json had F001, F002 and F007 open. All three are answered.
- `svgq.py labels` still flags the five names at Bearclaw Pinnacle. They are only in labels.json; the finished map has signs instead.
- There is no game map to compare with, and this review did not use the 3D view.
