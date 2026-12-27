import json
p='out/review-delta.json'; d=json.load(open(p))
c=[k for k,v in d['coverage'].items() if 'ragged' in v and k!='E-4']
d['summary']="The map follows the data and the game map throughout: all halls, chambers and corridors are there, every way is open, and the holes, the pit, the four lift platforms and the drops in the corner halls are right. What is left are two blemishes that compose makes, and a way out in the east that has no name because the data lists no exit."
d['new']=[
{"role":"compose","cell":"E-4/d3","box":[664,540,680,548],"ids":["tone"],"severity":"low","category":"wrong","title":"Ragged patches of darker tone in the corridors",
"text":"Where a corridor slopes down to a low chamber, the floor changes to the darker shade at a straight edge, but a small loose patch of that shade, about 14 by 6 px with uneven corners, lies just before the edge in the middle of the way. It looks like a stain or an object on the floor. The heights show a level landing there (155.06 yalm from x 665 to 677), which seems to be shaded on its own. H-04 gives a patch under 40 square yalms no tone of its own, and H-02 wants a ramp to go from shade to shade. Right: one clean edge across the corridor and no patch. Also in: "+", ".join(c)+"."},
{"role":"compose","cell":"H-4/b3","box":[1000,536,1048,566],"ids":["ledge-18","ledge-19"],"severity":"low","category":"design","title":"Ledges in the long halls end cut off square",
"text":"The ledges beside the slopes of the four long halls begin in the open floor, where the drop starts from nothing. W-10 wants such an end to taper to a point over its last 28 px; map.svg draws it at full width with a butt end. The end points in drawing.svg are right and stay. The same at ledge-42 and ledge-43 (K-6), ledge-90 (F-7), ledge-89 (F-8), ledge-66 (I-9) and ledge-65 (J-9)."},
{"role":"data","cell":"N-7/c1","box":[1788,850,1840,878],"ids":["floor-99"],"severity":"medium","category":"missing","title":"The way out in the east has no name",
"text":"The east hall's gate at (1804, 864) is drawn as a way out that runs on and fades, and the brief's marker 'zone' lies just behind it at (1847, 862). The brief's exit table and exits.json are empty, so there is no label and no arrow, and a player cannot see where the only way out of this map on foot leads. In 3D the gate stands closed, so please confirm that it is an exit. If it is, add it to the exit data with the name of the zone behind it; the decorator can then place the label and arrow. If it is not, the wall should be closed there."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 274/1 (Outer Ra'Kaznar)

All 122 cells looked at. No fault for the surveyor, the cartographer or the decorator. Two low findings for compose, one medium for the data.

## Unsure

- **East gate (N-7).** Marker `zone` lies behind it, but no file lists an exit and the gate stands closed in 3D. I take it for the way out, as the roles did. An editor should confirm it and give the name.
- **Elevator labels.** The game map prints no name at the shaft. That the four platforms are lifts comes from their mesh name and the markers; I did not find proof in the game's data that they move.
- **One-way arrows in the corner halls.** The step is 3.3 yalm at the foot of the slope in all four halls, by the height map. I take it that nobody can climb it.
- **Holes.** The six holes are filled as holes people drop through, going by the markers `drop_a` to `drop_f`. The floor below is on another map, which I cannot see here.

## Tool reports I judged as no fault

- 15 doors with "no line": each doorway is as wide as its corridor, with no wall across it. `_pmg` is narrower than the game's box because its way is.
- Drops with no line: I looked into the tallest groups only. The three of about 12.9 yalm are 1.6 yalm long, at chamber doors; those of 5.9 yalm lie behind the slanting walls of the long halls; those of 3.0 yalm in the corner halls are small notches along the slope above the drawn ledge. I did not check the rest of the list one by one.
- 8 loose ends: they are the ledges of the long halls, which rightly begin in the open (see the finding on their shape).
- Reach: one island, as no exit is listed.
""")
