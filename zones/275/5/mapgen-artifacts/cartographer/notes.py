import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='east-gate']
for e in h:
    if e['id']=='open-ways':
        e['text']="Six ways lead on to other maps of the zone and are open here, though the game map closes them: (956,757), (1148,692), (1084,948), (828,1028), (804,1116), (916,1244). All six have solid sides, data-covered no (F005). The brief and the surveyor's open-ends also list (1073,1180) to 275/0: that is no way on, see lift-shaft."
    if e['id']=='wall-feet':
        e['text']="Left out on purpose: the ends of the plinths past the hall corners, the small diamonds and buttress feet along the walls of the large hall, and the low feet round the walls of the chambers. The west hall's four piers are drawn, see hall-piers. The drops report still names some feet, and low feet inside the west hall's piers."
h+=[
{"id":"lift-shaft","for":["decorator","reviewer"],"applies_to":{"box":[1063,1095,1233,1265]},"text":"The brown square is the open lift shaft in the middle of the building, a pit nobody can walk on, as remark lift-shaft-pit asks. The corridor from the west ends at its edge, at x 1073, with the wall line across; the floor past it is taken out. No lift, platform, name or arrow belongs there. The game map does not draw the shaft, and this map's pictures show nothing there."},
{"id":"hall-piers","for":["decorator","reviewer"],"applies_to":{"box":[808,1032,912,1137]},"text":"The four points in the walls of the west hall are solid piers, as remark wall-blocks-in-halls asks. The game map draws the hall as a plain rectangle; the texture map shows floor round their feet because the trim cuts them open."},
{"id":"ramp-arrows","for":["decorator","reviewer"],"applies_to":{"box":[1012,850,1092,893]},"text":"The style guide now names this hall (275/5, H-7): a ledge people can drop down has no arrow where a ramp in the same hall leads back up (Akaden and Spalose, 2026-12-30). The arrows set for F004 of the last run, oneway-east-ledge and oneway-west-ledge, should go. The ledge lines stay."}]
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Outer Ra'Kaznar [U1], 275/5: cartographer, r0 (regeneration)

## Remarks
- wall-blocks-in-halls, done: four points in the walls of the west hall, 32 px wide at the wall, tips at (860,1047), (860,1122), (823,1084) and (898,1084). The floor follows. All doorways are as they were. The height map has the piers' feet within 2 px of these tips.
- lift-shaft-pit, done: one closed square, x 1073 to 1223, y 1105 to 1255, marked as a pit; compose fills it brown. Its west edge closes the corridor. floor-20 is taken out, and the handoff east-gate with it. In 3D the corridor ends at a low sill with a wall far behind, as the remark says. What the last report called a shut gate is that far wall.

Nothing else in the drawing has changed.

## For the decorator
- The style guide now says that the ledges beside the ramp in the large hall (H-7) have no red arrows. The last run set two; the handoff ramp-arrows says so.

## As before
- The large hall has its true shape: cut corners, a ramp between two terraces, solid blocks at its foot. The game map has a plain rectangle.
- Left out: plinth ends behind the halls, wall ornaments and the low feet round the chambers' walls.
- The heights for the floor tone are not set; mapgen's own are in use.
- `svgq.py finish` still names two loose ends, the north ends of the ramp's ledges, which stop free on purpose, and a few low feet of walls.

## Unsure
- The size of the shaft comes from the remark alone: this map's pictures show nothing past x 1073.
- The brief still lists a passage to 275/0 at (1073,1180). The remark goes before it.
- In 3D the visible foot of the corridor walls stands about 2 px further in than the walkable floor's edge.
""")
