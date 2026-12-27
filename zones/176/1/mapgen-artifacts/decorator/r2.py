import json
json.dump([
 {"id":"F003","reply":"fixed","text":"One rm-one-way now crosses ledge-t1027a at (1660, 1312), tail on the upper floor, head on the floor of the ring. It points due west along the ring, not square to the ledge: straight across there are only about 35 px to the ring's inner wall, and the head reaches 60 px past the edge. The raised walkway of the south chamber has the same kind of drop, about 8 yalm, and no arrow; see drops-without-arrow in the handoff.","changed":["drop.map2-ledge"]},
 {"id":"F004","reply":"fixed","text":"The five mounds are drawn as circles of radius 6, rm-f-paper with rm-s-decoration, each at its place in the texture. I added a sixth of the same size and look in the west caves, at (755, 799), so that this map treats all of them alike. Smaller mossy discs, about 3.5 px in radius, such as at (744, 830) and (1315, 717), are left out.","changed":["mound-1","mound-2","mound-3","mound-4","mound-5","mound-6"]}
],open('out/replies.json','w'),indent=1)
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='drops-without-arrow':
        e['for']=['reviewer']
        e['text']="The raised walkway of the south chamber stands about 8 yalm above the floor on both sides and has no one-way arrow. The drop beside the ways to map 176/2 has one now (F003). The files here do not show whether people can jump down from the walkway. If it counts as the same kind of drop, it needs arrows too: please decide."
        e['applies_to']={"box":[1220,1448,1340,1690]}
h.append({"id":"sixth-mound","for":["reviewer"],"text":"mound-6 in the west caves is not in F004. The texture shows the same mossy mound there, in the same size, so it is drawn like the other five.","applies_to":{"feature":"mound-6"}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace('rounds r0 and r1','rounds r0 to r2').replace('There were no remarks and no findings to answer.\n','''There were no remarks. Round r2 brought two findings.

## Round r2

- **F003, fixed**: a red one-way arrow at the drop beside the ways to map 176/2. It points west along the ring, as there is no room for its head straight across.
- **F004, fixed**: the five mossy mounds, drawn as on map 176/4. I added a sixth of the same size in the west caves, at (755, 799).
- The floorplan gained the ledge along the planks' east edge. The plank steps end at it and stay as they are.
''',1)
a=s.index('- **Drops**');b=s.index('\n',a)
s=s[:a]+"- **Drops**: whether the raised walkway of the south chamber needs one-way arrows too. It stands about 8 yalm above the floor, but nothing here shows whether people can jump down."+s[b:]
s=s.replace('Hanging roots, fences, skulls and broken boards','Hanging roots, fences, skulls, broken boards and the smaller mossy discs')
open(p,'w').write(s)
