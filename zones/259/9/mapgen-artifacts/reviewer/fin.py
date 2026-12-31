import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is true to the data and the game map: every way runs through, and the halls, landings, basins and three gates are there. The strips of waterway beside the way are now drawn at all 15 crossings between two basins, with water in them. Nothing is left to raise."
d['remarks']={"cartographer:channels-run-on-beside-the-ways":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"At (1024,768) the outer walls turn at y 752 and y 784 and join across, and the water runs through both strips. The other 14 crossings are drawn the same way, and the ways are unchanged."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 259/9

All 33 cells looked at. No new finding. F001 is fixed, and the remark channels-run-on-beside-the-ways is followed at all 15 places: both strips are open, with water in them.

## Routes

- Passage to 259/11 (J-6) to the square landing in E-7, by I-6, H-6, G-6, F-6: open all the way, nothing raised.
- Hall in I-6 to the passage to 259/4 (J-10), by J-7, the octagonal landing in I-8/J-8, J-9: open. From J-10 a player sees that the way goes on through the gate.
- Hall in G-6 to the passage to 259/3 (G-11/H-11), west way by G-7, G-8, the hall in F-8, G-9, G-10: open, also at the door _p7d.
- Hall in G-6 to the passage to 259/3, east way by H-7, the hall in H-8, I-9, H-10: open, also at the door _p7e.
- The square landing in E-7 is a dead end, as on the game map.

## Checks

- doors: _77b is listed with no line. It is the gate at the passage to 259/11, where the way is open on purpose.
- drops: the 14 listed are the wooden platforms and storage racks in the hall in H-8 and the landing in J-10. By W-05 a platform up to about 1.5 yalms has a line only where the game map draws one, and it draws none.
- decor-check: the six gate pieces lie on the end walls on purpose.
- stops: the one unseen wall, in the hall in H-8, stands at crates and closes no way.

## What I am unsure of

- The strips show only about 4 px of water between the two lines. That is their true width, but at zoom 1 they are easy to miss.
- The game map draws a wall across each strip. The texture shows the channel going on, and the remark asks for it.
- The halls lie up to 5 yalms below the ways, yet all floor has one tone. That is the usual setting for a map with little height; an editor who wants to see the levels can set the three heights.
- The gates are two pieces with the way open between them, where the game map draws one bar. That follows E-01.
""")
