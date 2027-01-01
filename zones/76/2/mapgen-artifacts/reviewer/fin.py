import json
p='out/review-delta.json'
d=json.load(open(p))
d["coverage"].update({
"I-10":"South-east hall with full-strength walls and ledge-2 along its south edge. wall-20 starts at (1100,1340) and (1204,1340), pale below the hall's wall but for the tiny dark stub raised for compose.",
"I-11":"wall-20 is pale all the way round and ledge-2 keeps full strength, as ticket-2026-12-31 asks; the floor stays, the drop has its shadow, no red arrow.",
"J-10":"Stairs, bend and the two doorways into the south-east hall are open; the mirror of F-10."})
d["coverage"]["G-10"]="South-west hall with full-strength walls and ledge-1 along its south edge. wall-16 starts at (844,1340) and (948,1340), pale below the hall's wall but for the tiny dark stub raised for compose."
d["remarks"]={"cartographer:ticket-2026-12-31":"followed"}
d["summary"]="The outer walls of the two round south ends, wall-16 and wall-20, are now pale, and the ledges, the hall walls and the floor are as before, as ticket-2026-12-31 asks. Halls, rooms, doorways, stairs and the five platforms match the game map and the data. One blemish for compose: a tiny dark stub at each of the four joints where a pale wall meets the hall."
d["new"]=[{"role":"compose","cell":"G-10","box":[842,1338,846,1344],"ids":["wall-13","wall-15","wall-17","wall-19"],"severity":"low","category":"design",
"title":"A dark stub where each pale wall meets the hall",
"text":"At (844,1340), (948,1340), (1100,1340) and (1204,1340) the first 2 px of the pale walls wall-16 and wall-20 below the hall's wall are at full strength, 3 px wide, so the pale line begins with a dark nub (crop 832,1328 to 860,1380 at zoom 16). It comes from the joint caps in map.svg: the second path of wall-13, wall-15, wall-17 and wall-19 has a piece from y 1340 to 1343.2, which runs down along the pale wall. drawing.svg is right, so the cartographer has nothing to change. Right: where a full-strength wall meets a pale one, its cap does not run along the pale one, which is at half opacity from the hall's wall on (F-03). Also in: I-10."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
