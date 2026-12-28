import json
d={"format":"remapster-review-delta/1",
"summary":"The stern now shows the one way to the Main Deck as the 3D view has it: steps up south, a flight east, and the wide stairs north, with the landing closed in the east. Both changed remarks are followed and F008 is fixed. What is left is one tiny blemish at two wall corners.",
"remarks":{
"cartographer:west-flight":"followed: wall-tc369d runs down x 1076 to the wall at y 1630 and closes the landing at 4.0 in the east; both landings are floor, the foot opens to the north only, and floor-3 leads north from y 1560 and fades by y 1520. In 3D from 1025,1440 and 1050,1595 the stairs run the same way.",
"decorator:west-flight":"followed: steps north of the landing at 2.93 (stair.west-foot), the treads of the flight between the landings (stair.west, x 938 to 978) and six treads of the wide stairs, y 1560 to 1530. No stairs in the east."},
"coverage":{
"S1":"The six steps lie on those of the height map, the landing south of them is plain, and hull and wall-t87139 close it. The rail 10 px inside the hull is left out with reason. No rope. A tiny spike at the corner 857,1630, see the new finding.",
"S2":"Three flights with two plain landings, as in 3D; the way on is north only. floor-3 joins floor-1 without a seam and F008's slant is gone. The free end of wall-t5181b is one side of the stairs' mouth, so its full width is fine.",
"S3":"The two old counters are gone, and the floor is open there, as F006 settled. The stair core and the wall block are whole.",
"S4":"The landing is closed at x 1076, the shop by counter.shop and its back wall. Bare paper south of it, with no stairs or rope, is right: the data has no floor there. The same tiny spike at 1193,1630.",
"whole":"Beside the original only the stern differs, and each difference has its reason in the west-flight remark or F002 to F007. Hold, crates, barrels, north corridor and engine space are the same. No exits and no labels. Door _1m6, which the tool flags, starts at 9.4 yalms, far above this deck; the corridor at 855,770 is closed as remark shut-door asks."},
"new":[{"role":"compose","cell":"G-13/a1","box":[852,1626,862,1635],"ids":["wall-t87139","wall-t4538f","wall-tef87f"],"severity":"low","category":"design",
"title":"A tiny spike pokes out of the hull where wall-t87139 meets it",
"text":"At 857,1630 a pointed tip about 2 px long stands out on the outer side of the hull; W-04 wants nothing to poke out on the far side. In drawing.svg the lines share their end point, so the drawing is right. In map.svg the extra corner piece in the group of wall-t87139 (from 215.05,407.5 over 214.25,407.5 to 214.728,408.142) turns a sharp corner towards wall-2, and its mitre makes the tip. The original has no such line there and no tip. Right is a corner that ends inside the hull line. Also in: I-13, at 1193,1630, with wall-tef87f."}],
"changes":[{"id":"F008","status":"fixed","why":"floor-3 is now a straight piece from 974,1560 to 1076,1520 that leads north. The slanted side and the wedge of bare paper beside wall-t87139 are gone, and the wall has no gap."}]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review of 58/101 after the west-flight remark

Both west-flight remarks are followed: the stairs at the stern run as they do in the 3D view of the zone. F008 is fixed. One new low finding, for compose: a tip of about 2 px at the two corners where the south wall meets the hull.

## For the editors

- **The stern differs from the original 220/101 on purpose.** The brief's table lists no difference; the reasons are the west-flight remark and F002 to F007. The last report said that the original most likely needs the same changes. The remark says the way down is not that of 220, so that no longer holds for the stairs. Whether 220 has the counters and ropes it draws, I cannot see from here.

## Not checked

- **Title.** `zones/58/101/title.json` changed on master, but the file is not in the sandbox. The map says "FERRY / Lower Deck", the same as the original. Please compare it with the file.
- **The Main Deck, 58/0.** Its map is not in the sandbox. I compared the stairs with the 3D view of the whole zone, not with that map.
""")
