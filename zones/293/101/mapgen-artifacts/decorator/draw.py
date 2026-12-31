import math,re
P=lambda r,a:(1024+r*math.sin(math.radians(a)),1024-r*math.cos(math.radians(a)))
f=lambda pts:"M"+" L".join("%d,%d"%(round(x),round(y)) for x,y in pts)+" Z"
s=['<path id="ring-edge" data-layer="landmarks" class="rm-s-detail" d="%s"/>'%f([P(356/math.cos(math.radians(11.25)),11.25+22.5*k) for k in range(16)])]
# column centres = middles of the bases in drawing.svg, mirrored
q=[(94,471),(267,400),(400,267),(471,94)]
C=[(1024+a*x,1024+b*y) for a in(1,-1) for b in(1,-1) for x,y in q]
C.sort(key=lambda c:math.atan2(c[0]-1024,1024-c[1])%(2*math.pi))
for i,(x,y) in enumerate(C,1):
    if (x,y) in ((553,1118),(1291,1424)):
        r=[21,18,20,17,21,19,20,17,20]
        t=0 if x<1000 else 130
        s.append('<path id="column-%d" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="%s"/>'%(i,f([(x+v*math.cos(math.radians(t+40*k)),y+v*math.sin(math.radians(t+40*k))) for k,v in enumerate(r)])))
    else: s.append('<circle id="column-%d" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="%d" cy="%d" r="19"/>'%(i,x,y))
o=open('decor.svg').read()
o=o.replace('data-name="Arena">\n','data-name="Arena">\n'+"\n".join(s)+"\n")
open('out/decor.svg','w').write(o)
