import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
def d(i,new):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*? d=")[^"]*'%i,lambda m:m[1]+new,s); assert n==1,i
def get(i): return re.search(r'<path id="%s"[^>]*? d="([^"]*)'%i,s)[1]
sub('stroke-width:4','stroke-width:3'); sub('#f0d396','#eac883')
# arch corner on one height
sub('934,970','934,972')
# octagon rooms, laid stone
for i in ('wall-1','wall-t57526','wall-2','wall-tfe3a4','wall-4'):
    sub('id="%s" class="rm-s-wall"'%i,'id="%s" class="rm-s-wall_built"'%i)
d('wall-1','M1178,1008 L1168,998 L1168,986 L1178,976 L1190,976 L1200,986')
d('wall-t57526','M1200,998 L1190,1008')
d('wall-2','M1126,1168 L1136,1178 L1136,1190 L1126,1200 L1114,1200 L1104,1190')
d('wall-tfe3a4','M1114,1168 L1104,1178')
d('wall-4','M1050,1104 L1040,1114 L1040,1126 L1050,1136 L1062,1136 L1072,1126 L1072,1114 L1062,1104')
for i,a,b in (('wall-t28eff','1178,1006','1178,1008'),('wall-t60f8a','1190,1006','1190,1008'),('wall-t60f8a','1126,1169','1126,1168'),('wall-ta22a5','1114,1169','1114,1168')):
    q=get(i); assert a in q; d(i,q.replace(a,b))
# door _470: 8 px between its jambs
s=s.replace('<g id="round-room-north" data-name="Round Room North">\n','''<g id="round-room-north" data-name="Round Room North">
<path id="wall-12" class="rm-s-wall_built" data-layer="walls" d="M1178,1043 L1180,1043"/>
<path id="wall-13" class="rm-s-wall_built" data-layer="walls" d="M1190,1043 L1188,1043"/>
''')
# floors
P=lambda i:[tuple(map(int,x.split(','))) for x in re.findall(r'-?\d+,-?\d+',get(i))]
hall=[]
for i,r in (('wall-t21558',0),('wall-te6988',0),('wall-td632b',1),('wall-t02bfc',1),('wall-tb41ce',0),('wall-7',1),('wall-6',1),('wall-t95d22',1),('wall-5',1)):
    q=P(i); hall+= q[::-1] if r else q
rocks=[P(i)[:-1] for i in ('wall-8','wall-9','wall-10','wall-11','wall-td1cc6','wall-teba81')]
fmt=lambda q:'M'+' L'.join('%d,%d'%x for x in q)+' Z'
def chain(*ids):
    out=[]
    for i in ids:
        q=P(i.strip('-')); q=q[::-1] if i[0]=='-' else q
        out+= q[1:] if out and out[-1]==q[0] else q
    return out
W=[chain('wall-tc72e3','wall-t3fdc3')]  # placeholder replaced below
west=[chain('wall-tc72e3')+chain('-wall-t3fdc3')+chain('-wall-tf5fdd')+chain('-wall-t81502')+chain('-wall-tec0a2')+chain('wall-t1e552')]
north=chain('wall-tb0b4b')+chain('wall-t80e03')
east=chain('wall-t28eff','wall-1','wall-tb7faf')+chain('-wall-t06b44','wall-t57526','wall-t60f8a','wall-2','wall-t0edff')+chain('wall-tf47f5')+chain('-wall-t2f4a6','-wall-tfe3a4','-wall-ta22a5')
statue=chain('wall-3','wall-4','wall-tc5dd9')
print(east)
s=re.sub(r'<path id="floor-1".*?/>',lambda m:'''<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="%s"/>
<path id="floor-3" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="%s"/>'''%(' '.join(map(fmt,west+[north,east,statue])),' '.join(map(fmt,[hall]+rocks))),s)
s=re.sub(r'<path id="floor-2".*?/>','\n'.join('<path id="%s" class="rm-f-floor_built" data-layer="context" d="%s"/>'%x for x in (
 ('floor-2','M765,1050 L690,1050 L690,1062 L765,1062 Z'),
 ('floor-4','M896,858 L864,858 L864,870 L896,870 Z'),
 ('floor-5','M1280,986 L1312,986 L1312,998 L1280,998 Z'),
 ('floor-6','M1152,1306 L1184,1306 L1184,1318 L1152,1318 Z'))),s)
open(p,'w').write(s)
