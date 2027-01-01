import json
p='out/handoff.json'; h=json.load(open(p))
b={e['id']:e for e in h}
b['no-exits']['text']="No way leads out through a wall, so the outline is closed all round. The brief's exits are points inside the halls: a teleporter in each side hall, at (962, 1068) and (1092, 1068), to Alzadaal Undersea Ruins, and the place in the north hall, (1030, 1003), where people arrive from map 76/4. The halls, the corridors and the platform are one connected floor."
b['south-floor']['text']="Remark terrace-unreached: the terrace round the pit lies about 4.5 yalms under the platform and nobody gets down to it or up from it. It is a part nobody can reach (F-03): its outer walls, wall-3, wall-4 and wall-1, are marked data-unreached and come out at half opacity, and its floor stays. The ledge at y 1180, the round rim, the pit and the jetty keep full strength on purpose. The ledge needs no red arrow, as nobody drops down there; stops.geojson has an unseen wall along it that stops people both ways. The game map draws no line there."
b['ring-and-pit']['text']+=" The unseen wall of stops.geojson runs round the jetty too, so nobody can fall in."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
