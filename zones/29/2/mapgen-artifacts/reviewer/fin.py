import json,collections
s=json.load(open('stops.geojson'))
print(collections.Counter((f['properties'].get('kind'),f['properties'].get('top'),f['properties'].get('beyond')) for f in s['features']))
for f in s['features'][:3]: print(f['properties'])
f=json.load(open('features.geojson')); print(json.dumps(f)[:1500])
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is sound: 16 closed islands on their true rims, joined by the jump lines, with both exits named. The hills of the central land now stand apart with open ways between them, and the south-eastern lines run out as asked. Only one question for the editors is new: no jump leads to the island at D-6."
d['remarks']={
 "cartographer:central-land-hills-apart":"followed: wall-30, wall-31 and wall-32 are closed pale outlines, the three ways between them and wall-22 are open at 11 to 13 px, both gullies run in to 1208,1235 and 1386,1267, and no floor was added",
 "cartographer:southeast-lines-run-out":"followed: wall-17 tapers out at 1604,1358 and wall-22 at 1554,1342, and nothing is left of the lines beyond"}
d['new']=[{"role":"data","cell":"D-6/c3","box":[494,750,565,822],"ids":["floor-4","wall-4"],"severity":"medium","category":"missing",
 "title":"no jump leads to the island at D-6",
 "text":"The jump lines join 15 of the 16 islands to each other or to the central land; the one at 529,784 (island-7) has none, so a player cannot see how to get there or whether anybody can. The jumps on the map carry the names 2a to 2p, and only 2d is not used, which may be this island. The game map draws it like the others. Please check zones/29/jumps.json: if a jump leads here, it is missing there. If only a battlefield uses the island, no line is right (E-13) and this can be withdrawn. If nobody gets there at all, an editor decides whether its lines go paler (F-03). The handoff island-without-jump asks the same."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
