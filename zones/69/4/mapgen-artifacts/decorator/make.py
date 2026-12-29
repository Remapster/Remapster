import subprocess
def pts(poly,n):
    seg=[((a[0]-b[0])**2+(a[1]-b[1])**2)**.5 for a,b in zip(poly,poly[1:])]
    L=sum(seg);out=[]
    for i in range(n):
        d=L*i/(n-1)
        for k,s in enumerate(seg):
            if d<=s+1e-9: break
            d-=s
        t=d/seg[k];a,b=poly[k],poly[k+1]
        out.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
    return out
F={
'north-bend':([(1030,600),(1045,594),(1048,587)],[(1030,616),(1055,611),(1061,599),(1064,586)]),
'west-way':([(1048,772),(1037,790)],[(1064,772),(1064,777),(1060,799),(1045,806),(1037,807)]),
'hall-west':([(956,937),(954,937),(940,943),(936,951)],[(956,920),(947,920),(930,927),(922,938),(921,945)]),
'loop-north':([(936,1468),(945,1451),(950,1448)],[(920,1468),(921,1455),(929,1440),(942,1433),(946,1433)]),
'loop-south':([(963,1496),(979,1489),(983,1481)],[(963,1511),(973,1511),(991,1508),(998,1495),(999,1486)]),
}
x=''
for name,(i,o) in F.items():
    n=8
    d=' '.join(f'M{round(a[0])},{round(a[1])} L{round(b[0])},{round(b[1])}' for a,b in zip(pts(i,n),pts(o,n)))
    for k,s in enumerate(d.split(' M')):
        s=s if s[0]=='M' else 'M'+s
        x+=f'<path id="stair-{name}-{k+1}" class="rm-s-stair" data-layer="stairs" d="{s}"/>\n'
for i,X,Y,r in(('ledge-west',917,737,0),('ledge-south',1057,1066,-90)):
    t=f' transform="rotate({r} {X} {Y})"' if r else ''
    x+=f'<use id="one-way-{i}" data-layer="decorations" href="#rm-one-way" x="{X-28.6:.1f}" y="{Y-13.65:.2f}" width="72.8" height="26"{t}/>\n'
s=open('decor.svg').read()
open('out/decor.svg','w').write(s.replace('data-name="Tunnels">\n','data-name="Tunnels">\n'+x))
