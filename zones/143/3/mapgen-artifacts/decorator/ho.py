import json
p='out/handoff.json';h=json.load(open(p))
h=[x for x in h if x['id']!='north-cave']+[{"id":"north-cave","for":["cartographer"],"text":"The game map draws the way past the north passage as far as a round cave with a path to each side. The floorplan has only a straight strip there. E-02 asks for the way past as far as the game map draws it; the floor itself belongs to map 143/2.","applies_to":{"box":[1076,760,1160,829]}}]
json.dump(h,open(p,'w'),indent=1)
