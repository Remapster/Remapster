import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The tall rock in the east chamber now has its wall, and the ways round it stay open. The map follows the data and the game map, with all six ways to other maps open. Only a low blemish for compose is left: one way past fades unevenly."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"wall-t74f35 runs round the rock along its foot in the heights and texture, floor-1 is cut along the same points, and the ways on both sides are open. The southern rock stays out, as agreed."},
{"id":"F002","status":"open","why":"Looked again: the outer side is still pale at the corner (768,1184) and gone before the inner one. It is for compose, low, and holds nothing up."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, map 69/9

The 8 cells asked for were looked at. F001 is fixed. F002 (low, compose) is still open. No new findings.

## Unsure of

- The rock at (1312,1145) is now drawn as rock, though the walkable data counts it as floor and the game map leaves it out. The heights, the texture and the 3D view show steep rock joined to the spur.
- The ice pillar's outline is the decorator's choice. The game map does not draw it. I find it right, as people walk round it.

## Flagged by the tools, and fine

- Doors _jxd, _1xs, _1xp and _1xk: their boxes are as wide as the tunnel or wider, and the lines named are its side walls. No way is shut.
- Drops: the tallest left are at the ice doorways, where the floor runs through. Most of the small ones I judged in r0 from the list and the cell pictures, not each in 3D.
""")
