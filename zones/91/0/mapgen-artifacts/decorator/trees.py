import re,math,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
S=2
def polys(d):
    return [([tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)],'Z' in s) for s in re.findall(r'M[^M]*',d)]
dr=open('drawing.svg').read(); de=open('out/decor.svg').read()
def attrs(t): return [dict(re.findall(r'([\w-]+)="([^"]*)"',e)) for e in re.findall(r'<path [^>]*>',t)]
L=Image.new('1',(4096,4096));D=ImageDraw.Draw(L);F=np.zeros((4096,4096),bool)
for a in attrs(dr):
    if 'd' not in a: continue
    for p,z in polys(a['d']):
        q=[(x*S,y*S) for x,y in p]
        if a['class'].startswith('rm-s'): D.line(q+(q[:1] if z else []),fill=1,width=6)
        elif a['data-layer'].startswith('floor'):
            i=Image.new('1',(4096,4096));ImageDraw.Draw(i).polygon(q,fill=1);F^=np.array(i)
R=Image.new('1',(4096,4096));E=ImageDraw.Draw(R)
for a in attrs(de):
    if a.get('id','').startswith('road'):
        for p,z in polys(a['d']): E.polygon([(x*S,y*S) for x,y in p],fill=1)
dl=N.distance_transform_edt(~np.array(L))/S; rd=N.distance_transform_edt(~np.array(R))/S
# outline of the stencil at scale .9, from the foot (0,0), measured in the preview
def disc(cx,cy,rx,ry): return [(cx+rx*math.cos(t),cy+ry*math.sin(t)) for t in np.linspace(0,6.28,24)]
crown=np.array(disc(0,-30,10,8)+disc(-10,-20,7,6)+disc(10,-20,7,6)); trunk=np.array([(x,y) for x in(-3,0,3) for y in range(-14,1,2)])
T={}
for m in re.finditer(r'<use id="(tree[^"]*)"[^>]*?x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"',de):
    x,y,w=map(float,m.groups()[1:]);s=w/44;T[m[1]]=(x+22*s,y+50*s,s)
def ev(k,X,Y,s):
    g=lambda A,P:A[(P[:,1]*S).astype(int),(P[:,0]*S).astype(int)]
    c=crown*s/.9+(X,Y);t=trunk*s/.9+(X,Y);a=np.vstack([c,t])
    o=min(math.hypot((X-u)/42,(Y-v)/50) for n,(u,v,_) in T.items() if n!=k)
    return round(g(dl,a).min(),1),round(g(rd,t).min(),1),round(g(rd,c).min(),1),round(o,2),bool(g(F,a).all())
for k,v in T.items(): print(k,[round(q,1) for q in v],ev(k,*v))
for k in('tree.16','tree.25','tree.32'):
    x,y,s=T[k];r=[]
    for dx in range(-40,41):
        for dy in range(-40,41):
            e=ev(k,x+dx,y+dy,.9)
            if e[0]>=3.5 and e[1]>=3 and e[2]>=-1 and e[3]>=1 and e[4]: r.append((round(math.hypot(dx,dy),1),dx,dy,e))
    r.sort(key=lambda t:t[0]);print(k,r[:6],[q for q in r if q[3][0]>=5 and q[3][1]>=4][:3])
