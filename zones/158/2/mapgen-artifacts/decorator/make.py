import math,re
d=open('drawing.svg').read()
def path(i):
    s=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,d).group(1)
    t=re.findall(r'[MCLQZ]|-?[\d.]+',s); pts=[];cur=None;c=None;k=0
    while k<len(t):
        if t[k] in 'MCLQZ': c=t[k];k+=1
        if c=='Z': continue
        n={'M':1,'L':1,'Q':2,'C':3}[c]
        q=[(float(t[k+2*j]),float(t[k+2*j+1])) for j in range(n)];k+=2*n
        if n==1: pts.append(q[0])
        else:
            P=[cur]+q
            for m in range(1,41):
                u=m/40;w=[math.comb(n,j)*u**j*(1-u)**(n-j) for j in range(n+1)]
                pts.append((sum(a*p[0] for a,p in zip(w,P)),sum(a*p[1] for a,p in zip(w,P))))
        cur=q[-1]
    return pts
def hit(pts,cx,cy,deg):
    ux,uy=math.cos(math.radians(deg)),math.sin(math.radians(deg));best=None
    for (ax,ay),(bx,by) in zip(pts,pts[1:]):
        ex,ey=bx-ax,by-ay;den=ux*ey-uy*ex
        if abs(den)<1e-9: continue
        t=((ax-cx)*ey-(ay-cy)*ex)/den; s=((ax-cx)*uy-(ay-cy)*ux)/den
        if t>30 and -1e-6<=s<=1+1e-6: best=t
    return best
def fan(id_,wall,cx,cy,start,stop,step):
    pts=path(wall);out=[];n=0;a=start
    while (stop-a)*step>=-1e-6:
        r=hit(pts,cx,cy,a)
        if r is None: print('no wall',id_,a); a+=step; continue
        p=lambda r:'%.1f,%.1f'%(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
        n+=1; out.append('<path id="%s-%d" data-layer="stairs" class="rm-s-stair" d="M%s L%s"/>'%(id_,n,p(19),p(r)))
        a+=step
    return out
ne=fan('stairs.ne','wall-11',1216,832,180,442.5,7.5)
sw=fan('stairs.sw','wall-12',832,1216,270,187.5,-7.5)
se=fan('stairs.se','wall-15',1216,1216,180,-82.5,-7.5)
# outer outline: one eighth, mirrored, centred where the game map prints it; (x, y) out from the centre
seg=[[(0,532)],[(95,532),(178,507),(240,436)],
 [(252,444),(274,443),(288,433)],[(304,421),(313,402),(313,380)],[(324,371),(334,355),(338,338)]]
flat=[p for s in seg for p in s]
q=flat+[(y,x) for x,y in reversed(flat)][1:]          # top to side
full=list(q)
full+=[(x,-y) for x,y in reversed(q)][1:]
half=full
full=half+[(-x,y) for x,y in reversed(half)][1:]
P=[(1020+x,1022-y) for x,y in full]
s='M%d,%d'%P[0]
for i in range(1,len(P),3): s+=' C'+' '.join('%d,%d'%p for p in P[i:i+3])
outl=['<path id="tower-outline" data-layer="decorations" class="rm-s-decoration" data-unreached="1" d="%s Z"/>'%s]
f=open('decor.svg').read()
for g,items in(('hall',outl),('north-east-chamber',ne),('south-west-chamber',sw),('south-east-chamber',se)):
    f,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+'\n'.join(items)+'\n',f);assert n==1
open('out/decor.svg','w').write(f);print(len(ne),len(sw),len(se),(len(P)-1)%3)
