import json
D=["decorator"];R=["reviewer"];DR=D+R
def e(i,f,t,b,**k): return dict(id=i,**{"for":f},text=t,applies_to={"box":b},**k)
h=[
e("closed-rim",DR,"The rim is closed all round and so is the south end of the bridge: the data has no exit on this map (T-06, E-01). The whole arena is one island for svgq.py reach, and that is meant.",[640,520,1400,1680],meant=True),
e("platform-steps",D,"Broad steps lead from the middle floor (-0.75 yalm) up to each of the four platforms (0 yalm), on the front and round its two corners. The floor is left plain there. Boxes: north 934 691 1113 742, west 819 819 870 973, south 947 1050 1101 1101, east 1178 819 1229 973.",[819,691,1229,1101]),
e("bridge-steps",D,"A flight of steps leads from the bridge (2 yalm) north down to the south platform (0 yalm), x 998 to 1050, y 1152 to 1203. The floor is left plain there.",[998,1152,1050,1203]),
e("bridge-ledges",DR,"The two lines running north from the rim are the sides of the bridge, a drop of up to 2 yalms to the platform. They end free at y 1178, where the drop falls under about 1 yalm beside the steps. The steps between them lead back up, so by E-09 no red arrow is needed.",[990,1170,1058,1254]),
e("columns",DR,"Two columns with a square foot (about 16 px) stand on each platform, each with a thin wing about 3 yalms long going outward. They are left out of the walls as small free-standing things (W-08) and the floor runs on under them. They need landmarks to be seen. Feet at about (972,665), (1075,665), (794,845), (794,947), (1254,845), (1254,947), (972,1126), (1075,1126).",[780,640,1280,1140]),
e("platform-sides",DR+["editor"],"The sides of the platforms beside the corners drop 0.75 yalm, up to 1.0 at the outer ends. They have no line: W-05 gives a platform up to about 1.5 yalms one only where the game map draws it, and this map has no game map. People cannot walk up there, only by the steps. If the editor wants the platforms to stand out, the traced lines are in walls.svg.",[666,538,1382,1254]),
e("corner-rims",DR,"The four uneven corner lines are drawn by hand along the visible ragged edge of the web floor, spikes left out. People are stopped by an unseen wall up to about 40 px further in; the strip between is floor nobody walks, drawn as floor as the brief asks. The four corners differ in the game too.",[737,602,1318,1190]),
e("door-0h1",R+["editor"],"The data has a door, _0h1, across the bridge at (1024,1411), where it passes through the outer shell of the tower. The way is left open there. svgq.py doors reports the two sides of the bridge, which run along the way and do not shut it. The pictures show no door leaf. Not known: whether it opens in the game, and so whether players ever walk the bridge south of it. If they never do, the editor may want the bridge to end at the door.",[982,1400,1066,1664]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Spire of Holla, 17/101: cartographer, r0

There were no remarks and no findings. The map has no game map, so shapes and positions come from the texture map, the height map and the 3D view.

## Drawn
- One floor: the middle, four platforms and four ragged corners, with a closed rim.
- The platforms' outer sides are built walls. The corners are natural lines, drawn by hand along the visible edge of the floor.
- The bridge in the south, closed at its end, with a ledge on each side where it stands over the south platform.

## Left out or moved on purpose
- The traced square in the middle: only a seam in the floor.
- The traced lines along the foot of the steps: people walk there.
- Notches and jogs of about 1 yalm or less in the platforms' outer sides and in the bridge.
- The lines at the platforms' sides (drop of 0.75 to 1.0 yalm), by W-05.
- The columns and their wings: left to the decorator as landmarks.
- The outer ring of piers and the arc south of it: the shell of the tower, with no floor people reach.

## What the checks still report
`svgq.py finish` is not clean, and I left these as they are:
- lint: the two free ends of the bridge's ledges, beside the steps.
- reach: the arena is an island, as the map has no exit; the handoff says it is meant, so the check passes.
- doors: _0h1, because the sides of the bridge pass through the door's box. The way itself is open.
- drops: 18, at the platforms' sides, the columns, their wings and the web on the north platform.

## Unsure
- Whether the platforms' sides should have a line. Without one, only the decorator's steps and columns show the platforms.
- Whether players ever walk the bridge south of door _0h1.
- Whether the rim in the corners should follow the visible edge, as drawn, or the unseen wall up to about 40 px further in.
""")
