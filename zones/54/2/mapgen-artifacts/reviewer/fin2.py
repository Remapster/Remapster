import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The assumed coast in the north and between the headland and the reef is gone, and what is left of it fades out near the data. The tunnels of the other maps no longer lie in the sea. The path is unchanged and every way is open. Three low blemishes are left: the end of the way past the exit, a faint straight cut in the sea, and thin water in the cove."
d["remarks"]={}
d["new"]=[
{"role":"decorator","cell":"E-8/b4","box":[628,1036,644,1080],"ids":["water.sea"],"severity":"low","category":"design","title":"The sea ends in a faint straight cut at the west end of coast.reef-west",
 "text":"From about (632, 1040) to (634, 1078) the edge of water.sea shows as a faint, straight, upright line: the water there still has some colour when it stops. Everywhere else the sea fades to nothing before its edge. S-05: no hard edge where the sea ends. Right: the water is gone before it reaches its edge here too, for example by carrying this edge of water.sea a little farther from the end of coast.reef-west. It must stay clear of the tunnel of 54/9 at about (530-620, 970-1040)."},
{"role":"decorator","cell":"D-8/a3","box":[420,1036,468,1090],"ids":["water.sea","coast.headland"],"severity":"low","category":"design","title":"The sea is almost paper in the north-east corner of the cove",
 "text":"In the cove of 54/3 the water loses most of its colour toward its corner at about (425-464, 1040-1080), right at the shore, while the rest of the cove is full. Before this change the corner was full too. S-05: the sea is strongest right at the land. The likely cause is the open edge of water.sea north of the headland: it starts at (400, 989), about 65 px from the corner, and its fade seems to reach across the headland. Right: full colour up to coast.south-west in the whole cove. Ending coast.headland and that edge of the sea farther west may do it: the 3D view shows water north of the headland only to about x 320. The cove's line stays."}]
d["changes"]=[
{"id":"F001","status":"open","why":"floor-3 is unchanged: it still runs round the bend to (880, 1408) and fades out to the east, while the arrow points south-west. The cartographer has not run since."},
{"id":"F004","status":"fixed","why":"coast.north-west fades out by (742, 560) and coast.north-east by (1412, 598), and the sea fades with them. Past them there is only paper, also at the tunnels of 54/1 and 54/3. The coast beside the reef has not moved."},
{"id":"F005","status":"fixed","why":"The line between the headland and the reef is gone, and both tunnels lie on paper, held against the 3D view of the zone. That coast.headland ends at x 400, not east of x 440, is fine: the 3D view shows no water north of the headland there. Headland, cove and south point have not moved."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 54/2, after the second zone review

F004 and F005 are fixed. F001 (low) stays open: the cartographer has not run since. Two new low findings, both on the fade of the sea: a faint straight cut at about (633, 1060), and thin water in a corner of the cove at about (445, 1060).

Unsure of:

- **Cause of the thin water in the cove.** I take it to be the fade of the sea's open edge north of the headland, reaching across the land. I saw the effect, not the working of compose. If the decorator cannot help it, it is one for compose.
- **Two separate waters.** The sea in the west now stands apart from the sea round the reef, with paper between. That fits the 3D view, which shows neither shore nor water there, but the west water belongs to map 54/3. An editor may prefer to leave it out here.
- **Sea west of the reef.** It goes on to about x 600 to 660, while the data's water stops at about x 705. I took this as the fade.
- **Likeness to the other maps.** Their finished maps are not in my folder, so I could not compare the fades with them.
- **Drops with no line.** The check still lists 173; the drawing has not changed, and I did not go through them one by one.
""")
