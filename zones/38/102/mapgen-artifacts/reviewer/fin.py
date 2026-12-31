import json
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="One closed platform with two ruins, a lone wall and a few clumps of scrub, all where the height and texture maps have them. The rim follows the ground and reads as the end of the way. One open question for the editors: which spot is the way to Al'Taieu."
d["remarks"]={"decorator:wood-round-the-arena":"followed: the data shows no wood, so none is drawn. The 3D views to the north and at the ends of both arms show only a ragged edge with hanging grass and roots, and open air behind it."}
d["new"]=[{"role":"data","cell":"F-9/a2","box":[655,1080,890,1300],"ids":["teleport.altaieu"],"severity":"low","category":"correctness",
"title":"Two spots are given for the way to Al'Taieu",
"text":"The brief's table of exits puts the way to Al'Taieu at (824, 1140), in the middle of the west ruin, set by hand and not exact. The marker promyvion_exit, which features.geojson gives zone 33 (Al'Taieu), is at (752, 1288) in F-10/b3, about 165 px away on open ground. The name stands beside the ruin, which fits the table. Nothing in the data here settles which spot is right. Please say which one it is. If it is the ruin, the map is right as it is and the marker should move; if it is the marker, the exit's position should be corrected, and the name then belongs beside (752, 1288). Also in: F-10."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
