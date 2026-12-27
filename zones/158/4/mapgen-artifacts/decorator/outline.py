# one quarter (north-west), cusps read off the game map; the rest mirrored
q=[(490,1022),(490,912),(522,848),(588,782),(576,738),(606,706),(643,710)]
seg2=[(658,687),(685,685)]; seg3=[(690,657),(711,642)]
last=[(712,592),(752,576),(786,586),(852,520),(914,490),(1024,490)]
nw=[('M',q[:1]),('C',q[1:4]),('C',q[4:7]),('Q',seg2),('Q',seg3),('C',last[:3]),('C',last[3:])]
def rev(s,f):
    pts=[]; out=[]
    ends=[x[1][-1] for x in s]
    for i in range(len(s)-1,0,-1):
        out.append((s[i][0],[f(p) for p in s[i][1][:-1][::-1]]+[f(ends[i-1])]))
    return out
mx=lambda p:(1024 if p[0]==1024 else 2047-p[0],p[1])
my=lambda p:(p[0],1022 if p[1]==1022 else 2045-p[1])
both=lambda p:mx(my(p))
fwd=lambda s,f:[(c,[f(p) for p in a]) for c,a in s[1:]]
s=nw+rev(nw,mx)+fwd(nw,both)+rev(nw,my)
print('<path id="tower-outline" data-layer="decorations" data-unreached="1" class="rm-s-decoration" d="'+' '.join(c+' '.join('%d,%d'%p for p in a) for c,a in s)+' Z"/>')
