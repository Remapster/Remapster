import json
d={"format":"remapster-review-delta/1","summary":"Map 198/16 now draws six of its eight pits as 198/15 draws its own, and its walls keep the bends of the rock as those of 198/15 do. All nine passages are still open on both sides. The two openings in tunnels stay undrawn, for a good reason. Nothing new.","new":[],"changes":[
{"id":"F001","status":"accepted","why":"Six pits, wall-2 to wall-7, are drawn in the shape of their openings, filled and lined as on 198/15. The two in the tunnels, near (729, 931) and (1305, 995), are not. The texture bears out the reply: each opening reaches the south wall and leaves a rim of about 3 px on the north, so its outline would close a tunnel that the walkable floor runs through. The choice is with the editors, in the finding on the map."},
{"id":"F002","status":"fixed","why":"The walls of the whole map now keep the small bends and corners of the rock. Beside 198/15 they look drawn by one hand, and they still meet its walls at the passages."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone 198, zone review r1

Only 198/16 changed. Its walls now match those of 198/15, six pits are drawn, and all nine passages are still open on both sides. No finding is open, and there is none new.

## What I am unsure of

- **The two openings in the tunnels of 198/16**, near (729, 931) and (1305, 995), are not drawn. Each takes up nearly the whole width, and an outline would make the tunnel read as closed. A player gets no sign of them. The data does not say whether people can fall in. This is for the editors.
- **Pit or not.** The cartographer of 198/16 says that people can probably walk out at one end of each of the six pits. I did not check this. The five of 198/15 have the same shape, size and depth, so whatever the editors decide should hold for both maps.
- **The title of 198/14** has no "Map #" line, while 198/15 and 198/16 have #1 and #2. The numbering is under discussion (E-04), so this is no finding.
- **The red arrows** at the drops (three on 198/15, one on 198/16) are longer than the tunnels are wide, and their heads lie over a wall line. They are alike on both maps, so this is no finding.
""")
