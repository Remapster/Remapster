import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The corridors now have their true width on the edge of the walkable floor, with narrower doorways, and all walls join; the low steps of the long hall are drawn. One thing misleads: the two new red arrows in the long hall lie almost along the ledges and point down the ramp, so the ramp looks one-way."
d['changes']=[
 {"id":"F001","status":"fixed","why":"Two thin stair lines follow the band from side wall to side wall. Measured again: at x 928 the floor rises from 168.5 to 169.4 yalm between y 1157 and 1161, where the lines meet, so running them to the middle is right."},
 {"id":"F002","status":"open","why":"wall-taad7e and wall-t2388c still end square at y 1126 in map.svg, with no taper."},
 {"id":"F003","status":"fixed","why":"All corridors are 18 px wide, on the edge of the floor in the height map, the texture map and walkable.geojson. They narrow to 12 px at the doorways; a 3D view of the north chamber shows the stone frame at a mouth without a door too. All 8 doors and all ways to other maps are open."},
 {"id":"F004","status":"fixed","why":"Each ledge has its arrow now. How the two lie is a fault of its own and is raised as a new finding."}]
d['new']=[
 {"role":"decorator","cell":"G-9/c1","box":[890,1076,966,1136],"ids":["drop-long-hall-west","drop-long-hall-east"],"severity":"medium","category":"readability",
  "title":"The two red arrows make the long hall's ramp look one-way",
  "text":"The arrows run from about (898, 1134) to (924, 1078) and mirrored in the east, only some 25 degrees off the ledges. Their tails start south of the ledges' open ends at y 1126, on the low steps, and their heads stand side by side in the middle of the ramp's foot, north of the ledges. So they read as one sign: from the upper hall down the ramp, no way back. But people walk the ramp both ways; only the step off the side strips is one-way (E-09: the arrow goes across the edge, with its tail on the level people come from). What right looks like: the tail on the raised strip, north of the steps or just at their first line, and the arrow plainly across the ledge. The small arrow fits at about 45 degrees: tail near (895, 1125), crossing wall-taad7e near y 1113, head near (937, 1081), clear of the east ledge. Two arrows at that angle would cross each other in the middle of the ramp, so keep only the west one then; the two ledges are alike, and one clear arrow says more than two that mislead. Also in: G-8, H-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 275/9, Outer Ra'Kaznar [U1], after the zone review

F001, F003 and F004 are fixed. F002 (square ends of the two drop lines, for compose) is still open. One new finding, medium, for the decorator: the two red arrows in the long hall make the ramp look one-way.

What I am unsure of:

- **One arrow or two.** The zone review asked for an arrow on each ledge. Two small arrows that go plainly across their ledges do not fit beside each other, by my reckoning from their size; I did not draw it. I ask for one. An editor may prefer none, as the game map shows no drop here.
- **Whether people can step off the strips at all.** The data here shows the drop, not that. The arrows rest on the zone review's word.
- **Doorway sides at the chambers.** They are true to the data, but so small that they look like dark blocks at normal size. I raise nothing.
- **Ways past the doors.** They are drawn as wide as the door. Behind _7mc and _7m5 the 3D view shows open halls, not corridors, so this fits; I did not look behind the other four.
- **Corridor width on the other maps.** I see only this map's drawing and take the zone review's word that the others have 18 px.
""")
