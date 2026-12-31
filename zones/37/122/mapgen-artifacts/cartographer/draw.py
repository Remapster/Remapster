# west half by hand, east half mirrored about x=1024
import re
out={}
def m(p): return (2048-p[0],p[1])
def d(ps,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in ps)+(' Z' if z else '')
n=[0]
def both(area,name,layer,cls,ps,ids=(None,None),z=False,extra='',raw=None):
    for s,(a,nm) in enumerate(((area[0],name[0]),(area[1],name[1]))):
        q=ps if s==0 else [m(p) for p in ps]
        dd=raw[s] if raw else d(q,z)
        i=ids[s]
        if i is None:
            n[0]+=1; i={'walls':'wall-','floor-L0':'floor-','floor-L1':'floor-'}[layer]+str(n[0])
        out.setdefault((a,nm),[]).append(f'<path id="{i}" data-layer="{layer}" class="{cls}"{extra} d="{dd}"/>')
W='rm-s-wall_built'; F='rm-f-floor_built'
def wall(ps,ids=(None,None)): both(A,N,'walls',W,ps,ids)
def t(a,b,p='wall'): return (a and f'{p}-t{a}', b and f'{p}-t{b}')
def flr(ps): both(A,N,'floor-L0',F,ps,z=True)

# corner halls
A=('corner-nw','corner-ne'); N=('North-west corner hall','North-east corner hall')
o=[(768,758),(742,758),(733,755),(730,746),(730,682),(717,669),(563,669),(525,707),(525,861),(538,874),(602,874),(611,877),(614,886),(614,912)]
i=[(768,810),(678,810),(669,813),(666,822),(666,912)]
flr(o+i[::-1]); wall(o,t('e4315','61608')); wall(i,t('5a643','d3070'))
wall([(614,826),(614,784),(640,758),(682,758)],t('e7108','50f5f','ledge'))
wall([(674,719),(730,719)],('ledge-1','ledge-2')); wall([(576,818),(576,874)],('ledge-3','ledge-4'))
wall([(768,758),(768,774)]); wall([(768,794),(768,810)])

# north cross halls
A=('hall-n-west','hall-n-east'); N=('North hall, west','North hall, east')
a=[(806,758),(794,747),(794,707),(819,682),(858,682),(867,678),(870,670),(870,660)]
b=[(922,660),(922,746),(925,755),(934,758),(1024,758)]
v=lambda ps:[(x,1568-y) for x,y in ps]
a2=v(a)[:-1]+[(870,912)]; b2=[(922,912)]+v(b)[1:]
flr([(768,758)]+a+b+b2[::-1]+a2[::-1]+[(768,810)])
wall([(768,758),(806,758)]); wall([(768,810),(806,810)])
wall(a,t('b9c77','a4e0f')); wall([(870,660),(922,660)],t('e2d48','81374')); wall(b,t('b2a74','dd120'))
wall(a2,t('82c6d','6e019')); wall(b2,t('1b8d1','3395c'))
wall([(806,758),(872,758)],('ledge-5','ledge-6')); wall([(806,810),(872,810)],('ledge-7','ledge-8'))
wall([(870,912),(922,912)])           # shut gate
out.setdefault((A[0],N[0]),[]).extend(['<path id="wall-101" data-layer="walls" class="%s" d="M1024,758 L1024,774"/>'%W,'<path id="wall-102" data-layer="walls" class="%s" d="M1024,794 L1024,810"/>'%W])

# west / east cross halls
A=('hall-west','hall-east'); N=('West hall','East hall')
l=[(614,950),(603,938),(563,938),(538,963),(538,1002),(535,1011),(526,1014),(516,1014)]
l2=[(516,1066),(602,1066),(611,1069),(614,1078),(614,1168)]
r=[(666,950),(677,938),(717,938),(742,963),(742,1002),(745,1011),(754,1014),(768,1014)]
r2=[(768,1066),(678,1066),(669,1069),(666,1078),(666,1168)]
flr([(614,912)]+l+l2+r2[::-1]+r[::-1]+[(666,912)])
wall([(614,912),(614,950)]); wall([(666,912),(666,950)])
wall(l,t('99b88','6e680')); wall([(516,1014),(516,1066)],t('bb9e1','f1b98')); wall(l2+[(630,1168)],t('ae19e','e8f93'))
wall(r,t('e97f7','a3b75')); wall(r2+[(650,1168)],t('f083a','65d73'))
wall([(614,950),(614,1016)],('ledge-9','ledge-10')); wall([(666,950),(666,1016)],('ledge-11','ledge-12'))
wall([(614,912),(630,912)]); wall([(650,912),(666,912)])
wall([(768,1014),(768,1030)]); wall([(768,1050),(768,1066)])

# central chambers
A=('chamber-west','chamber-east'); N=('Central chamber, west','Central chamber, east')
p=[(768,1014),(794,1014),(803,1011),(806,1002),(806,950),(831,925),(880,925),(880,912)]
q=[(912,912),(912,925),(925,925),(925,989),(912,1002),(891,1002),(884,1010),(884,1019),(889,1024),(896,1024)]
v=lambda ps:[(x,2080-y) for x,y in ps]
flr(p+q+v(q)[::-1]+v(p)[::-1])
wall(p,t('39a34','9fa1b')); wall(q[:5]); wall(q[4:]+[(912,1024)],t('9ee28','ee9a8'))
wall(v(p),t('6bd32','d29e3')); wall(v(q)[:5],('wall-tb7879',None)); wall(v(q)[4:]+[(912,1056)],t('1f2cf','e14fe'))
wall([(896,1024),(896,1030)]); wall([(896,1050),(896,1056)])

# end chambers
A=('chamber-inner-west','chamber-inner-east'); N=('Inner chamber, west','Inner chamber, east')
c=[(912,1024),(912,1002),(1005,1002),(1005,1016),(1017,1016),(1017,1064),(1005,1064),(1005,1078),(912,1078),(912,1056)]
flr([(896,1024)]+c+[(896,1056)]); wall(c,t('01af8','b89f3'))
A=('chamber-south-west','chamber-south-east'); N=('South chamber, west','South chamber, east')
c=[(624,1168),(624,1184),(602,1184),(602,1277),(616,1277),(616,1289),(664,1289),(664,1277),(678,1277),(678,1184),(656,1184),(656,1168)]
flr(c); wall(c,t('8ff67','426fb'))

# teleporter halls
A=('teleporter-west','teleporter-east'); N=('Teleporter hall, west','Teleporter hall, east')
h=[(866,1168),(866,1263),(854,1263),(824,1315),(865,1387),(927,1387),(968,1315),(938,1263),(926,1263),(926,1168)]
def pit(c):
    s=[(c+14,1272),(c+29,1284),(c+47,1315),(c+19,1366),(c-19,1366),(c-47,1315),(c-29,1284),(c-14,1272),(c-14,1301)]
    return d(s)+f' A25,25 0 1 0 {c+14},1301 Z'
fl=[d([(x+k,y) for x,y in h],True)+' '+pit(896+k) for k in (0,256)]
both(A,N,'floor-L0',F,h,extra=' fill-rule="evenodd"',raw=fl)
both(A,N,'floor-L1',F,h,raw=[f'M{c-14},1259 L{c-14},1301 A25,25 0 1 0 {c+14},1301 L{c+14},1259 Z' for c in (896,1152)])
both(A,N,'walls',W,h,t('bb809','f48f5'),raw=[d([(x+k,y) for x,y in [(886,1168)]+h+[(906,1168)]]) for k in (0,256)])
both(A,N,'walls',W,h,(None,None),extra=' data-pit="1"',raw=[pit(896),pit(1152)])
for ps in ([(882,1245),(882,1272)],[(910,1245),(910,1272)]):
    both(A,N,'walls',W,ps,raw=[d([(x+k,y) for x,y in ps]) for k in (0,256)])
s=open('drawing.svg').read()
body=''.join(f'<g id="{a}" data-name="{nm}">\n'+'\n'.join(v)+'\n</g>\n' for (a,nm),v in out.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
