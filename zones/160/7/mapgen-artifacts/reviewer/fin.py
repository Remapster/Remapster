import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clear and true to the data: both exits and both passages are open, every wall joins, and the shape is the one of the game map with the south way and the two holes added. One small blemish: the head of the one-way arrow sits close to the wall of the round cave."
d['coverage']['I-9']="round cave with its pillar, all four ways open; the ledge across the south mouth is a real drop; the head of the one-way arrow is tight to the west wall"
d['coverage']['K-9']="exit arrow starts beside the end of the drawn road and points away from the passage above it; the name is clear of everything"
d['new']=[{"role":"decorator","cell":"I-9/a3","box":[1100,1140,1132,1172],"ids":["one-way-south-ledge"],"severity":"low","category":"design",
"title":"The head of the one-way arrow is tight to the cave's west wall",
"text":"The left wing of one-way-south-ledge ends about 6 px from wall-t16b4e, at (1108, 1159), and its light border touches the wall. E-09 wants room around the head. The arrow is right in place and direction; moved about 5 px to the south-east along ledge-1, its anchor still on the ledge, the wing comes clear of the wall. Keep the tail clear of wall-td88c0 and the head clear of lantern-pillar."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 160/7, Den of Rancor

One finding, low: the head of the red arrow at the south ledge is tight to the wall. Nothing else needs a change.

Looked at closely and found right:

- The two holes in the west tunnel: seen from above in 3D, floor lies below both.
- The ledge of the south way: the ground falls from about 13 to 5 yalms within a few steps, and in 3D the way is a hole high in the wall.
- The drops the check lists: the two of about 5 yalms are on the tunnels past the zone lines, which are left out. The others are low banks of 1 to 1.9 yalms along the walls of the wide east cave.

Unsure of:

- **Height tone.** All drawn floor has the same tone, though the wide east cave lies about 10 yalms below the round cave and the way to 160/8 goes down to -16. One step of tone is 15 yalms here, so little could show. I raised nothing, as a map with little height hardly changes colour (H-01). If the editors want the east cave darker, the cartographer can set the three heights.
- **Arrow to Temple of Uggalepih.** It points east, while the way itself runs on to the north-west. The passage to 160/8 lies right above the exit and leaves no room there, so I took the decorator's reason.
""")
