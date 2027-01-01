import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='sunken-hall-ledge':
        e['text']="The line along x 964 and round the half circle is a ledge, not a wall: the west hall, the low terrace, lies 4.5 yalms under the entrance hall. The game map does not draw it. Nobody gets down there: an unseen wall stands on the edge (stops.geojson), and it was tried in the game (ticket-2026-12-31). So the ledge keeps its full line and gets no red arrow. The cut-off floor that reach reports is meant."
    if e['id']=='west-hall-columns':
        e['text']="The two small closed outlines at (954, 996) and (954, 1052) are thick round columns standing on the low terrace (F003). They are no holes: nothing drops there. They keep full lines, as ticket-2026-12-31 makes only the outer walls pale. The piers of the west arches and the columns standing half in the walls are left out on purpose."
i=[e['id'] for e in d].index('sunken-hall-ledge')
d.insert(i+1,{"id":"terrace-pale","for":["decorator","reviewer"],"text":"The outer wall of the low terrace, wall-tde800, is pale on purpose (data-unreached, F-03, Z-01): nobody can reach the terrace (ticket-2026-12-31). Its floor, the ledge and the walls of the entrance hall stay as they were.","applies_to":{"box":[900,956,968,1092]}})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
