import re,math
C_sq=[(1052,512),(924,640),(1052,640),(1180,640),(924,768),(1180,768),(1308,768),(1052,896),(1180,896),(1436,896),(1052,1024),(1052,1152),(1180,1152),(1436,1152),(924,1280),(1180,1280),(1308,1280),(924,1408),(1052,1408),(1180,1408),(1052,1536)]
P={}
def rect(a,b,c,d): return [(a,b),(c,b),(c,d),(a,d)]
for x,y in C_sq: P[x,y]=('room',rect(x-58,y-58,x+58,y+58))
for x,y in[(1052,768),(1436,1024),(1052,1280)]: P[x,y]=('corridor',rect(x-25,y-59,x+25,y+59))
for x,y in[(1308,896),(1308,1152)]: P[x,y]=('corridor',rect(x-59,y-25,x+59,y+25))
def ell(x,y,sx,sy): # arms towards sx (east/west) and sy
    p=[(x-26*sx,y-26*sy),(x+59*sx,y-26*sy),(x+59*sx,y+24*sy),(x+24*sx,y+24*sy),(x+24*sx,y+59*sy),(x-26*sx,y+59*sy)]
    return p if sx*sy>0 else p[::-1]
for x,y,sx,sy in[(924,512,1,1),(924,1152,1,1),(1308,640,-1,1),(1436,768,-1,1),(924,896,1,-1),(924,1536,1,-1),(1436,1280,-1,-1),(1308,1408,-1,-1)]: P[x,y]=('corner',ell(x,y,sx,sy))
SHUT={(1372,896),(1372,1152),(1052,832),(1052,1472),(1308,704),(1308,1344)}
NODOOR={((924,768),(1052,768)),((1052,768),(1180,768)),((1308,768),(1308,896)),((1308,1152),(1308,1280)),((924,1280),(1052,1280)),((1052,1280),(1180,1280))}
bb=lambda p:(min(a for a,_ in p),min(b for _,b in p),max(a for a,_ in p),max(b for _,b in p))
doors={k:[] for k in P}; ext={k:[] for k in P}; bars={k:[] for k in P}
for k in P:
  for dx,dy in((1,0),(0,1)):
    n=(k[0]+128*dx,k[1]+128*dy)
    if n not in P or (k,n) in NODOOR: continue
    a=bb(P[k][1]);b=bb(P[n][1]); m=(k[0]+64*dx,k[1]+64*dy)
    if dx: f,t=(a[2],k[1]),(b[0],k[1])
    else: f,t=(k[0],a[3]),(k[0],b[1])
    doors[k].append((f,t)); doors[n].append((t,None))
    ext[k].append((f,t))
    if m in SHUT: bars[k].append((m,dx))
for y in(768,1280): doors[924,y].append(((866,y),None))
def walls(poly,ds):
    out=[];cur=[poly[0]]
    n=len(poly)
    for i in range(n):
        a,b=poly[i],poly[(i+1)%n]
        L=math.dist(a,b);u=((b[0]-a[0])//L,(b[1]-a[1])//L)
        on=[]
        for f,t in ds:
            s=(f[0]-a[0])*u[0]+(f[1]-a[1])*u[1]; o=(f[0]-a[0])*u[1]-(f[1]-a[1])*u[0]
            if o==0 and 0<s<L: on.append((s,f,t))
        for s,f,t in sorted(on):
            p=(f[0]-6*u[0],f[1]-6*u[1]);q=(f[0]+6*u[0],f[1]+6*u[1])
            cur.append(p)
            if t:
                d=(t[0]-f[0],t[1]-f[1]); cur.append((p[0]+d[0],p[1]+d[1]))
            out.append(cur)
            cur=[(q[0]+d[0],q[1]+d[1]),q] if t else [q]
        cur.append(b)
    if out: out[0]=cur+out[0][1:]
    else: out=[cur]
    return out
def d(p,close=False): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if close else '')
# traced ids to keep
T=[]
for m in re.finditer(r'id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read()):
    T.append((m[1],[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m[2])]))
def samp(p):
    o=[]
    for a,b in zip(p,p[1:]):
        n=max(1,int(math.dist(a,b)/4)); o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n+1)]
    return o
TS=[(i,samp(p)) for i,p in T]; used=set(); cnt=[0]
def ident(p,ledge=False):
    s=samp(p);best=(0,None)
    for i,t in TS:
        if i in used: continue
        c=sum(1 for q in t if min(abs(q[0]-r[0])+abs(q[1]-r[1]) for r in s)<7) if any(abs(t[0][0]-r[0])<130 and abs(t[0][1]-r[1])<130 for r in s) else 0
        if c>best[0] and c>.6*len(t): best=(c,i)
    if best[1]: used.add(best[1]); return best[1].replace('wall-','ledge-') if ledge else best[1]
    cnt[0]+=1; return ('ledge-%d' if ledge else 'wall-%d')%cnt[0]
G=[]
def wall(p,extra='',ledge=False,path=None):
    return '<path id="%s" class="rm-s-wall_built" data-layer="walls"%s d="%s"/>'%(ident(p,ledge),extra,path or d(p))
fl=[0]
def floor(s):
    fl[0]+=1; return '<path id="floor-%d" class="rm-f-floor_built" data-layer="floor-L0" d="%s"/>'%(fl[0],s)
for y,nm in((768,'north'),(1280,'south')):
    q=lambda *v:[(a,b+y-768) for a,b in v]
    arcp=[(655-38*math.sin(math.radians(a)),768+38*math.cos(math.radians(a))) for a in range(0,181,15)]
    arcp=[(a,b+y-768) for a,b in arcp]
    A='M%d,%d L%d,%d A38,38 0 0 1 %d,%d L%d,%d'%(676,y+38,655,y+38,655,y-38,676,y-38)
    hall='%s L676,%d L793,%d L793,%d L854,%d L854,%d L867,%d L867,%d L854,%d L854,%d L793,%d L793,%d L676,%d Z'%(A,y-125,y-125,y-24,y-24,y-6,y-6,y+6,y+6,y+24,y+24,y+125,y+125)
    terr='%s L676,%d L626,%d L605,%d A181,181 0 0 0 605,%d L626,%d L676,%d Z'%(A,y-106,y-106,y-127,y+127,y+106,y+106)
    for py in(y-56,y+56):
        o=[(653,-6),(650,-3),(650,3),(653,6),(659,6),(662,3),(662,-3),(659,-6)]
        terr+=' '+d([(a,b+py) for a,b in o],True)
    g=[floor(terr).replace(' d=',' fill-rule="evenodd" d='),floor(hall)]
    g.append(wall(q((676,643),(793,643),(793,744),(854,744),(854,762),(866,762))))
    g.append(wall(q((866,774),(854,774),(854,792),(793,792),(793,893),(676,893))))
    led=q((676,893),(676,806))+arcp+q((676,730),(676,643))
    g.append(wall(led,'',True,'M676,%d L676,%d L655,%d A38,38 0 0 1 655,%d L676,%d L676,%d'%(y+125,y+38,y+38,y-38,y-38,y-125)))
    U=' data-unreached="1"'
    g.append(wall(q((676,662),(626,662),(605,641)),U)); g.append(wall(q((676,874),(626,874),(605,895)),U))
    rim=[(734-181*math.cos(math.radians(a)),y+181*math.sin(math.radians(a))) for a in range(-44,45,4)]
    g.append('<path id="wall-%d" class="rm-s-wall_built" data-layer="walls"%s d="M605,%d A181,181 0 0 0 605,%d"/>'%(900+y//512,U,y-127,y+127))
    for py in(y-56,y+56):
        o=[(653,-6),(659,-6),(662,-3),(662,3),(659,6),(653,6),(650,3),(650,-3)]; o=[(a,b+py) for a,b in o]
        g.append(wall(o+o[:1],U,path=d(o,True)))
    G.append((nm+'-hall',nm.title()+' Hall',g))
S={(924,640):'NSEw',(924,768):'NSWe',(1180,640):'WESn',(1308,768):'NWEs',(1180,896):'NWEs',(1052,1024):'NSEw',(1180,1152):'WESn',(924,1280):'NSWe',(1308,1280):'WESn',(924,1408):'NSEw',(1180,1408):'NWEs'}
for k in sorted(P,key=lambda k:(k[1],k[0])):
    kind,p=P[k]; cell='ABCDEFGHIJKLMNO'[(k[0]-64)//128]+str((k[1]-64)//128+1)
    g=[floor(d(p,True))]
    for f,t in ext[k]:
        g.append(floor(d(rect(f[0]-1,f[1]-6,t[0]+1,t[1]+6) if f[1]==t[1] else rect(f[0]-6,f[1]-1,t[0]+6,t[1]+1),True)))
    for w in walls(p,doors[k]): g.append(wall(w))
    for (mx,my),dx in bars[k]: g.append(wall([(mx,my-6),(mx,my+6)] if dx else [(mx-6,my),(mx+6,my)]))
    if k in S:
        x,y=k;s=S[k];r=28
        c={'N':((-r,-r),(r,-r)),'E':((r,-r),(r,r)),'S':((r,r),(-r,r)),'W':((-r,r),(-r,-r))}
        order={'NSEw':'NES','NSWe':'SWN','WESn':'ESW','NWEs':'WNE'}[s]
        pts=[c[order[0]][0]]+[c[o][1] for o in order]
        g.append(wall([(x+a,y+b) for a,b in pts]))
        v={'w':(-58,0),'e':(58,0),'n':(0,-58),'s':(0,58)}[s[3]]
        g.append(wall([(x+v[0],y+v[1]),(x,y)]))
    n=len([1 for a in G if a[0].endswith(cell.lower())])
    G.append(('%s-%s'%(kind,cell.lower()),{'room':'Square Room','corridor':'Corridor','corner':'Corner Corridor'}[kind]+' '+cell[0]+'-'+cell[1:],g))
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
open('out/drawing.svg','w').write(head+'\n'+'\n'.join('<g id="%s" data-name="%s">\n%s\n</g>'%(a,b,'\n'.join(c)) for a,b,c in G)+'\n</svg>\n')
ids=re.findall(r' id="([^"]+)"',open('out/drawing.svg').read()); print(len(ids),len(set(ids)),[a for a,_,_ in G])
