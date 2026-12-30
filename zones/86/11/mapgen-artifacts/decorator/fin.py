import json,re
new=open('out/decor.svg').read(); old=open('decor.svg').read()
g=lambda s:dict(re.findall(r'<path id="(stairs\.[^"]*)"[^>]* d="([^"]*)"',s))
a,b=g(old),g(new); ch=[i for i in a if a[i]!=b[i]]
json.dump([{'id':'F002','reply':'fixed','text':'Each short end is led on by 1 to 4 px along its own direction, onto whole px inside the wall line; the points between stay. Measured on the composed map, where the walls are rounded: both ends of all 30 lines now lie under the ink, with their corners, and none comes out behind it. 11 lines that the finding does not name were short too, or only just touched the ink, and got the same; stairs.nw-5 was right and stays.','changed':ch}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='one-way-arrows':
        e['id']='no-one-way-arrows'
        e['text']='The six ledges across the ways (drop-n, drop-w-n, drop-mid-n, drop-mid-s, drop-w-s, drop-e) have no red arrow on purpose: remark no-drop-arrows. The data has a wall along the upper edge of each, so people cannot drop there. The ledges stay. The notes of the surveyor and the cartographer that call them one-way drops are out of date.'
        e['for']=['reviewer','cartographer']
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write(f'''# Decorator, map 86/11, round r0

## Remarks and findings
- no-drop-arrows: done. The six red one-way arrows are out, and nothing takes their place. The ledges are the cartographer's and stay.
- F002 (stair lines short of the wall): fixed. {len(ch)} of the 30 lines are led on by 1 to 4 px at their short ends and now end under the wall line. The finding names 18; the other {len(ch)-18} were short too, or only just touched the wall.
- The ticket's change to the red arrows (#334) touches nothing here: the map has no red arrow any more.

## Drawn
- The two green pools of the game map, north-east and south-west, in the pond colour with a thin edge.
- Five stair lines on each of the six slopes out of the two halls.

## Left out on purpose
- Labels: the game map names nothing here and there are no exits to other zones.
- The four shallow pools across the ways: plain floor on the game map.
- Plants and boulders: the game map draws none.

## Unsure
- That people cannot drop at the six ledges comes from the collision data; nobody has tried it in this zone.
- The game map gives the pools no outline; the thin edge follows S-04.
''')
print(len(ch))
