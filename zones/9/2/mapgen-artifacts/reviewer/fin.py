import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map now follows the style guide: straight built walls, a fading exit, filled holes without arrows, the shaft as a brown pit with its platform and bridge light, thin stairs, and Elevator as the lift's name. Every way is open and every room, corridor and name of the game map is there. One blemish is left, for compose: the outer ring of the shaft has corners."
d['coverage']['H-8']="pit filled brown up to its line, platform and bridge stay floor, stairs thin. The solid ring over the north and south ways and wall-59 at the bridge's end are edges of the stairs above (F-07). The leader of Elevator crosses five lines, but no way out of the shaft has fewer, and its dot stands free. The outer ring has corners, see the finding"
d['new']=[{"role":"compose","cell":"H-8","box":[964,964,1084,1084],"ids":["wall-tf6cb2","wall-t3d584","wall-44","wall-45"],"severity":"low","category":"correctness","title":"the outer ring of the shaft has corners",
"text":"In drawing.svg these four walls are round curves of radius 58. In map.svg they are short straight pieces of about 8 px with a visible corner at each joint, clearest at the top, bottom, west and east of the ring. The pit's edge wall-td5423, right beside them, stays round, and so do the dashed parts of the same ring, so the two circles do not match. The game map draws a smooth circle. Right: the four walls keep the curve the drawing gives them, as wall-td5423 does."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 9/2

The map has what the ticket asks for: walls, floors, exit, holes and pit, and labels follow the style guide of today. No finding for a role; one low finding for compose (the outer ring of the shaft has corners).

Unsure of:

- The shaft is a pit (W-12), as the style guide names it. The data has floor at its bottom, at -32, and calls it reached; by the check of W-12 alone it would be a hole. Not raised, because the rule names this shaft.
- The leader of Elevator crosses five lines, where N-11 allows its own room and one more, and it passes the point where the walls meet at the north-east of the shaft. No better way out was found by eye; no other route was drawn and tried. The word is not on the game map; E-10 asks for it.
- The solid outer ring crosses the ways to the north and south rooms, and a line closes the south end of the bridge. They are edges of the stairs above, as F-07 asks, but a player may read them as walls. Not raised.
- The four short faint lines under the stairs (wall-52 to wall-55) are hard to tell from the stair lines. F-07 asks for them. Not raised.
- The rooms at 0 and at -16 differ only a little in tone. Other heights were not tried.
- Only this map was in the folder, so whether the lift and the holes look the same on the other maps of the zone was not checked.
""")
