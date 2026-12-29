import json
S='exit.zone_line:'
T=[f'tower.{n}{p}' for n in('giwahb','ghuluf','eastern') for p in('','.lines')]+['tower.giwahb.pole','tower.ghuluf.pole']
R=[("F001","fixed","The arrow stands at x 1328, in line with the road, and points north. It starts at y 664, just beyond the end of the drawn floor, clear of the tip of wall-226. The name moved with it and stays on its right.",[S+'z1fm']),
("F004","fixed","The leader ends inside the dashed way at (1421, 1187) and comes from the sea in the east. The name now stands there, with Judenah Signal Tower's name below it, so the two leaders do not cross. It crosses the way's own dashed side and the coast.",[S+'z1f0','tower.judenah-name']),
("F005","fixed","The name is wrapped and in the type of a door, 26 px, the largest that fits: in the next larger type no spot clear of the ledges and the grid was found. It stands on the bare ground between the ledges and above the grid line y 1344. Each of the five tunnels has a leader with a dot in its dashed mouth. The one to (720, 1184) crosses the ledge wall-86, the others cross none. A label can have one leader only, so the other four are shapes in decor.svg. The entry is now of type door, as an exit has only one size; id and link are kept.",[S+'z1f4']+[f'leader.{k}{p}' for k in('z1fg','z1fe','z1fi','z1f6') for p in('','.dot')]),
("F009","fixed","The leader ends inside the dashed way at (680, 1550), crosses its dashed side and wall-40 once, and runs flat over the free ground to the name.",[S+'z1fq']),
("F010","fixed","The name stands on the bare high ground of Zfech Rise south of the tunnel, wrapped and in the type of a door, so that it leaves room for the mountains. Its short leader ends in the dashed way at (848, 866) and crosses wall-100 only. The mountains moved east for it, by about 50 px and 10 px. The type is now door; id and link are kept.",[S+'z1fa']),
("F011","fixed","The three watchtowers stand upright, seen from the front: a round top, a wide foot and an arch, with paper inside. The body is the same on all three. The pole with the crosspiece is on the two western ones only, as on the game map. They cover the cartographer's octagons, which is in the handoff.",T),
("F002","fixed","The name moved west, so the leader comes at a slant from the left and no longer touches wall-14. It crosses the coast and wall-264.",['tower.ghuluf-name']),
("F008","fixed","Each pond now has the outline of its hole in floor-1, so its edge lies on the border.",['pond.north','pond.east','pond.south','pond.southwest'])]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in R],open('out/replies.json','w'),indent=1)
nh=open('out/decor.svg').read().count('#rm-hill'); print(nh)
H=[h for h in json.load(open('out/handoff.json')) if h['id']=='judenah-place']
H+=[{"id":"tower-octagons","for":["cartographer","reviewer"],"text":"The watchtowers are now upright figures (F011). They cover the octagons wall-t65229 and wall-329 and the outline of floor-33, so the opening of the eastern one at door _1f0 no longer shows. The octagons are not needed for the figures and can be taken out. decor-check lists them for that reason.","applies_to":{"box":[1598,920,1634,962]}},
{"id":"aydeewa-names","for":["reviewer"],"text":"The labels exit.zone_line:z1f4 and exit.zone_line:z1fa have the type door, not exit, because an exit has one size only and that does not fit between the ledges. They keep their id and link. Four more leaders of z1f4 are drawn in decor.svg as leader.z1fg, leader.z1fe, leader.z1fi and leader.z1f6, since a label can have one.","applies_to":{"box":[600,850,940,1430]}},
{"id":"hills","for":["reviewer"],"text":f"{nh} hills follow the groups on the game map, moved a little to keep clear of walls and names; those without room are left out. Some stand on floor: the high ground that the game map draws as hills is floor in the data.","applies_to":{"box":[340,500,1560,1860]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write(f'''# Wajaom Woodlands (51/0), decorator, round r1

All eight findings are answered in `replies.json`, each as fixed.

## Changed
- **Coast**: the water follows the cartographer's new coast.
- **Bhaflau Thickets** (F001): the arrow stands in line with the road.
- **Tunnels** (F004, F005, F009, F010): every leader I moved ends inside the dashed way of its tunnel. The shared Aydeewa Subterrane name now has a leader to each of its five tunnels.
- **Watchtowers** (F011): upright, as on the game map. The two western ones have a pole.
- **Ghuluf Watchtower** (F002): its leader comes from the left, clear of the ledge.
- **Ponds** (F008): drawn out to the edge of the floor.
- **To make room**: the names of Judenah Signal Tower, Hazklah Islet and two more Aydeewa Subterrane exits moved, and so did the mountains of Zfech Rise and some hills. {nh} hills are left of 108.

## Unsure of
- Two Aydeewa Subterrane names are small and pale (26 px, the type of a door). Nothing larger fits between the ledges.
- The towers cover the cartographer's octagons, and with them the opening of the eastern one.
- As before: Judenah Signal Tower stands about 70 px west of the game map's figure, some hills stand on floor, and no stairs or one-way arrows are drawn, as I did not search the whole height map for them.
''')
