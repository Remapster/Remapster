import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='sunken-east':
        e['text']=("The hall's east part is a low terrace 5 yalms below the hall that nobody can reach: an unseen wall stands along its edge, both ways (tried in the game, 2026-12-27; stops.geojson has it too). By ticket-2026-12-31 its outer wall, wall-t36b5b, has data-unreached=\"1\" and is pale on purpose, as on the zone's other maps. The ledge at x 1084 and round the platform with the basin, the hall's walls and the floor keep full strength, and no red arrow belongs here. The game map leaves the drop out.")
    if e['id']=='pillars':
        e['text']+=" They keep full strength though they stand on the pale terrace: ticket-2026-12-31 lightens its outer walls only."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
