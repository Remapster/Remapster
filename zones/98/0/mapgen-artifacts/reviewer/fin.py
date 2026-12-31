import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the zone as it is in the past, and both new remarks and the wish of ticket #92 are carried out: both map numbers stand clear beside their own names. One fault sends it back: the Cavernous Maw has its name and its leader twice, because the decorator's label still has the original's id. The two findings at the west rampart are fixed."
d['remarks']={
"cartographer:east-valley-blocked":"followed: wall-134 closes the mouth at x 1525 and joins both sides, nothing is drawn behind it, and the ground to the west is as before",
"cartographer:ground-behind-wall-h9":"followed: the cliff runs unbroken from 954,1071 to the new wall at 1007,1072, the new wall goes on to 978,1139, bare paper lies behind, and the gate and the ledge to the south are as before"}
d['coverage'].update({
"S21":"the western Garlaige exit is open between the wall ends at 970 and 976 and its arrow starts past the dashed way; the rest is as on the original",
"S22":"the eastern Garlaige exit is open and its arrow starts past the dashed way; two leaders start at the maw's dot, see the new finding",
"S24":"the K-11 wall is open at gate _2q5; a second leader to the maw crosses the field and wall-16, see the new finding",
"S25":"the valley is closed at its mouth by wall-134 with nothing behind it; the second name of the maw stands just south of it, see the new finding",
"S26":"the pass to Meriphataud is open and runs on without a seam",
"whole":"beside the original only the listed changes and the maw's second name differ; no other way, wall, road or water of this zone is missing. Each exit's arrow points to its own name, which is the nearest to its tip; Map #1 and Map #2 are clear of coast, grid lines and other names. svgq labels flags three exit names on the sea: the handoff exit-names-on-sea gives a good reason, and the letters are clear of the coast. The eastern Garlaige exit, which reach calls cut off, lies behind the same ledges as on the approved original"})
d['new']=[{"role":"decorator","cell":"K-10/d3","box":[1340,1200,1710,1410],
"ids":["teleport.maw_present_left:98","teleport.maw_past_left:120"],
"severity":"medium","category":"wrong","title":"The Cavernous Maw has its name and leader twice",
"text":"Two names Sauromugue Champaign belong to the one maw at 1352,1205: one on a single line from about 1458,1296, one on two lines from 1516,1365. Each has its own leader from the same dot. The two leaders run side by side across the field, and the upper one also runs over the red arrow and ends right behind wall-16. A player would look for two places. The cause: labels.json has the label under the original's id, teleport.maw_present_left:98, while exits.json calls this map's label teleport.maw_past_left:120. That one is missing in labels.json, so it was added to the finished map from exits.json. Right would be one label: give the entry in labels.json the id teleport.maw_past_left:120 and keep its text, link, place and leader, which goes round the arrow as on the original. No entry with the old id should stay. svgq labels and leaders read labels.json and do not show the second one, so look at the finished map or the preview. Also in: K-9, L-10, L-11."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"both ramps now have a short built wall across the inner lane, ending at about 762,730 and 766,784, and only the outer lane's foot is open, about 3 px wide"},
{"id":"F002","status":"fixed","why":"the road passes the rampart at y 757, through the middle of the gate and clear of the wall ends on both sides, and is back on its line east of it"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 98/0

One medium finding for the decorator: the Cavernous Maw has its name and leader twice. F001 and F002 are fixed, both new remarks are followed, and the map numbers of ticket #92 stand clear.

## Routes

- Rolanberry Fields [S] to the west field: E-7, gate _2q1 in F-7. Clear.
- West field to the closed way to Port Jeuno: gate _2q0 in E-6, then a wall. It reads as a closed yard.
- West field to the middle: along the road through gate _2q2 in F-6. The road now goes through the gate. The two ramps up to the rampart's walk can be told from the gate.
- Middle to the east field: along the road through gate _2q3 in H-7. Clear. The north shore in J-6 reads as shut.
- Middle to the south-west: H-8, gate _2q4, H-9, then south to H-10 and the western Garlaige Citadel [S] exit in H-11. Clear.
- East field to Meriphataud Mountains [S]: K-9, K-10, gate _2q5 in K-11, L-11. The way is clear, but two leaders cross it: raised.
- East field to the valley in L-10: it ends at a wall, with nothing behind.
- The eastern Garlaige Citadel [S] exit in J-10 to the east field: over the ledge at the red arrow in K-9. As on the original.

## Unsure of

- **The eastern Garlaige Citadel [S] exit.** The reach check finds no way to it from the other exits, only drops out of it. The ledges round it are the original's, so I raised nothing.
- **The rampart's towers.** The height map of the last review showed square towers on the new walls. The map draws plain walls and the game map shows none, so I raised nothing; the editors may want them as landmarks.
- **The handoff white-strips** says the long white shapes are not drawn. They are, as crystal chains, like on the original. Only its words are out of date.
""")
