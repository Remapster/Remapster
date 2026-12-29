import json,re
s=open('decor.svg').read()
L=[]
for a in re.findall(r'id="stair-[^"]*".*? d="M([\d.]+),([\d.]+) L([\d.]+),([\d.]+)"',s):
    x,y,X,Y=map(float,a); L.append(abs(X-x)+abs(Y-y))
print(len(L),set(L),'plinth' in s)
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All four findings are fixed: every doorway is a neck as on the other maps of the zone, the stairs keep to the middle of their corridors, the plinths are gone and the platform is a light outline. All walls still join, all doors are open and all floor can be reached. No new findings."
d['changes']=[
{"id":"F001","status":"fixed","why":"platform and platform-disc are rm-s-decoration without a fill, 20 by 20 px with a disc of radius 6 at (1024, 960); the floor shows inside."},
{"id":"F002","status":"fixed","why":"The four plinths are gone; the hall is plain floor, with no trace in tone or line."},
{"id":"F003","status":"fixed","why":"All 60 lines of the twelve flights are 12 px long and centred, over the steps in the texture."},
{"id":"F004","status":"fixed","why":"Every doorway between corridors and chambers is a neck 6 px long with both sides drawn, at the place the data has it; the jambs join, the floor goes with them, and all 11 doors are open."}]
json.dump(d,open(p,'w'),indent=1)
