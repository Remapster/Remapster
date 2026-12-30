# replaces hills and mountains in out/decor.svg by clumps of bushes; rerun: takes its own bushes out first
import re,random,math,json,subprocess
from shapely.geometry import *
from shapely.ops import unary_union
from shapely import affinity
NUM=r'-?\d+\.?\d*'
def subs(d):
    out=[];cur=[]
    for c,a in re.findall(r'([A-Za-z])([^A-Za-z]*)',d):
        n=list(map(float,re.findall(NUM,a)))
        assert c in 'MLQZ',c
        if c=='M': cur=[]; out.append([cur,False])
        if c=='Q':
            for k in range(0,len(n),4):
                p0=cur[-1];q=n[k:k+4]
                for t in (.25,.5,.75,1): cur.append(((1-t)**2*p0[0]+2*t*(1-t)*q[0]+t*t*q[2],(1-t)**2*p0[1]+2*t*(1-t)*q[1]+t*t*q[3]))
        elif c in 'ML': cur+= [(n[k],n[k+1]) for k in range(0,len(n),2)]
        elif c=='Z': out[-1][1]=True
    return out
dr=open('drawing.svg').read(); block=[]; land=None
for tag in re.findall(r'<path[^>]*>',dr):
    d=re.search(r' d="([^"]*)"',tag)[1]; i=re.search(r'id="([^"]*)"',tag)[1]
    for pts,cl in subs(d):
        if len(pts)<2: continue
        if i=='wall-44': land=Polygon(pts)
        if 'rm-f-' in tag and len(pts)>2: block.append(Polygon(pts).buffer(0).buffer(5))
        else: block.append(LineString(pts+([pts[0]] if cl else [])).buffer(6))
for l in subprocess.run(['./mgpy','svgq.py','labels','--full'],capture_output=True,text=True).stdout.splitlines():
    m=re.search(r'  box (\S+) (\S+) (\S+) (\S+)  ',l)
    if m: block.append(box(*map(float,m.groups())).buffer(5))
for l in json.load(open('out/labels.json'))['labels']:
    if 'arrow' in l:
        x,y=l['anchor']['map'];a=l['arrow'];t=math.radians(a['angle'])
        block.append(LineString([(x,y),(x+a['length']*math.cos(t),y+a['length']*math.sin(t))]).buffer(14))
block+= [LineString([(883,1080),(883,1025)]).buffer(13)]
free=land.buffer(-6).difference(unary_union(block))
import shapely
free=free.simplify(.3); shapely.prepare(free)
V={}
for k in (1,2,3):
    s=open(f'style/stencils/bush-{k}.svg').read(); s=s[s.index('<symbol'):]
    g=[]
    for m in re.finditer(r'<path class="(\S+)" d="([^"]*)"',s):
        for pts,cl in subs(m[2]): g.append(Polygon(pts).buffer(0) if 'rm-f' in m[1] else LineString(pts))
    w,h=map(float,re.search(r'viewBox="0 0 (\S+) (\S+)"',s).groups()); ax,ay=map(float,re.search(r'rm:anchor="(\S+) (\S+)"',s).groups())
    V[k]=(affinity.translate(unary_union(g).buffer(1).simplify(.4),-ax,-ay),w,h,ax,ay)
C=json.load(open('scratch/clumps.json')); out=[];n=0;rep=[]
for ci,(name,b,cnt,kinds) in enumerate(C):
    best=None
    for tr in range(40):
        R=random.Random(1000*ci+tr); got=[]; order=kinds[:]
        R.shuffle(order)
        order.sort(key=lambda k:k) if tr%2 else None
        for k in order:
            cand=None
            for t in range(160):
                sc=R.choice([.92,.95,1,1,1.05,1.08]); mir=R.random()<.5
                g,w,h,ax,ay=V[k]
                if b[2]-b[0]<w*.7: pass
                x=R.uniform(b[0],b[2]);y=R.uniform(b[1],b[3]+4)
                G=affinity.translate(affinity.scale(g,-sc if mir else sc,sc,origin=(0,0)),x,y)
                bb=G.bounds
                if bb[0]<b[0]-6 or bb[2]>b[2]+6 or bb[1]<b[1]-6 or bb[3]>b[3]+6 or not free.contains(G): continue
                if got:
                    sh=[G.intersection(q[0]).area/min(G.area,q[0].area) for q in got]
                    if max(sh)>.38 or max(sh)<.10: continue
                    if any(s>.0 and q[1]==k for s,q in zip(sh,got)) and R.random()<.8: continue
                    if min(math.hypot(x-q[2],(y-q[3])*1.5) for q in got)<16: continue
                    val=-max(sh)-.4*abs(y-got[0][3])/40+R.random()*.2
                else: val=-math.hypot(x-(b[0]+b[2])/2,y-(b[1]+b[3])/2-10)/60+R.random()
                if cand is None or val>cand[0]: cand=(val,(G,k,x,y,sc,mir))
            if cand: got.append(cand[1])
        val=(len(got),unary_union([q[0] for q in got]).area if got else 0)
        if best is None or val>best[0]: best=(val,got)
    free=free.difference(unary_union([q[0] for q in best[1]]).buffer(5)); shapely.prepare(free)
    got=sorted(best[1],key=lambda q:q[3]); rep.append((name,len(got),len(kinds),[round(v) for v in unary_union([q[0] for q in got]).bounds] if got else None))
    for G,k,x,y,sc,mir in got:
        n+=1; g,w,h,ax,ay=V[k]; x,y=round(x),round(y)
        t=f' transform="translate({2*x} 0) scale(-1 1)"' if mir else ''
        out.append(f'<use id="bush-{n}" data-layer="decorations" href="#rm-bush-{k}" x="{x-ax*sc:.1f}" y="{y-ay*sc:.1f}" width="{w*sc:.1f}" height="{h*sc:.1f}"{t}/>')
s=open('out/decor.svg').read()
s=re.sub(r'<use id="(?:hill|mountain|bush)-\d+"[^>]*/>\n','',s)
i=s.index('</g>',s.index('id="islet-4"')); s=s[:i]+'\n'.join(out)+'\n'+s[i:]
open('out/decor.svg','w').write(s)
for r in rep: print(*r, '' if r[1]>=2 else '  <<<<')
print(n)
