import json
p='out/review-delta.json'; d=json.load(open(p)); c=d['coverage']
door=" The door report calls {} walled, as its box reaches into the rocks; the gap itself is open."
c['J-6']+=door.format('_jjc'); c['H-7']+=door.format('_jj5'); c['H-9']+=door.format('_1jo'); c['F-9']+=door.format('_jj3')
c['E-9']+="; raised, since the like way at the north cave has solid sides. Door _1jh: the walls end at its sides, the way is open"
c['G-9']+=". The drop of stops.geojson at (926,1100) is a steep lump about 14 px long with smooth ground north and south of it: no line needed"
c['G-10']+=". The drops listed at (866,1240) are a ground sheet buried under the beach; the surface is smooth in 3D"
c['F-10']+=". The rock at the gangway is climbed by the ramp from the north, so its gap there is right. The drop at (744,1338) is the side of the stern planks"
d['summary']="The ticket is carried out: the wreck's last step has no ledge and no stairs, and ledge-3 is the one line across the ship. The straight edge of the sea in the east is gone too, and every way is open. One low finding is new: the sides of the west way out are dashed while those of the like way in the north are solid."
d['remarks']={"cartographer:ticket-2026-12-31":"followed: ledge-4 and ledge-5 are gone from drawing.svg and map.svg, ledge-3 stays as the one line across",
"decorator:ticket-2026-12-31":"followed: stair.wreck-10 and stair.wreck-11 are gone from decor.svg and map.svg, the nine stair lines farther forward stay"}
d['new']=[{"role":"cartographer","cell":"E-9/b4","box":[596,1174,636,1196],"ids":["floor-10"],"severity":"low","category":"design",
"title":"The west way to 55/6 has dashed sides, the like way to 55/10 solid ones",
"text":"floor-10 has data-covered=\"yes\", so the sides of the way past the west cave are dashed from x 634 on. floor-11, the way past the north cave in G-7, has \"no\" and solid sides. The 3D view of the whole zone shows the same thing at both: a cave passage in bare rock, closed by the same kind of rock (doors _1jh and _1jn), with no built gate, building or upper floor over it. E-02 wants the sides in a cave solid, as rock lies over everything there, and Z-01 one style for one kind of thing. Right: data-covered=\"no\" on floor-10, as on floor-11. If you take the rock of _1jh for a gate under E-02, say so and why _1jn is none."}]
d['changes']=[{"id":"F003","status":"fixed","why":"coast.east now goes on from (1359,926) round the knoll to (1384,1008) and water.sea ends at it. At zoom 8 no bare straight edge is left, and where the line ends the colour has nearly faded out. The added line is a shore of the zone's geometry (S-04), so it may stay though the game map does not print it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0 of 55/7, Ilrusi Atoll, for the ticket of 2026-12-31

All 21 cells were looked at. The ticket is carried out: ledge-4, ledge-5, stair.wreck-10 and stair.wreck-11 are gone, and ledge-3 is the one line across the wreck. F003 is fixed. One new finding, low: the way to 55/6 in E-9 has dashed sides, the like way to 55/10 in G-7 solid ones.

## Routes

- West way (55/6) to the wreck's stern (55/5, 55/0): E-9, F-9, F-10, over the gangway rock and the gangway. Open. The rock is climbed from the north, where its ledges leave a gap; the 3D view shows the ramp. Raised: the dashed sides of the west way.
- Wreck from bow to stern: F-10, F-11. The stairs show the two deck steps, ledge-3 the drop beside the aft ones; nothing crosses the stern step.
- South-west beach to the islet and the way south to 55/8: F-10, G-10. Open.
- South-west beach to the inner sea, the islet and the long beach: F-9, F-8, G-8, G-9, H-9. Open, between the rocks and over both plank bridges.
- North cave (55/10) to the inner sea: G-7, G-8. Open.
- Long beach to its islet: H-8. Open; the islet is a dead end in the sea.
- Long beach to the north shore, the islets and the way south to 55/8: H-9, H-8, H-7, I-7, I-8. Open.
- Islets to the north-east beach, the side cave and the east mouth (55/8): I-8, J-7, J-6, K-6, K-5, K-7. Open; the side cave is a dead end, closed as on the game map.

## Unsure of

- E-02 has the sides dashed under a gate. I take the rock that closes the west and the north way for no gate. I did not see how the zone's other maps draw such ways; whichever is chosen, both should be alike.
- A third rock stands in the east mouth to 55/8 in the whole zone's geometry. It is taken for door _1jr and the way is open. No picture proves that the rock ever opens.
- The fore deck's front on the wreck, about (792,1306), drops 3 yalms and has stairs but no line beside them. The ticket wants ledge-3 as the one line across, so I did not raise it.
- The 10 places where reach finds no floor are sea floor at height -0.9, or lie under the north rock of the east mouth.
''')
