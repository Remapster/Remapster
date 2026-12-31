import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has what the new remarks ask for: ten felled palms cross the rivers as narrow bridges, two at each of the five crossings, each with its crown at the far end. All ten join the landings without a gap or a line, and the way over them stays free. The palm in E-10 no longer touches the wall, and nothing new was found."
d['remarks']={"cartographer:palm-bridges":"followed","decorator:palm-crowns":"followed","reviewer:palm-bridges":"followed"}
d['new']=[]
d['changes']=[{"id":"F005","status":"fixed","why":"palm.south-west moved up; in the crop at zoom 8 all its fronds stand clear of wall-12, of the wall north of it and of the tunnel's dashes"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
