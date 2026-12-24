import re,math,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
dr=(R/'drawing.svg').read_text()
def pts(i):
    d=re.search(r'id="%s"[^>]*? d="([^"]+)"'%re.escape(i),dr).group(1)
    return [tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
def P(l,z=True): return 'M'+' L'.join('%d,%d'%p for p in l)+(' Z' if z else '')
isl=lambda *a:' '.join(P(pts(i)) for i in a)
n=pts('wall-t9aa4d')+pts('wall-tcbda7')[1:]+pts('wall-t9eb13')[1:]+[(1088,1279),(1080,1290),(960,1296),(951,1306)]+pts('wall-t2590c')[::-1]
s=pts('wall-t2b750')+[(940,1460),(1100,1500),(1270,1440)]+pts('wall-17')[::-1]+pts('wall-td99a3')[::-1]
out={k:[] for k in ('lakes','west-isle','hero-isle','east-isle','heavens-tower','south-shore','residential')}
def add(a,x): out[a].append(x)
add('lakes','<path id="water-north" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s %s"/>'%(P(n),isl('wall-18','wall-19')+' M1003,858 L1045,858 L1045,866 L1003,866 Z'))
add('lakes','<path id="water-south" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s %s"/>'%(P(s),isl('wall-t846d5','wall-t0aea4')))
for i,x in(('sunk-wall-west',989),('sunk-wall-east',1059)):
    add('lakes','<path id="%s" data-layer="decorations" class="rm-s-slope" d="M%d,891 L%d,%d"/>'%(i,x,x,1227 if x<1000 else 1229))
def manor(a,i,cx,cy,fx,fy,mir,ov={},b=-28):
    h=math.hypot(fx,fy);fx/=h;fy/=h
    lx,ly=(fy,-fx) if not mir else (-fy,fx)
    def T(u,v):
        q=(round(cx+u*lx+v*fx),round(cy+u*ly+v*fy)); return ov.get((u,v),q)
    f=lambda *q:' '.join('L%d,%d'%T(*p) for p in q)
    sw=0 if not mir else 1
    m=lambda p:'%d,%d'%T(*p)
    # terrace, stair wing, round front, raised bay (u left of the front, v to the front)
    d='M%s A18,18 0 0 %d %s %s %s A19,19 0 0 %d %s %s Z'%(m((18,b)),sw,m((-18,b)),
      f((-37.5,-27),(-37.5,11),(-32.5,13),(-32.5,39),(-19,39)),'',1-0-(1-sw) if 0 else sw,m((19,39)),f((31.5,39),(31.5,-27),(18,-27)))
    add(a,'<path id="%s" data-layer="landmarks" class="rm-f-building rm-s-building" d="%s"/>'%(i,re.sub(' +',' ',d)))
    for k,u in(('left',18),('right',-18)):
        add(a,'<path id="%s-bay-%s" data-layer="landmarks" class="rm-s-building" d="M%s L%s"/>'%(i,k,m((u,b)),m((u,0))))
    add(a,'<circle id="%s-turret" data-layer="landmarks" class="rm-s-building" cx="%s" cy="%s" r="18"/>'%(i,cx,cy))
manor('hero-isle','hero-house',941,384,0,1,0,b=-27)
manor('west-isle','yoran-oran',681,621,.66,.75,0,b=-31)
manor('west-isle','koru-moru',646,883,.93,-.35,0,b=-31)
manor('east-isle','zonpa-zippa',1376,621,-.66,.75,1)
manor('east-isle','shantotto',1421,923,-.985,-.17,0)
add('east-isle','<path id="consulate" data-layer="landmarks" class="rm-f-building rm-s-building" d="M1405,743 L1461,743 L1472,755 L1472,832 L1461,844 L1405,844 L1405,821 L1417,811 L1417,777 L1405,767 Z"/>')
add('east-isle','<path id="consulate-court" data-layer="landmarks" class="rm-s-building" d="M1472,777 L1438,777 L1438,813 L1472,813"/>')
add('east-isle','<path id="consulate-porch" data-layer="decorations" class="rm-s-detail" d="M1405,769 A32,32 0 0 0 1405,819"/>')
add('heavens-tower','<path id="heavens-tower-gold" data-layer="landmarks" class="rm-f-building rm-s-building" d="M1002,863 A97.5,97.5 0 1 1 1046,863 Q1024,855 1002,863 Z"/>')
def st(a,i,ls):
    for k,l in enumerate(ls,1): add(a,'<path id="%s-%d" data-layer="stairs" class="rm-s-stair" d="M%d,%d L%d,%d"/>'%((i,k)+l))
st('south-shore','stair-auction',[(1254,y,1266,y) for y in range(1436,1457,5)])
st('residential','stair-square',[(x,1653,x,1674) for x in(303,307,311)])
st('residential','stair-way',[(x,1652,x,1676) for x in(258,262,266,270)])
st('residential','stair-way-far',[(x,1652,x,1676) for x in(209,213,217,221)])
for i,y0,y1 in(('north',1597,1628),('south',1700,1731)):
    add('residential','<path id="mound-%s" data-layer="landmarks" class="rm-s-detail" d="M283,%d C262,%d 250,%d 250,%d C250,%d 262,%d 283,%d"/>'%(i,y0,y0,y0+6,(y0+y1)//2,y1-6,y1,y1))
t=(R/'scratch/decor-base.svg').read_text()
for a,l in out.items():
    t,c=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(l)+'\n',t); assert c==1
(R/'out/decor.svg').write_text(t)
