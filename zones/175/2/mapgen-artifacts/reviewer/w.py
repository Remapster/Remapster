import json
d={"format":"remapster-review-delta/1",
"summary":"The tunnel in M-8 now runs on without the original's ledge and red arrow, as this zone's even slope asks, and the way at L-13 stays closed. The six exits, their signs, the box with the zone's name and the other drops are clean and as on the approved original. No findings.",
"remarks":{"cartographer:no-ledge-m-8":"followed: no ledge at (1699,992), and the walls run on through unbroken; the height map rises there without a step, from 15.6 to 23.9 yalms between x 1660 and 1740. The ledge in L-7 at (1564,928) stands, on a step from 28.5 to 26.5 yalms.",
"decorator:no-arrow-m-8":"followed: no red arrow in M-8. The one in L-7 stands across the ledge and points east, down the step."},
"coverage":{
"S1":"D-4: the way is open to its sign, stairs and walls are clean",
"S2":"G-7: the way west is open to its sign, clean",
"S3":"M-8: ledge-14 and one-way-7 are gone and left no trace in walls or floor; heights and the 3D view show a slope with no step",
"S4":"N-6: the way north is open to its sign, clean",
"S5":"C-9: the way east is open to its sign, clean",
"S6":"F-9: the way south is open to its sign, clean",
"S7":"J-8: the way north is open to its sign; the short pale line at (1314,1122) is the tunnel wall under the upper corridor, as on the original",
"S8":"L-13: wall-90 closes the chamber and joins both walls, nothing is drawn behind it; the 3D view shows rock right across and the game map draws it closed",
"whole":"as the original but for M-8 and L-13; all floor of the data and every way of the game map is drawn, and each one-way drop has its ledge and arrow. Six ways to Batallia Downs [S] end at signs, named once in the box top right (E-12). The pocket at L-12 is cut off on foot, but people fall in and leave over ledge-5, so its full lines are right"},
"new":[],"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 175/2 (regeneration ticket)

No findings. In M-8 the ledge and the red arrow that came over from the original are gone, as the remarks no-ledge-m-8 and no-arrow-m-8 ask. The ledge and arrow in L-7 stay. The way at L-13 is still closed.

## Routes

- Exit N-6 to L-10, by N-7, M-7, M-8, N-8, N-9, N-10, M-10: open all the way. M-8 now reads as a plain tunnel, and the heights show an even slope there.
- Exit G-7 to M-7, by I-7, J-7, K-7, K-8, L-8, L-7: the drop at J-7 points against this direction, so the walk goes from K-7 to J-7 only; the drop in the tunnel at L-7 points east. Both agree with the data.
- K-7 to M-7 by the chamber at L-7 and M-6: one drop, down to the east, with its arrow.
- Exit J-8 to K-12, by J-9, I-9, J-10, J-11: open. The short pale line at J-9 is the lower tunnel's wall under the corridor, as on the original.
- K-8 to J-10, by K-9 and J-9: open, then one drop west into the hall at J-10, with its arrow.
- L-13 and the spiral at L-12 to K-12: one drop, with its arrow. No way leads in on foot (see below).
- Passage at L-12 to 175/3: open, and fades out.
- Exit D-4 to D-7 and E-6, exit C-9 to A-8, exit F-9 to G-10: each a wing of its own, open to its ends; the drop at F-9 has its arrow.

## What I am unsure of

- The part round L-12 and L-13 cannot be reached on foot. It stays with full lines because shafts seem to lead down into it from the floor above. Nobody has tried that in the game, as far as the files say.
- The brief's table of differences is empty, though M-8 and L-13 both differ from the original. mg may miss such differences on other alternates too. I compared this map's data with the drawing, but I have no height map of the original to compare with.
- The floor tone changes with height along some tunnels (J-7, K-8, N-8). The original has the same, so I raised nothing.
""")
