import json,os
r=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p=r+"/out/review-delta.json"; d=json.load(open(p))
d["summary"]="The three findings of the zone review are put right: roads and glade are natural ground, the Blacktea River ends in its bank, and the gate over the road east has its narrow arch. Nothing else has suffered. Two low blemishes are left: the river's name now stands far from the river, and the westernmost gate tower has a sliver of ground along the bank."
d["coverage"]["L-12"]="unchanged and right: the way ends open, arrow and name clear"
d["coverage"]["K-11"]="natural ground ends at the terrace ledge, laid floor behind it follows the bay, way under the arch open; a sliver of ground shows in the westernmost tower (finding)"
d["changes"]=[
{"id":"F005","status":"fixed","why":"the roads, the court of Odin's Gate and the glade are natural ground, shaded along their banks; plank bridges, the gate's hall, the terrace and the way to the Residential Area stay laid; the changes lie at the shore, the hall's mouth and the ledge, and no other seam shows"},
{"id":"F006","status":"fixed","why":"the river ends in a rounded bank at y 1587, its line joins both banks, and nothing is left south of it; that its name now stands far off is a finding of its own"},
{"id":"F007","status":"fixed","why":"the gate's walls stand in the road and leave an arch of about 10 px; in 3D it is the same, with a wall on both sides of a narrow arch"}]
d["new"]=[
{"role":"data","cell":"K-14","box":[1354,1741,1452,1801],"ids":["water.blacktea-river"],"severity":"low","category":"design",
 "title":"The name Blacktea River stands far from the river",
 "text":"Since the river ends at y 1587 (F006), its name, from y 1741 down, stands on bare paper about 150 px south of the water, with nothing between them. Near is up to 100 px for a place (N-10). The decorator kept it there because water-names.json gives that position (N-06), which was made for the river as the game map draws it, running on to about y 1720. For the editors to decide: give the name a position by the river's end, for example between the grid lines y 1600 and y 1728 and close under the bank, or leave it where the game map prints it."},
{"role":"decorator","cell":"K-11/b1","box":[1372,1345,1380,1365],"ids":["gate-tower-0-fill"],"severity":"low","category":"design",
 "title":"A sliver of ground shows inside the westernmost gate tower",
 "text":"The paper fill of gate-tower-0 ends up to 1.5 px short of the bank line: along x 1374 to 1377 a thin strip of the darker natural ground shows between the two, above and below y 1355. It became visible when the glade turned to natural ground. Let the west side of gate-tower-0-fill reach the middle of the bank line, wall-tcad87, which covers its edge; the outline gate-tower-0 stays."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
q=r+"/out/report.md"; t=open(q).read()
t=t[t.index("## Unsure"):]
a=t.index("- **Floor colour"); b=t.index("- **The road to map 94/2")
t=t[:a]+"- **The name Blacktea River.** It keeps its given position, now about 150 px from the river's end. I raised it for the editors, as only they can change a given position.\n- **The hostel's grounds** and Huntsman's Court are laid floor, though the texture has grass between the cobbles there too. I take them as town ground.\n"+t[b:]
open(q,"w").write("# Review r0 after the zone review, 94/1, Windurst Waters [S]\n\nThe 54 cells of this review looked at. F005, F006 and F007 are fixed. Two new findings, both low: one for the editors (`data`), one for the decorator.\n\n"+t)
