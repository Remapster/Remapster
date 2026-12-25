import json
d={"format":"remapster-review-delta/1",
"summary":"The ring hall now has its way up to map 26/1, open at the arch, with the plank stairs past it. The fishing cave is a shade darker than the walkway over it, and the jog in the ring hall's wall is gone. All ways are open; one tiny blemish at the faded end of the new way is left for compose.",
"remarks":{},
"coverage":{
"G-7":"unchanged, room behind _0q2 open, hall clean",
"H-7":"unchanged, way south open and clean",
"I-7":"unchanged, east side of the way south clean",
"F-8":"unchanged lines; pit still darker than the halls beside it",
"G-8":"road clean, the passage below is now a shade darker than the ramp",
"H-8":"the jog is gone, one soft bend as on the game map; gate _0q0, _0qk, _0ql walked through, open",
"I-8":"unchanged, ring wall clean; leader of Breakaway Bridge crosses it as on the game map",
"F-9":"cave now darker than the walkway, lighter than its water; tunnel dashed under the walkway",
"G-9":"cave floor a shade darker, pool and banks right",
"H-9":"ring, bridge and ramp to 26/3 unchanged and open",
"I-9":"arch open, way up to 26/1 with its stairs fades out; tiny hook at its faded end",
"F-10":"halls plain, pit and passage darker, dashed walls right",
"G-10":"road clean, passage below a shade darker",
"H-10":"unchanged, southwest road and altar niche clean",
"I-10":"new piece of the ring's inner wall joins the bridge cleanly; altar unchanged"},
"new":[{"role":"compose","cell":"I-9/b3","box":[1132,1152,1144,1160],"ids":["wall-40"],"severity":"low","category":"design",
"title":"Faint hook at the faded end of the way up to 26/1",
"text":"In map.svg the ink of wall-40 goes on along the west side of the way past the passage (floor-30) and then turns east round its corner at (1136, 1155), for about 5 px along the open end. It is very faint, but shows as a small hook at zoom 10. In drawing.svg wall-40 itself ends at the arch, so compose makes this piece. Right: the side ends at the corner and fades to nothing, with no ink across the open end (E-02), as at the ramp to 26/3 on the west side."}],
"changes":[
{"id":"F001","status":"fixed","why":"The cave and both passages are now (227, 194, 126) against (234, 200, 131) on the walkway: one soft shade darker, and clearly lighter than the water (189, 174, 120). Halls, ring and ramps keep the plain tone."},
{"id":"F002","status":"fixed","why":"wall-tbac63 slants to (1024, 1068) and meets wall-6 there; one soft bend as on the game map, and the way is as wide as before."},
{"id":"F003","status":"fixed","why":"The ring is open at the arch, about 15 px from (1125, 1209) to (1137, 1200), and the way past it has floor, sides and stairs and fades out. mg view of the whole zone shows the planks climbing north-east along the shaft's wall from this arch, so the cartographer's direction is right and the finding's north-west was not."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
