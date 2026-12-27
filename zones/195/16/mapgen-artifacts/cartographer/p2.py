s=open('scratch/draw.py').read()
s=s.replace("# keep the id of","""# ledges: the same cave shapes come back turned or mirrored, so one line each, placed by the measured drops
step=[(797,1165),(802,1168),(807,1168),(812,1173),(816,1183),(820,1189)]
shelf=[(1384,1103),(1379,1107),(1377,1112),(1380,1117),(1385,1119),(1388,1124)]
led=[('southwest',step)]+[('main',[f(*p) for p in step]) for f in (lambda x,y:(2112-x,y-320),lambda x,y:(2624-y,1728-x),lambda x,y:(y+64,x+448),lambda x,y:(2240-x,y+320))]
steps_n=len(led)
rel=[(x-1376,y-1120) for x,y in shelf]
for a,cx,cy,f in (('northwest',608,736,lambda u,v:(u,-v)),('northwest',608,800,lambda u,v:(v,u)),('west',160,1056,lambda u,v:(-u,-v)),
  ('main',1312,1248,lambda u,v:(u,v)),('main',1376,992,lambda u,v:(-u,-v)),('main',1376,1120,lambda u,v:(u,v)),('main',1632,928,lambda u,v:(u,-v))):
    led.append((a,[(cx+f(u,v)[0],cy+f(u,v)[1]) for u,v in rel]))
def onwall(p):
    q=min((LineString(w) for _,c,w in walls),key=lambda l:l.distance(Point(p)))
    r=q.interpolate(q.project(Point(p))); print('ledge end',p,'to wall',rnd((r.x,r.y)),round(r.distance(Point(p)),1)); return rnd((r.x,r.y))
led=[(a,[onwall(l[0])]+l[1:-1]+[onwall(l[-1]) if i<steps_n else l[-1]]) for i,(a,l) in enumerate(led)]
# keep the id of""")
s=s.replace("    for x,w in hid:","""    for i,(x,w) in enumerate(led):
        if x==a: out+=f'<path id="ledge-{i+1}" class="rm-s-wall" data-layer="walls" d="{path(w)}"/>\\n'
    for x,w in hid:""")
open('scratch/draw.py','w').write(s)
