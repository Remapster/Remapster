import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"K-12":"the light stage line passes the south-east pillar without closing the way; clean","L-12":"east rim as before; clean","K-13":"south rim meets the pillar wall as before; clean"})
d['summary']="Both findings are fixed. The corridor, the arena with its low stage and the exit to Ru'Aun Gardens read clearly, and nothing new came up."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"The outline is now the same light brown line as the ring and the kerbs, clearly weaker than the walls. The steps and the ways past the three pillars read as open, and reach reports no way closed by ink any more. Shape and place are unchanged."},
{"id":"F002","status":"fixed","why":"The third line now runs from wall to wall, from (753,780) to (851,709), just north of both piers and beside the other two."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
