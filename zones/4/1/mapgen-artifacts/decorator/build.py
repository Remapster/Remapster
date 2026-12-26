import re,json,sys
sys.path[:]=[p for p in sys.path if p]
D=open('drawing.svg').read()
W={i:[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)] for i,d in re.findall(r'<path id="((?:wall|ledge)-[^"]+)"[^>]* d="([^"]+)"',D)}
F=[]
for i,d in re.findall(r'<path id="(floor-[^"]+)"[^>]* d="([^"]+)"',D):
    F.append([[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',s)] for s in d.split('M') if s.strip()])
def inp(p,rs):
    c=False
    for r in rs:
        for a,b in zip(r,r[1:]+r[:1]):
            if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
def segd(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1];L=vx*vx+vy*vy
    t=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/L)) if L else 0
    return ((p[0]-a[0]-t*vx)**2+(p[1]-a[1]-t*vy)**2)**.5
segs=[(a,b) for w in W.values() for a,b in zip(w,w[1:])]+[(W['wall-14'][-1],W['wall-14'][0])]
# the sea: along the coast lines, then out to the edge of the map
coast=W['wall-13'][::-1]+[(1122,877),(1113,876),(1107,869),(1107,874),(1103,879),(1098,882),(1079,885),(1073,887),(1054,887),(1042,883),(1038,877),(1024,877)]+W['wall-10']+[(915,988),(915,1015),(908,1017)]+W['wall-11']+W['ledge-tb6393'][1:9]+W['ledge-tdc904']+[(912,1338),(916,1345)]+W['wall-12']
out=[(1080,1500),(1110,1640),(1160,1820),(1220,2048),(2048,2048),(2048,600),(1860,700),(1700,790),(1560,850),(1400,872),(1320,890)]
P=lambda ps:'M'+' L'.join('%d,%d'%p for p in ps)+' Z'
sea='<path id="water-sea" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="%s %s"/>'%(P(coast+out),P(W['wall-14']))
sea_rings=[coast+out,W['wall-14']]
def clear(x,y,w,h,ax,ay,s,placed,land,m):
    x0,y0=x-ax*s,y-ay*s; n=8
    for i in range(n+1):
        for j in range(n+1):
            # stencils taper upward: test a triangle
            fy=j/n; 
            if abs(i/n-.5)>.15+.35*fy: continue
            p=(x0+w*s*i/n,y0+h*s*fy)
            if any(inp(p,f) for f in F): return False
            if inp(p,sea_rings)==land: return False
            if min(segd(p,a,b) for a,b in segs)<m: return False
    return all(abs(x-u)>=.8*w*s*.95 or abs(y-v)>=.62*h for u,v in placed)
st=json.load(open('style/stencils.json'))
def place(name,want,land,m=3,r=26,fs=0):
    w,h=st[name]['size_px'];ax,ay=st[name]['anchor_px'];done=[];o=[]
    for k,(x,y) in enumerate(want):
        s=[1,.92,1.06,.95,1.08,.9][k%6] if not fs else fs
        for q in sorted(((dx,dy) for dx in range(-r,r+1,2) for dy in range(-r,r+1,2)),key=lambda q:q[0]**2+q[1]**2):
            if clear(x+q[0],y+q[1],w,h,ax,ay,s,done,land,m):
                X,Y=x+q[0],y+q[1];done.append((X,Y))
                t=' transform="translate(%d 0) scale(-1 1)"'%(2*X) if k%3==1 else ''
                o.append((Y,'<use id="%s-%d" href="#rm-%s" data-layer="decorations" x="%.1f" y="%.1f" width="%.1f" height="%.1f"%s/>'%(name,k+1,name,X-ax*s,Y-ay*s,w*s,h*s,t)));break
        else: print('no room',name,x,y)
    return '\n'.join(t for _,t in sorted(o))
hills=[(945,812),(993,842),(970,876),(895,870),(905,922),(840,928),(820,946),(838,965),(875,983),(800,1013),(776,1036),(805,1062),(840,1118),(885,1118),(933,1133),(975,1120),(880,1168),(950,1183),(905,1090),(910,1185),(885,1253),(868,1270),(905,1292),(890,1310),(803,868)]
hl=place('hill',hills[:-1],True)+'\n'+place('hill',[(0,0)]*0+[(802,880)],True,1.5,10,.9).replace('hill-1','hill-25')
rk=place('rock',[(987,1242),(962,1280),(984,1352)],False,4,20)
ship='<path id="ferry" data-layer="landmarks" class="rm-f-paper rm-s-building" d="%s"/>'%sys.argv[1] if len(sys.argv)>1 else ''
B=open('decor.svg').read()
def fill(g,t):
    global B
    B=re.sub(r'(<g id="%s"[^>]*>\n)(</g>)'%g,lambda m:m[1]+t+'\n'+m[2],B)
fill('headlands',sea+'\n'+hl);fill('south-beach',rk)
if ship: fill('sunset-docks',ship)
open('out/decor.svg','w').write(B)
