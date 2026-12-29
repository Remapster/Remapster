import re
F='out/drawing.svg'; s=open(F).read()
RA=[((1141,1013),lambda u,d:(-u,d),1),((1205,1259),lambda u,d:(-u,-d),0),((891,1107),lambda u,d:(-u,d),1),
 ((921,1013),lambda u,d:(-u,d),1),((963,1163),lambda u,d:(-u,-d),0),((1005,1091),lambda u,d:(-d,-u),0),
 ((1227,1141),lambda u,d:(-d,-u),0),((796,1230),lambda u,d:(u,-d),0)]
n=110
for c,f,j in RA:
    T=lambda q:(c[0]+f(*q)[0],c[1]+f(*q)[1])
    for k in (0,1):
        i='wall-%d'%n; n+=1
        m=re.search(r'<path id="%s"[^>]*/>'%i,s); old=re.findall(r'-?\d+,-?\d+',m.group(0).split(' d="')[1])
        if k==0: pts=[old[0]]+['%d,%d'%T(q) for q in [(-3,9),(-2,12),(1,15),(5,17),(10,17)]]
        else:
            q=[(6,9),(11,9),(15,7),(16,3)]+([] if j else [(15,-1),(11,-3),(5,-3),(3,-5)])
            pts=['%d,%d'%T(p) for p in q]+[old[-1]]
        s=s.replace(m.group(0),'<path id="%s" data-layer="walls" class="rm-s-wall" d="M%s"/>'%(i,' L'.join(pts)))
open(F,'w').write(s)
