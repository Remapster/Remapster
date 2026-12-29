import json
c={
"S1":"Open sea where Harbor Bridge was named; the name goes with the closed way to Port Jeuno (E-11).",
"S2":"The bridge to Port Jeuno, its floor and arrow are gone and the coast wall-7 / wall-8 is closed where it began. The neck behind the closing is left out, as E-11 asks. Clean.",
"S3":"Coast and water edge run on without a gap or a step; nothing of the closed way is left.",
"S4":"Coast closed; wall-115 closes the neck at x 672, where the walkable floor ends, and joins wall-114 and wall-9.",
"S5":"The rampart runs from cliff to cliff, as in the texture and height maps, and joins both ends. Its walk reads as a raised strip.",
"S6":"Rampart, gate _2q2, the wall with door _2q0 and the gate _2q1 are at their places and open. The openings of the two ramps are wider than the ramps' feet, and the road meets the rampart north of the gate: both raised as low. Ramps are smooth paving in 3D, so no stair lines is right.",
"S7":"wall-47 moved onto the new short wall in the height map; the buildings, tower and ledges stand as on the original. The other places are objects too small to draw.",
"S8":"The new wall (wall-127, wall-128) runs from cliff to cliff with the road through its open gate _2q3. The fort stands where the texture has it, closed and unnamed; its island is meant and right, as nobody can enter. wall-118, wall-48 and wall-49 fit the new short walls.",
"S9":"wall-116 closes the north shore from cliff to cliff, with no gate in the data; nothing is drawn behind it but the coast. Two craters behind it are left out, crater-1 and crater-6 keep clear of walls. The short walls fit the height map.",
"S10":"The bridge to Rolanberry Fields [S] is open at the land and fades out before its arrow. The gone ground lies under the drawn coast and bridge and changes nothing on the map.",
"S11":"Only small objects are gone; the way is open and as on the original.",
"S12":"The new wall (wall-129, wall-130) fits the texture and is open at gate _2q4. The ledge crosses it rightly: the ground drops on both sides of the wall.",
"S13":"wall-54 and wall-55 fit the new short walls in the height map; road and tower as on the original.",
"S14":"Only small objects differ, nothing to draw; building, tower and road are clean.",
"S15":"Only small objects differ, nothing to draw; the building and ledges are clean.",
"S16":"Only small objects differ, nothing to draw; the buildings stand on their places in the texture.",
"S17":"Exit z2q4 is open and lines up with its covered way. The new and gone ground is under small objects or at the cliff's foot, too small to draw.",
"S18":"Exit z2q6 is open and lines up with its covered way. The new and gone ground is too small to draw; the rest is as on the original.",
"S19":"Only small objects differ, nothing to draw; buildings, tower, ledges and road are clean.",
"S20":"wall-131 and wall-132 close the way but for the open gate _2q5, as in the texture; both reach the cliffs.",
"S21":"The covered way at the end of the valley is gone and the valley ends in a closed wall, as the game map draws it. The gone ground at place 37 changes no line.",
"S22":"The way to Meriphataud Mountains [S] is open and its walls run on without a gap.",
"whole":"Beside its original only the listed changes show. No other new wall, road or building in the texture. Arrows point the way of their exits and each name is the nearest to its tip. The western Garlaige Citadel [S] stands on the sea: with the longer names no room is left on land between the two arrows. The 8 doors are all open; the free ends lint lists are short free-standing walls and the rampart's ramps."}
new=[
{"role":"cartographer","cell":"F-6/b2","box":[755,727,772,785],"ids":["wall-123","wall-124","wall-125","wall-126","floor-120"],"severity":"low","category":"correctness","title":"The rampart's two ramps are open wider than their feet",
"text":"Each ramp climbs in two lanes: up the outer lane, round, and up the inner lane to the walk. Only the outer lane's north end is at the ground: about x 758 to 762 at y 731, and x 763 to 766 at y 783. The inner lane's north end is a high drop, but the outline is open there too, so it looks as if people step straight onto the walk. Right would be a short built wall from the end of wall-123 at 765,728 to about 762,730, and one from the end of wall-125 at 769,782 to about 766,783, with the floor's edge along them, so that only the feet stay open. Also in: F-6/c3."},
{"role":"decorator","cell":"F-6/c2","box":[752,744,786,762],"ids":["road"],"severity":"low","category":"correctness","title":"The road misses the gate in the west rampart",
"text":"The road crosses the rampart at about y 746 to 756, over the ends of wall-121 and wall-124, while the gate _2q2 is open from y 752 to 762, with its middle at y 757. On the original no wall stood here. Right would be the road bent a few px south at the rampart, so that it goes through the middle of the gate, and back to its line about 20 px east of it."}]
json.dump({"format":"remapster-review-delta/1","summary":"The map shows the zone as it is in the past: the way to Port Jeuno and the north shore are closed, and the rampart, the gated walls and the fort are drawn where the data has them. Every exit can be reached and every gate is open. Two low blemishes are left at the west rampart.","remarks":{},"coverage":c,"new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0 of 98/0

Two low findings, both at the west rampart; nothing medium or worse.

Unsure of:

- **The L-10 valley.** The data finds no path into it (a step of about 1.1 yalm at 1526,1273). I left it as open floor with full lines, as the original and the game map have it. If players really cannot get in, F-03 would ask for paler lines.
- **The rampart's towers.** The height map shows square towers on the west rampart, and smaller ones on the other new walls. The map draws plain walls. The game map shows none of them, so I raised nothing; the editors may want them as landmarks.
- **The western Garlaige Citadel [S]** stands on the sea. I found no free place on land for it beside its arrow, judging by eye.
- **The handoff white-strips** says the long white shapes are not drawn. The map does have their outlines (ridge-north, ridge-south), as the original has, so only the handoff's words are off.
""")
