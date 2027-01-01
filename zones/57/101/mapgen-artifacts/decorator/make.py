import math,re,subprocess,sys
d=open('drawing.svg').read()
def P(i):
    s=re.search(r'id="%s"[^>]* d="([^"]*)"'%i,d).group(1)
    return [tuple(map(int,t.lstrip('ML').split(','))) for t in s.replace('Z','').split()]
def D(p): return 'M'+' L'.join('%d,%d'%q for q in p)+' Z'
w2,w3,w4,w7,w8,w9,w10,w1=[P(x) for x in('wall-2','wall-3','wall-4','wall-7','wall-8','wall-9','wall-10','wall-1')]
loop=w2+w3[1:]+w4[1:]+w7+w8[1:]+w9[1:]+w10+[(1140,660),(1050,660)]+w1[:-1]
area=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
s=D(loop)
for c in('wall-17','wall-18','wall-19'):
    h=P(c)
    if area(h)*area(loop)>0:h=h[::-1]
    s+=' '+D(h)
out=[('west-pool','<path id="water-pool" class="rm-f-water" data-layer="water" d="%s"/>'%s)]
C=dict(north=[(1129,542,12,12,5),(1144,546,11,11,-15),(1160,536,12,12,-10),(1119,557,13,9,30),
 (1161,564,12,12,20),(1177,561,10,10,-12),(1090,606,10,10,-10),(1107,612,12,12,30),(1127,616,11,11,-25),(1113,626,10,10,20),(1148,618,8,8,-25),
 (1444,862,11,11,-25),(1463,865,11,11,-10),(1450,876,11,11,5),(1476,850,8,8,5),(1494,828,10,10,-25),None,
 (1375,886,13,13,15),(1386,899,10,10,10),(1375,906,10,10,20)],
 isl=[(993,970,15,9,0),(1009,987,11,11,3),(1017,1003,12,12,30)],
 jet=[(1065,648,17,9,3),(1111,650,20,10,8)])
for k,a in(('north','north-cave'),("jet","jetties"),("isl","west-pool")):
    for n,c in enumerate(C[k],1):
        if not c: continue
        x,y,w,h,r=c
        t=math.radians(r);q=[]
        for u,v in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)):
            q.append((round(x+u*math.cos(t)-v*math.sin(t)),round(y+u*math.sin(t)+v*math.cos(t))))
        out.append((a,'<path id="crate-%s-%d" class="rm-f-paper rm-s-decoration" data-layer="decorations" d="%s"/>'%(k,n,D(q))))
f=open('decor.svg').read()
f=re.sub(r'<path id="(?:crate-|water-pool)[^>]*/>\n','',f)  # the placed file may hold the last round's shapes
for a in dict.fromkeys(a for a,_ in out):
    body=''.join(x+'\n' for b,x in out if b==a)
    f,n=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+body,f); assert n==1
open('out/decor.svg','w').write(f)
