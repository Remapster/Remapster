import sys,json;sys.path[:0]=['.','scratch']
from newmask import *
from shapely.ops import unary_union
T=dict(shapes('out/drawing.svg','floor-(30[1-9]|3[1-9]|4)'));pl=dict(shapes('out/drawing.svg','floor-200'))['floor-200']
for b in((1250,1108,1272,1112),(1250,1126,1254,1137),(1255,1137,1259,1142),(1320,1040,1336,1048)):
    B=box(*b);q=[p.intersection(B) for p in T.values() if p.intersects(B)];print(b,round(min(p.distance(pl.intersection(B)) for p in q),2))
H=json.load(open('out/handoff.json'));E={e['id']:e for e in H}
E['tor-floor']['text']="Remark tor-fine-lines: the floor of the Tor's ledges and top, and the edge of the plain round its foot, are traced anew on quarter px, with a point only where the line turns. The heights come in steps of a third of a yalm; they were first made smooth inside those steps. Floor is what lies under 50 degrees, up to 62 on a narrow ledge between two clearly steeper faces, and strips of 1 yalm or less between two floors. Nothing is widened: the thinnest ledges are about 0.7 px. The bare gaps are its cliffs. lint calls narrow ledges slivers, and reach calls ledges islands: both are meant."
E['tor-lowest-ledge']['text']="Remark tor-lowest-ledge: the lowest ledge runs from (1366,1078) past (1369,1086) to the ground at (1371,1097), and from the ground at (1367,1107) round the bay by (1354,1131), (1352,1135) and (1353,1141) on to the south. No cliff line across the two ways up from the ground. In the bay the ledge above hangs right over it. Its place there is measured now, at -16 yalm. Both have the same outer edge, so the lowest ledge is drawn along that edge and the upper one is narrower there than it is."
E['tor-cliffs-to-draw']['text']="Remarks tor-cliff-lines and tor-fine-lines: no cliff line is drawn on the Tor. Yours: thin lines along the edges of the floors of the group parradamo-tor and along the hole of floor-200 round its foot. All these edges are new, so take the lines and the rock tone anew from them, on quarter px, and put no line where floor runs on or where a ledge touches the ground: (1371,1097), (1367,1107), (1257,1139), (1325,1175), (1335,1179). The cracks in the top are such gaps too. Two edges can lie only 0.2 to 0.4 px apart: one line is enough there."
E['tor-way-up']['text']="Remark tor-no-route: no route is drawn. The drawn floor joins from the ground to the top, for whoever makes the overlay: ground (1371,1103), lowest ledge (1365,1109) at -17 yalm, the narrow ramp from (1366,1107) by (1368,1104) to (1369,1100) up to -10, back along the ledge at -8 by (1362,1109) and (1366,1120) to (1360,1127), up round the bay by (1353,1130) and (1351,1140) to 0, then (1356,1144) at 4 and (1359,1150) at 7, and onto the top near (1357,1156). Only the first ledge and its two ways up are named as tested in the remarks; the rest comes from the heights."
H+=[{"id":"tor-hidden-ledges","for":["decorator","reviewer"],"applies_to":{"box":[1262,1038,1338,1172]},"text":"In three more bays of the Tor a lower ledge runs under a higher one, measured in the 3D data. North bay, (1322,1043) by (1328,1047) to (1335,1040): the lowest ledge at -16 is drawn along the shared edge. West bay, (1271,1104) to (1265,1111): the same. South bay, (1302,1163) to (1291,1161): the ledge at -9 is drawn as far as it shows; it goes on hidden under the one above to about (1286,1169), which the map does not show."},
{"id":"tor-corner-rock","for":["decorator","reviewer"],"applies_to":{"box":[1366,1158,1386,1172]},"text":"Finding F009: the hole of floor-200 follows the rock now and takes in the rock wall-532, so no ground parts them. wall-532 stays a closed thin outline, so that the way past it at the miasma _07c stays as wide as it was."}]
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F008","reply":"fixed","text":"The plain's edge goes on in one line from (633,1021) by (632,1025) to (633,1030), and the rock is a small closed outline of its own. Its west side stands about 1 px east of the data, at x 637, so that the gap reads as open. The spikes are gone; the way east of the rock is as wide as before.","changed":["wall-t43ee9.1","wall-682","floor-100"]},
{"id":"F009","reply":"fixed","text":"The straight edge at x 1377 is gone. The edge follows the rock's uneven outline and takes in wall-532, with no slit between. wall-532 stays closed, with a bent west side: as an open line it came out thicker and narrowed the tested way at the miasma _07c.","changed":["floor-200","wall-532"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Attohwa Chasm, 7/0, round r0 (fourth run)

## The remarks
- tor-fine-lines: done. The ledges and the top of the Tor, and the edge of the plain round its foot, are traced anew from the heights, on quarter px. Half of the pieces are now over 2 px long (0.6 before), the middle turn is 29 degrees (51 before), and there are 1835 points instead of 6129. About a third of the turns are still over 40 degrees: ends of ledges, corners of the cracks, and a few places where vines hang over a ledge.
- The spots to look at again:
  - (1352,1134) to (1355,1142): the lowest ledge is there at -16 yalm, right under the ledge above. Its place is measured now; before, it came only from the remark.
  - (1319,1035): the ledge touched the ground of the plain. It does not: a face of about 2 yalm lies between, and now shows.
  - (1262,1044): a ledge was drawn that is not there. The plain ends at a cliff; the real ledge, at -7, runs about 2 px further east.
  - (1377,1166): see F009.
- tor-lowest-ledge, tor-small-steps: the tested ways are open. The floor also joins from the ground to the top.
- All other remarks: still followed, nothing changed for them.

## The findings
- F008 and F009: fixed. See replies.json.

## Changed on purpose
- Where one ledge hangs over another, both cannot show at full width. In the east, north and west bays the lower one is drawn along the shared edge, and the upper one is narrower than it is.
- Four strips at the Tor's foot that were drawn as ledges are gone or are ground of the plain now: floor-306, floor-434, floor-436, floor-437.
- Outside the Tor only the two findings' shapes changed. The decorator's cliff lines and rock tone must be taken anew from the new edges.

## Unsure
- The way up above the lowest ledge comes from the heights. The remarks name only the lowest ledge and its two ways up as tested.
- In the south bay the ledge at -9 goes on hidden under another, from (1291,1161) to about (1286,1169). The map does not show that part.
- Vines hide the ground in places, most at (1252,1130), (1255,1068), (1305,1165) and (1359,1089). I carried the ledges through there along their run.
- The ground meets the lowest ledge at (1257,1139), (1325,1175) and (1335,1179) too, by the heights. Nobody has tested these.

## Reports
- lint: 30 slivers (53 before), narrow ledges of the Tor.
- reach: OK, what it lists is meant.
- doors: none shut since the last round. The 20 it lists are miasmas.
- drops: about 2250 places with no line, as before. I did not go through them one by one.
""")
