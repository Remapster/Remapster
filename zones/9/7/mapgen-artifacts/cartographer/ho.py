import json
p='out/handoff.json'; h={e['id']:e for e in json.load(open(p))}
h['corridor-fades']['text']="The stair corridor climbs from -32 to -16 and goes on into map 9/6 at its east end. Its data stops at x 960, right beside the north rooms, so its last 32 px (x 928 to 960) are drawn as context and fade out, as on the game map. A longer way would run into the north-west room, whose floor is 16 yalms lower. The end is open on purpose. The floor is marked data-covered=\"no\": the game map draws the way openly, with solid sides."
h['lift-shaft-ring']['text']="The ring in the middle of the round hall is the edge of the lift's platform (lift @093, to 9/0, 9/5 and 9/6). The platform, 8 yalms across, fills the shaft, so there is no open part round it: plain floor inside, no hole and no pit mark (E-10). It needs the label \"Elevator\". The game map leaves the ring out. Its radius is 14 px; the traced line, radius 17, lay under this floor."
h['narrow-doors']['text']="The game map draws the ways between the rooms as wide as their alcoves. The real openings are about 10 px wide, at the four doors and also at the stair corridor's foot and both ends of the east corridor. They are drawn at their true width: the line ends stand 12 px apart, as the square ends of the lines take about 3 px of that. The two wall faces at each, 2 to 3 px apart, are one line."
h['dais']['text']+=" The steps lie wholly inside the chamber, so by F-08 they are not drawn."
h['corridor-stairs']={"id":"corridor-stairs","for":["decorator"],"text":"Two flights of real steps in the stair corridor, plain floor in the drawing. South flight: x 851 to 877, about y 904 to 964, climbing north from -32 to -24. East flight: y 851 to 877, about x 902 to 960, climbing east from -24 to -16; it runs on into the part that fades out from x 928. The bend between them is flat.","applies_to":{"box":[848,848,964,968]}}
json.dump(list(h.values()),open(p,'w'),indent=2)
open('out/report.md','w').write('''# Pso'Xja 9/7, r0 for the regeneration ticket

No remarks and no findings to answer. The rooms and walls stand where they stood; the drawing was brought to the style guide of today.

Changed:
- Styles: the drawing's own classes now have the values of today's `tokens.css` (walls 3 px, the new floor colour).
- Passage to 9/6 (E-02, E-03): the way past the end is 32 px long, and its sides are solid and fade out, as on the game map. Before, they came out dashed, as if rock lay over the way.
- Openings (R-03, R-06): the line ends at the four doors, the stair corridor's foot and both ends of the east corridor went back 1 px each. The square line ends had left about 7 px of the 10 px door open; now it is about 9.
- Round hall: its circle is made of shorter arcs, so that it comes out rounder in the finished map.

Looked at and left:
- Lift: a plain platform with a ring (E-10), no hole or pit mark. The platform fills the shaft, so no open part is left round it.
- Holes and pits (W-11, W-12): none found in the floor of this map.
- Square chambers: floor with walls, not rooms, as the game keeps none apart here (R-02).
- Dais in the north-east chamber: its ledges stay; the game map leaves it out.
- All ground is laid stone, so all walls are built and straight.
- Labels and stairs are the decorator's; the handoff says where the stairs are.

`svgq.py finish`: all four checks clear.

Unsure:
- whether the ring round the lift should stay, as the game map has none, and whether the other maps of the zone draw this lift in the same way: their drawings are not in the sandbox;
- the height tone was left as mapgen works it out. The stair corridor climbs 16 yalms and hardly gets lighter; `mg tone --highest` could make the climb show more.
''')
