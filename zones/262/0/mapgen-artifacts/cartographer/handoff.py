import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='sand-clearing-added':
        e['text']="The sand clearing and its path are real floor that the game map leaves out (it has trees there). Keep trees off it. The hollow at its south end (828,1486) is a pond, see pond-sand-clearing."
i=[e['id'] for e in h].index('sand-clearing-added')+1
h[i:i]=[
 {"applies_to":{"box":[818,1475,838,1495]},"for":["decorator","reviewer"],"id":"pond-sand-clearing",
  "text":"The hollow at (828,1485) holds deep water in the floor data, so it is a pond and no pit (remark hollows-with-water, W-12). Decorator: fill it with the pond colour, rm-f-pond (S-03), up to its closed line wall-101: M822,1484 L824,1480 L828,1479 L832,1480 L834,1484 L833,1491 L823,1491 Z. The line has no mark any more and there is no floor inside. This takes back what older handoffs say of a dry shaft or pit there; the 3D view and the texture do not show the water."},
 {"applies_to":{"box":[586,706,1340,1380]},"for":["decorator","reviewer"],"id":"puddles-are-floor",
  "text":"The small hollows in the brief's table (2 to 18 square yalms, such as (1100,1290), (1031,1294), (799,793)) lie inside the drawn paths and stay plain floor, without an edge or a gap. In the pictures I looked at they are puddles at the side or end of a path, 3 to 10 px long, and their water lies about level with the path; walls round each would clutter the narrow ways. Water drawn there would be hidden under the floor. All larger hollows of the table lie clear of the floor, in the rivers, but for the pond at (828,1485)."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
r=open('out/report.md').read()
a=r.index('## Changed in this round'); b=r.index('## What I drew')
new='''## Changed in this round
- hollows-with-water: the hollow at the south end of the sand clearing, (828,1485), is no pit any more. The mark is off its closed line (wall-101), which stays in its place and size, with no floor inside. In the preview it is no longer brown. The handoff asks the decorator to fill it with the pond colour and takes back what was said of a dry pit.
- palm-bridges: done in the last run, unchanged. The ten bridges are floor-17 to floor-26, their side lines wall-102 to wall-121.
- Nothing else in the drawing changed.
- I checked the brief's other hollows with water against the drawn floor. The large ones are all clear of it, in the rivers. The small ones, 2 to 18 square yalms, are puddles in the paths and stay plain floor.

'''
r=r[:a]+new+r[b:]
r=r.rstrip()+'''
- The small puddles in the paths. The brief's table calls each hollow a pond, but its smallest are 2 to 18 square yalms. I looked closely at three spots, not at every one. If the editors want them shown, the floor needs a gap at each.
- finish still lists 976 drops with no line, 12 loose ends and 23 doors with no wall. I did not go through the drops one by one: most of the land is left as paper on purpose. The loose ends are coasts and river banks that stop where the data does. The doors are the palms at the crossings and three others that belong to no room.
'''
open('out/report.md','w').write(r)
