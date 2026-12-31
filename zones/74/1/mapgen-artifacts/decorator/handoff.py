import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='no-names':
        e['text']="labels.json is empty on purpose. The game map prints no name inside the map, only its title. The brief's exit table, set by hand, lists Alzadaal Undersea Ruins (72) at (965, 816), the marker assault_seal in the closed north end of the north corridor. It has no name here: it has no exit id, mg placed no label for it, and I take it for the starting point, which has none (N-02). If it is a teleport out to that zone, N-02 wants the zone's name beside it, small. The four teleporters lead to 74/2, inside the zone, and have none. The area names in the drawing (Northwest Halls and so on) are only group names."
    if e['id']=='teleporters-added':
        e['text']="The four teleporters at (832, 960), (1088, 960), (832, 1216) and (1088, 1216) are drawn though the game map leaves them out. Each is the stencil teleporter-aht-urhgan at 20 by 20 px, below its own 24, as the remark platform-stencil asks. This replaces the square, disc and posts of F002. The blue round is no water."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
