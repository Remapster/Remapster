import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is at the style guide of today: straight built walls, one laid floor, eight filled holes without arrows, thin stairs, and ways past the edge that fade out. Every place can be reached and the game map prints no names here. One fault is left, for compose: the fade at the hall's two stairs also takes a piece out of the hall's west and east walls."
d['new']=[{"role":"compose","cell":"G-8/c2","box":[898,994,932,1018],"ids":["wall-t61025","wall-t744f1"],"severity":"medium","category":"wrong",
"title":"The hall's west and east walls have a gap beside the stairs",
"text":"On the finished map the hall's west wall (x 902) fades out at about y 1015 and starts again, cut off raggedly, at about y 996; between them is bare paper. It looks like an opening to the west. In drawing.svg wall-t61025 and wall-t744f1 run through without a break, the game map draws both walls whole, and in 3D they are solid. The fade of the ways past the passage (floor-11, floor-12) reaches these walls too. Right: the two hall walls go on at full strength from corner to corner, and only the context floor, its stairs and its inner side (x 928 and x 1120) fade. Also in: I-8 (x 1146, the same heights)."}]
d['changes']=[{"id":"F002","status":"fixed","why":"floor-9 now goes on from the corridor without a seam at x 1280, and its floor and both walls fade out before x 1314; floor-11 and floor-12 fade out too, with a side towards the open middle. The gap this fade leaves in the hall's walls is a new finding."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of the regeneration, map 9/14

- The ticket's points are met: walls, floors, the ways past the edge, and the eight holes, filled up to their line and without arrows. There are no exits or labels here: the game map prints no names, and `exits.json` is empty.
- New, for compose: the hall's west and east walls have a gap at about y 996 to 1015, beside the stairs down to 9/15. The walls are whole in `drawing.svg`; the fade takes them out.
- F002 is fixed: the corridor's east end and the two stairs now fade out with their sides.
- `reach` lists no floor at the way to 9/13 at (902, 928). It is 16 yalm higher, and the hall's wall is solid here. `lint`'s two loose ends are the sides of the platform's steps. The two drops in `drops` are the fallen blocks.

Unsure of:

- **The hall's open middle.** It is left as bare paper. By W-11 and W-12 I read it as neither a hole nor a pit: a parapet stands before it, and people walk down to its floor on 9/15 by the stairs. The editors may want it marked as lower in some way.
- **The fallen blocks in the southeast corridor (I-9/d3).** In 3D they take most of the width. I could not tell whether a player can get past. The floor data and the game map go on behind them, so the way is drawn open.
- **The landings' tone.** The south terrace's two corner landings are 6 yalm lower than its middle and have the same tone. The stairs between them show the climb.
""")
