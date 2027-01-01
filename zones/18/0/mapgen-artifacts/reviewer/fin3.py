import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The round platform in J-10 now has the name Hall of Transference, small and pale beside it, as the ticket asks. The five grid signs of F009 stand clear of the floor and the edge line runs on unbroken. Ways, doors and pits read clearly, and there is no new finding."
d['remarks']={"decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[{"id":"F009","status":"fixed","why":"Measured again from decor.svg against floor-L0: grid-edge-16, -18, -19 and -37 stand 0.3 to 1 px outside the middle of the edge line and -26 ends on it; none lies on floor. In the pictures of E-11, L-9, J-9, I-8 and L-10 the line runs on unbroken."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
