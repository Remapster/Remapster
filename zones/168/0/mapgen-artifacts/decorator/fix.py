import json,re
p='out/decor.svg'; s=open(p).read()
# inner1, outer1, outer2, inner2 (west); east mirrored about x=1068
S=[((1027,472),(1021,462),(1031,456),(1037,466)),((1014,484),(1006,476),(1014,468),(1022,476)),
((1007,500),(996,495),(1001,484),(1012,489)),((1004,517),(993,517),(993,505),(1004,505))]
for i,q in enumerate(S,1):
  for side in('west','east'):
    f=['%d,%d'%(x if side=='west' else 2136-x,y) for x,y in q]
    d=f'M{f[0]} L{f[1]} A6,6 0 0 {int(side=="west")} {f[2]} L{f[3]}Z'
    s,n=re.subn(rf'(id="slab-{side}-{i}"[^>]* d=")[^"]*',lambda m:m[1]+d,s); assert n==1
open(p,'w').write(s)
p='out/labels.json'; j=json.load(open(p)); l=j['labels'][0]
l['anchor']['map']=[960,1308]; l['arrow'].update(gap=68,length=84); l['label']['offset']=[0,174]
l['note']='exits: Quicksand Caves; moved with its arrow to the middle of the mouth, where the drawn way ends (E-05)'
json.dump(j,open(p,'w'),indent=2)
json.dump([
{"id":"hole-rim-climb","for":["reviewer","cartographer"],"text":"The small two-way arrow on the east rim of the hole (E-09) is a deduction, not a fact from the data. stops.geojson knows only the drop of 3 yalm to the west and no way back. But the tunnel is the only way from the exit to the hall, so people must get up here. Question for the editors: do players climb this rim, or are they carried up? If carried, a jump line (E-13) takes the arrow's place.","applies_to":{"box":[941,1071,1000,1098]}},
{"id":"no-stage-stairs","for":["reviewer"],"text":"No stairs are drawn in the hall: the way up to the stage is a plain ramp without treads (F-08), and the rims of the stage have no arrow, as the ramp is in the same hall (E-09). The kerbs round the bench and the altar and the grooves in the stage floor are left out as too low and too fine.","applies_to":{"box":[964,404,1172,604]}},
{"id":"only-exit-name","for":["reviewer"],"text":"The exit is the only label. The map has no game map, and no file here names the hall, the altar or the corridor (N-01).","applies_to":{"box":[826,404,1220,1530]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, Chamber of Oracles (168/0), round r0

There were no remarks and no findings, and there is no game map to compare with. Shapes come from the texture map, the height map and the 3D views.

## Drawn
- The altar at H-4: its plinth, the tall tablet and the round disc before it, in the paper colour.
- The eight sloped slabs on the bench beside it, four on each side.
- A small red two-way arrow on the east rim of the hole where the tunnel meets the corridor.
- The exit label Quicksand Caves, moved with its arrow to the middle of the tunnel's mouth.

## Left out
- Water: the map has none. Stairs: the way up to the stage is a ramp.
- The low kerbs, the grooves in the stage floor and the loose stones in the hole.
- Names for the hall, the altar or the corridor: no source here has any.

## Unsure
- The two-way arrow. The data shows only a drop of 3 yalm there and no way up, yet it is the only way from the exit to the hall. An editor should say whether players climb it or are carried up.
''')
