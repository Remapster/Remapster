import math,re
s=open('decor.svg').read(); d=open('drawing.svg').read()
s=re.sub(r'<path [^>]*/>\n','',s)
def put(area,x):
    global s
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%area,lambda m:m[1]+x+'\n',s)
w=[re.search(r'id="wall-%d"[^>]* d="([^"]+)"'%n,d)[1] for n in (10,11,12,13)]
put('channels','\n'.join(f'<path id="water.{n}" class="rm-f-water" data-layer="water" d="{p}"/>' for n,p in zip(('west','north','southwest','southeast'),w)))
t=[]
for i in range(22):
    a=math.radians(3.75+7.5*i);p=[round(1216+r*f(a),1) for r in (20.5,55.5) for f in (math.cos,math.sin)]
    t.append('M%g,%g L%g,%g'%tuple(p))
put('stair-chamber','\n'.join(f'<path id="stair-{i+1}" class="rm-s-stair" data-layer="stairs" d="{p}"/>' for i,p in enumerate(t)))
q=[(490,1017),(513,875),(586,777),(642,705),(683,680),(711,638),(784,580),(880,509),(1022,485)]; R=[432,196,57,57,57,57,196,432]
mx=lambda p:(2044-p[0],p[1]); my=lambda p:(p[0],2034-p[1])
pts=q+[mx(p) for p in q[::-1]][1:]+[my(mx(p)) for p in q][1:]+[my(p) for p in q[::-1]][1:]
rs=(R+R[::-1])*2
o='M%d,%d '%pts[0]+' '.join('A%d,%d 0 0 1 %d,%d'%(r,r,*p) for r,p in zip(rs,pts[1:]))+' Z'
put('main-hall',f'<path id="tower-outline" class="rm-s-decoration" data-layer="decorations" data-unreached="1" d="{o}"/>')
open('out/decor.svg','w').write(s)
