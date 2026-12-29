import json
p='out/handoff.json'; h=json.load(open(p))
old="Inside the map the game map draws only the walls and the cracks in the arena rim, which are in the floorplan, and prints"
new="Inside the map the game map draws only the walls and the cracks in the arena rim. The floorplan has both, the cracks as four pits, which compose fills. The game map prints"
assert old in h[0]["text"]
h[0]["text"]=h[0]["text"].replace(old,new).replace("prints no name but","prints no name but")
h[0]["applies_to"]["box"]=[780,720,1210,1210]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
