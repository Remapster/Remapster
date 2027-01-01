import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='cave-outlines':
        e['text']+=" Since ticket-2026-12-31 all of them, wall-87 to wall-123, have data-unreached=\"1\" and are pale on purpose (F-03): no floor of walkable.geojson or reachable.geojson lies in the caves, and the game map gives them no floor colour. The walls of the walkways and tunnels keep full strength, also at I-11, where the brief calls a walkway out of reach: that is a way on the game map."
    if e['id']=='green-cave':
        e['text']+=" Its outline, wall-104 to wall-107, is pale like those of the other caves (ticket-2026-12-31 names H-11). If a remark or an editor makes this cave a pond, look at the strength of its outline again."
h.append({"id":"cave-falls","for":["editor","reviewer"],"applies_to":{"box":[965,1310,1055,1400]},
"text":"stops.geojson has nine short drops, 0.5 to 7 yalms wide, where its walker falls 32 to 40 yalms from a walkway: eight at the hub of the green cave, one in the hall at 1412,1301. They end on the flat black planes at -52 and -60, which the surveyor calls no floor (pit-planes), and no floor data lies there. I take them for small gaps between the unseen walls that line the walkways, and drew the caves as out of reach. Nobody has tried it in the game. If people can fall in at the hub, the outlines there need full strength (F-03)."})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
