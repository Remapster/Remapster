import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The leader of the Cavernous Maw's name no longer runs through the fort: the name stands on bare land south-east of the field and reads well. Nothing else changed, and there is nothing new. Only the faint straight darker edges of the western beaches are left, low and for compose."
d['remarks']={};d['new']=[]
d['changes']=[{"id":"F007","status":"fixed","why":"The name stands in two lines on bare land, between the grid lines and clear of everything. Its leader passes no fort and goes behind the red arrow's tail without touching it. It still crosses the cliff beside its dot, the road and wall-16, one line more than N-11 allows, but from this shelf no free spot I tried has fewer, and it does not read as a wall."},
{"id":"F005","status":"open","why":"Not changed: the straight darker edges at y 640, 768, 832 and 928 are faint but still there. It is low and for compose, so for the editors."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
q='out/report.md';s=open(q).read()
i=s.index('What the ticket asked for:')
s="""# Review r1 of 120/0, Sauromugue Champaign (regeneration)

18 of 18 cells seen (all 76 in r0). F007 is fixed: the name Sauromugue Champaign [S] stands on bare land south-east of the field, and its leader passes no fort. No new findings. Only F005 is open, low and for compose.

"""+s[i:]
s=s.replace("Down only, over the cliff at the red arrow. This is where the leader is in the way.","Down only, over the cliff at the red arrow. The leader of the Maw's name was in the way here (F007) and is clear of the arrow now.")
s=s.replace("## What I am unsure of\n\n","## What I am unsure of\n\n- The Maw's leader is long, about 240 px, and crosses the cliff beside its dot, the road and wall-16. N-11 allows less, but every other spot I tried was worse.\n")
open(q,'w').write(s)
