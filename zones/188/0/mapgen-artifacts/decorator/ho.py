import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('hall-steps','pits-clear')]
h+=[{"id":"hall-steps","for":["reviewer"],"applies_to":{"box":[1011,826,1037,870]},"text":"The nine stair lines in the middle of the hall came with the change on master and hold here too: the height map climbs from the hall floor at -2 to the gallery at 5 yalm between y 870 and 826, and the texture shows the treads (F-08)."},
{"id":"pits-clear","for":["reviewer"],"applies_to":{"box":[950,1066,1101,1238]},"text":"The five openings round the Quadrangle are brown here by the remark quadrangle-pits-brown, unlike in 243/0. No decor or label lies on the brown; the stairs and the planter only stand beside it."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
