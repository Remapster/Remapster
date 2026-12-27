import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map follows the data closely: tunnels, five chambers, the four decks with their ramps and the four open passages are all there, and every spot can be reached. One tiny blemish at the line ends of two decks; nothing for a role to fix."
c=d['coverage']
c['H-8']+="; the short jambs wall-5 and wall-6 are the gate's sides and meant"
c['I-8']="both chambers, the short way between them, the two decks and their ramps agree with texture and heights; the three cell doors are open; the drops listed here are crates or lie in the sealed store, so no line is missing; only a tiny round line end at 1130,1056"
c['H-9']+="; the short jambs wall-7 and wall-8 are the gate's sides and meant"
c['I-9']="both decks, their ramps and the three cell doors agree with the data; 3D shows boards nailed across the south ramp only, so its stair lines are right; the drops listed here lie under the decks; two tiny round line ends at 1120,1129 and 1138,1129"
d['new']=[{"role":"compose","cell":"I-9/b2","box":[1117,1126,1141,1133],"ids":["wall-tc0af9","ledge-16","wall-t845c8"],"severity":"low","category":"design",
"title":"Round line ends at the deck corners beside the cell doors",
"text":"The ends of wall-tc0af9 at (1120,1129) and ledge-16 at (1138,1129) are round in map.svg and stand about 1 px past the thinner room line floor-11 that meets them, which leaves a small notch. In drawing.svg both are built walls with square ends, as ledge-15 beside them still has. Right is a square end flush with the room line. It shows only when zoomed in. Also in: I-8, wall-t845c8 at (1130,1056), where floor-10 meets it."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 54/4

No fault for a role to fix. One low finding for compose: round line ends at three deck corners.

Unsure of:

- The doors of the six small cells lie at the edge of the decks, 4 yalm below them. Their openings (I-8, I-9) can be read as ways onto the deck. The openings are what the rules ask for (R-03), and the faint lines of the cells hint at the lower level, so I raised nothing.
- The middle east chamber (I-8) is not on the game map. The data has it as walked floor with an open way in, so it is right to draw it.
- The drawn part of the map is very small on its page. That is the scale of the data and of the game map.
""")
