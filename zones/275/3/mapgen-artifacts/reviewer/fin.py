import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"I-9":"round room, three corridors join, all mouths open",
"I-10":"passage to 275/0 runs on past the door and fades",
"F-10":"hall walls join, both west ways open; the terraces, 6 yalm up, are closed off as they should be",
"G-10":"south passage and north corridor open; the two ramp ledges end square at x 866, see the finding"})
d['summary']="The map shows every hall, round room and corridor of the game map in its true place, with all five passages open and no wall across a way. The two halls also show the drops the game map leaves out. One blemish is left: two ledges end cut off square."
d['new']=[{"role":"compose","cell":"G-10/b2","box":[838,1250,872,1310],"ids":["ledge-t6395b","ledge-tbfd51"],"severity":"low","category":"design",
"title":"The two ramp ledges end cut off square",
"text":"In the west hall the ledges on both sides of the ramp end in the open at (866,1257) and (866,1303), where the ramp has climbed to their height. The end itself is right, but both lines keep their full width and stop square. W-10 wants a line that ends in the open to taper to a point over its last 28 px, which compose does. The lines in drawing.svg are plain, as they should be. Right: both ledges run out in a point at x 866. Perhaps the join of ledge-t275a7 and ledge-t5a09a at x 845, 21 px before the end, keeps the taper from being made; that is a guess."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 275/3, Outer Ra'Kaznar [U1]

All 20 cells looked at. One finding, low, for compose: the two ledges beside the ramp of the west hall end square instead of in a point (W-10).

## Unsure

- **Sunken part of the north-east hall, one-way drop (E-09).** The bank slopes from about 190 to 183 yalm and then falls about 3 yalm to the floor at 180. Whether people can drop in there has not been tested in the game. No finding; if an editor confirms it, a red arrow across the north ledge near (1084,790) is needed.
- **Width of the corridors and round rooms.** They are drawn about 3 px narrower on each side than the floor data and the game map have them. A 3D view from above of the round room at (924,800) gives about 45 px across, against 44 px drawn, so the drawing holds there. The other rooms and the corridors were not measured one by one.

## Looked at and left

- The hard tone steps in the climbing corridors: H-02 has a long ramp go from shade to shade.
- The drops the check lists without a line: the five of 3.3 yalm are the foot of the sunken part's bank, whose ledge is drawn along the top. The next two, of 2.2 yalm, are 4 yalm long, and the 1.1 yalm ones shown are under 3 yalm long; the rest of the list was not gone through one by one.
- The two closed spots at the terraces of the west hall: they are 6 yalm over the hall floor, with no way up from it.
""")
