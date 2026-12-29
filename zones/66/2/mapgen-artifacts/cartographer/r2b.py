import re,json
from shapely.geometry import Polygon,box
s=open('out/drawing.svg').read()
pts=lambda d:[tuple(map(int,p)) for p in re.findall(r'(\d+),(\d+)',d)]
get=lambda i:re.search(rf'<path id="{i}"[^>]* d="([^"]*)"',s).group(1)
fl=Polygon(pts(get('floor-1').split('Z')[0])).buffer(-1.5)
for i in range(5,15):
    d=get(f'floor-{i}'); p=Polygon(pts(d)).buffer(0).envelope.intersection(fl)
    q=[(round(x),round(y)) for x,y in p.exterior.simplify(.5).coords[:-1]]
    n='M'+' L'.join('%d,%d'%a for a in q)+' Z'; print(i,d,'->',n); s=s.replace(f'd="{d}"',f'd="{n}"')
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='pit':
        e['id']='pond'; e['text']="The dark shape at the end of the cave is a pond, not a pit (F002). The floor has an opening there. wall-6 is only the rock wall behind the water; the near side, from (1226,1059) by (1232,1059), (1240,1053), (1248,1056), (1255,1056) and (1258,1052) to (1259,1047), has no line in the drawing: the water and its edge line there are the decorator's (F003)."
    if e['id']=='footbridges':
        e['text']="Ten log footbridges, some 5 by 13 px, carry the walkway over gaps. Each is laid floor (floor-5 to floor-14, on floor-L1), lighter than the ground, from its inner side as far as the rim wall: the real pocket between bridge and wall is only 3 to 6 px deep and would be filled by the strokes. The two faint short lines across each are the walls of the gap below it. The game map draws none of this."
json.dump(h,open('out/handoff.json','w'),indent=1)
ed=["floor-%d"%i for i in range(5,15)]
json.dump([
{"id":"F002","reply":"fixed","text":"data-pit is off. wall-6 is now an open line: only the rock wall behind the pond. Its near side has no line, as the decorator draws the pond and its edge there (F003); the handoff gives the points. The floor keeps its opening for the water.","changed":["wall-6"]},
{"id":"F005","reply":"fixed","text":"The bridges had a floor on floor-L1 (floor-5 to floor-14), but in the colour of the ground, so they did not show. It is now rm-f-floor_built and reads as ten light bridges under the lines, which stay as they are. Their outer edges are pulled in about 1 px so that no light corner shows outside the rim wall.","changed":ed},
{"id":"F006","reply":"fixed","text":"data-covered=\"yes\" is on the floors of all three ways out; their sides are dashed in the preview.","changed":["floor-2","floor-3","floor-4"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
sub("# Report, cartographer, 66/2 r1\n","""# Report, cartographer, 66/2 r2

**F002, fixed:** the pit mark is off. `wall-6` is only the rock wall behind the pond; the decorator draws the water and its near edge.
**F005, fixed:** the ten footbridges had floor, but in the colour of the ground. It is laid floor now and shows.
**F006, fixed:** the three ways past the passages are marked as covered, so their sides are dashed.

## From r1
""")
sub("Nothing else changed since r0. The rest of this report still holds.","## The whole map")
sub("**The pit** in the cell is drawn as a pit (W-12), not water.","**The pond** at the end of the cave is an opening in the floor. The surveyor took it for a dry hole and found no water there; the zone's review compares it with the ponds of 66/3 and 66/9.")
sub("- The two lines across each footbridge can be read as stairs.\n","")
open('out/report.md','w').write(r)
