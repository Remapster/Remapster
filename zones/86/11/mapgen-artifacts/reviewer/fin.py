import json
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="The six red arrows are gone, as the remark asks, and the six ledges under them stand whole from wall to wall. All 30 stair lines now end inside the walls. The rest of the map is as it was: ten ways to other maps and thirteen doors open, walls joined, both green ponds in place. Nothing new found."
d["remarks"]={"decorator:no-drop-arrows":"followed"}
d["changes"]=[{"id":"F002","status":"fixed","why":"Measured on map.svg: both ends of all 30 stair lines lie under the ink of the wall, and in the pictures of I-6, J-6, I-7, I-10 and J-10 none comes out behind it."}]
json.dump(d,open(p,'w'),indent=1)
