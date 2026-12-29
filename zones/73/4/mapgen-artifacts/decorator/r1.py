import re,json
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<circle id="(column-|teleporter-[a-z-]+-pole-)[^>]*/>\n','',s)
s=s.replace('M1014,','M1018,').replace(' L1034,',' L1030,')
for i,x,y in(('teleporter-north-east',1088,896),('teleporter-south-west',960,1152),('platform-north',1024,960),('platform-south',1024,1088)):
    s,n=re.subn(rf'<(circle|rect) id="{i}"[^>]*/>',f'<rect id="{i}" data-layer="landmarks" class="rm-s-decoration" x="{x-10}" y="{y-10}" width="20" height="20"/>',s)
    s,m=re.subn(rf'<circle id="{i}-disc"[^>]*/>',f'<circle id="{i}-disc" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="6"/>',s)
    assert n==m==1
open(p,'w').write(s)
f={x['id']:x['ids'] for x in json.load(open('findings.json'))['findings']}
stairs=[f'stair-{n}-{i}' for n in('north','south') for i in range(1,7)]
json.dump([
 {"id":"F001","reply":"fixed","text":"All four are now a square outline of 20 by 20 px round a ring of r=6, both rm-s-decoration without a fill, at the four places named. The pole dots are gone.","changed":f['F001']},
 {"id":"F002","reply":"fixed","text":"All ten column rings are taken out.","changed":f['F002']},
 {"id":"F004","reply":"fixed","text":"All twelve lines of both flights are now 12 px long, from x 1018 to 1030, centred in the corridor.","changed":stairs}],open('out/replies.json','w'),indent=1)
box={"box":[820,760,1228,1288]}
json.dump([
 {"id":"no-names","for":["reviewer"],"text":"labels.json is empty on purpose: the game map prints no place name on this map, and the brief lists no exit. The teleporters have no label, as neither the game map nor a remark names them.","applies_to":box},
 {"id":"more-than-game-map","for":["reviewer"],"text":"The game map draws only walls and floor. The stairs and the four platforms come from the texture, the height map and the 3D view. The blue discs are platforms, not water, so they have no water colour. Columns are left out, as on the other maps of the zone (F002).","applies_to":box}],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 73/4, round r1

## Findings

- F001, fixed: the four platforms have one drawing, a square outline round a ring, without fill or dots.
- F002, fixed: the ten column rings are gone.
- F004, fixed: the stair lines are 12 px long, as wide as the flight, in the middle of the corridor.

The new doorways of the floorplan (F003) touch nothing of the decor.

## On the map now

- Stairs: two flights of six lines, north (y 886 to 906) and south (y 1142 to 1162).
- Landmarks: four platforms, at (1024, 960), (1024, 1088), (1088, 896) and (960, 1152).
- No water, no labels and no exits: the game map and the brief have none.

## Unsure of

- The form of the platforms follows the text of F001. The other maps of the zone are not in this sandbox, so it was not compared with them.
- Whether the teleporters should have a label. Only the marker ids speak of them here.
''')
