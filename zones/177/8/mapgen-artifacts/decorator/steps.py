import math
outer=[(877,832),(872,787),(879,768),(906,747),(1018,747),(1042,772),(1048,796),(1043,820),(1039,836)]
inner=[(1009,836),(1006,820),(999,793),(976,787),(947,787),(921,793),(915,816),(915,832)]
def hit(p,d,line):
    best=None
    for (x1,y1),(x2,y2) in zip(line,line[1:]):
        ex,ey=x2-x1,y2-y1; den=d[0]*ey-d[1]*ex
        if abs(den)<1e-9: continue
        t=((x1-p[0])*ey-(y1-p[1])*ex)/den; s=((x1-p[0])*d[1]-(y1-p[1])*d[0])/den
        if t>0 and -1e-9<=s<=1+1e-9 and (best is None or t<best): best=t
    return (round(p[0]+best*d[0]),round(p[1]+best*d[1]))
rays=[]
for y in range(832,807,-5): rays.append(((985,y),(1,0)))
for i in range(13):
    a=math.radians(7.5*i); rays.append(((985,807),(math.cos(a),-math.sin(a))))
for x in range(980,935,-5): rays.append(((x,807),(0,-1)))
for i in range(13):
    a=math.radians(90+7.5*i); rays.append(((935,807),(math.cos(a),-math.sin(a))))
for y in range(812,830,5): rays.append(((935,y),(-1,0)))
L=[]
for n,(p,d) in enumerate(rays,1):
    a,b=hit(p,d,inner),hit(p,d,outer)
    L.append(f'<path id="ramp-step-{n}" class="rm-s-stair" data-layer="stairs" d="M{a[0]},{a[1]} L{b[0]},{b[1]}"/>')
s=open('out/decor.svg').read()
h='<g id="ramp" data-name="Ramp">\n'; i=s.index(h)+len(h); j=s.index('</g>',i)
open('out/decor.svg','w').write(s[:i]+'\n'.join(L)+'\n'+s[j:]); print(len(L))
