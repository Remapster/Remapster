import json
d={"format":"remapster-review-delta/1",
"summary":"All five findings are fixed and the changes brought no new fault. The seven passages are open, the walls, terraces and pits follow the data, and the spiral rise now has a ledge like its twins. The map is ready.",
"remarks":{},
"coverage":{
"I-6":"unchanged: the north tunnel is open to 129/11 and fades out",
"G-7":"unchanged: the way past the passage to 129/10 fades out; clean",
"H-7":"unchanged: chamber and tunnel follow the data, both ways to 129/10 are open",
"I-7":"the shell is out and the north terrace is plain floor; its two gaps are its slopes and its edge joins the walls",
"J-7":"unchanged: the way to 129/11 is open; clean",
"H-8":"the west half of the new ledge-20 follows the top of the spiral rise; the terrace edge and walls join as before",
"I-8":"ledge-20 winds in along the ridge; the two free ends lint lists are right, the outer one at the way up and the inner one at the middle of the spiral. The old thin line is out. The rock at (1143, 1031) is plain floor now; drops lists it, but free-standing rocks are left out on all maps. East pit and shelf unchanged",
"J-8":"unchanged: bay and east chamber follow the data, the way to 129/11 is open",
"G-9":"unchanged: the way to 129/14 is open; clean",
"H-9":"unchanged: west and south pits and the shelf lie on their chasms; the terrace's north gap is its slope",
"I-9":"the south-east pit now has a short blunt end, filled up to its line; the rising tunnel is unchanged and open",
"J-9":"unchanged: the tunnel's bend follows the data",
"G-10":"unchanged: the south-west tunnel ends closed, as in the data",
"H-10":"the rock at (1015, 1271) is plain floor now, with no patch left; drops lists it, but free-standing rocks are left out on all maps. The terrace edge and the way to 129/16 are fine",
"I-10":"unchanged: the way past the passage to 129/16 fades out; clean"},
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"wall-103 has a short blunt end from (1113, 1180) to (1106, 1183), the fill reaches it and the stub is gone"},
{"id":"F002","status":"fixed","why":"ledge-20 runs along the top of the steep outer side and winds in with the ridge of the height map; it is open at the south near (1100, 1004), where the rise is low. Maps 3 and 13 are not in this folder, so the match with them is for the zone review"},
{"id":"F003","status":"fixed","why":"fossil is out of the decor; only ledge-20 shows the spiral"},
{"id":"F004","status":"fixed","why":"shell and shell-ribs are out and the terrace is plain floor there"},
{"id":"F005","status":"fixed","why":"wall-2 and wall-3 are out and the floor runs on under both, without a patch"}]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 after the zone review, map 129/15

All five findings (F001 to F005) are fixed. Nothing new.

Unsure of:

- Whether the spiral's ledge looks the same as on maps 3 and 13: those maps are not in this folder. It fits the heights of this map.
- Whether players can drop onto the two shelves beside the east and south pits, or down the terrace edges. The data does not say. The map shows no red arrows there, and I raised none.
""")
