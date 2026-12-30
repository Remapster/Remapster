import json
p='out/labels.json'; d=json.load(open(p))
L={l['id'].split(':')[-1]:l for l in d['labels']}
l=L['z2u6']; l['label']['offset']=[-40,465]; l['leader']['points']=[[23,412]]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('crag-seen-from-above','small-exit-names')]
for e in h:
    if e['id']=='ordelle-exit-h6-no-arrow': e['applies_to']['box']=[885,578,1055,895]
    if e['id']=='fewer-trees': e['text']=e['text'].replace('two of them below the exit name; of','two of them south of the outer wall\'s corner; of')
h+=[
{"id":"cave-name-f11","for":["reviewer"],"text":"The remark ordelles-caves-f8-exit-type asks for the name of z2u6 at about (828,1272), F-10. With the map number that compose now adds as a third line (#92), it does not fit there clear between the grid lines at y 1216 and 1344: either the O touches the wall at (748,1226) or the number the wall at (876,1328). It has the type exit as asked, and stands one cell lower on the empty land, centre about (732,1407). The leader starts at the asked dot, is about 415 px long, and crosses the road once and the outer wall once, besides the side of the cave way.","applies_to":{"box":[650,915,820,1470]}},
{"id":"exit-z2ua-type","for":["reviewer"],"text":"The exit name of z2ua has the type place: an exit never takes the types building or door (N-03), and the full size with its map number fits nowhere near, clear of the road, the ledge and the grid lines. It is paler and slanted, unlike the other two. Its short arrow is gone, as it stood against the map number; the name stands right above the cave mouth. The box of svgq labels touches the wall, road and trees; the letters do not.","applies_to":{"box":[885,1140,1105,1245]}},
{"id":"drops-without-arrows","for":["reviewer"],"text":"stops.geojson now lists long one-way drops along the ledges on open ground, for instance F-6, E-8, J-7, H-8 and G-10, each with a way back round the end. The map has no red arrows there (E-09) and none were added in this run, as neither its reason nor a remark asks for them. Say so if they are wanted.","applies_to":{"box":[400,500,1550,1425]}}]
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, map 102/0, r0 of the regeneration

## Remarks

- **crag-front-view**: done. The stencil crag stands with its foot at (1360,1112); the old outline, icon, stands and posts are gone. Name and leader are unchanged.
- **crystal-ridges-as-chains**: done. Two chains, on the lines given.
- **ordelles-caves-f8-exit-type**: done, except for the place. The name has the type exit, two lines and a leader from the same dot, and the tree is 20 px further east. At F-10 it touches a wall once the map number is added, so it stands one cell lower, at F-11.

## Names and map numbers (#92)

- **Map #1** (H-6): name 46 px higher, so name and number stand between two grid lines, clear of the outer wall.
- **Map #2**: at F-11, clear of road, trees and walls.
- **Map #3** (H-9): name lower, off the road, in the type place in place of building (N-03). Its short arrow is gone, as it stood against the number.
- **Jugner Forest**: 47 px higher, as a grid line ran between its two lines.

Water, roads, hills and the other trees are unchanged.

## Unsure

- The leader to F-11 is about 415 px long. F-10 would be nearer, but only with a smaller type or a grid line through the name.
- Map #3 is paler and slanted, unlike the other two. The full size fits nowhere near.
- The leader of The Ephemere crosses the gorge, as on the game map, and passes about 7 px from the name of Map #1.
- The data now lists one-way drops along the long ledges. I added no red arrows, as nothing in this run asks for them.
''')
