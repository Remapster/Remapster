"""Builds out/drawing.svg. usage: build.py single|double"""
import re,sys
from shapely.geometry import box,LineString,Point,Polygon
from shapely.ops import unary_union,linemerge
mode=sys.argv[1]; S=mode=='single'
ch=lambda x,y:box(x-29,y-29,x+29,y+29)
E=lambda a,b:a if S else b      # corridor end: on the chamber wall, or where the data has it
D=5   # half a doorway: the 3 px line's square end takes 1.5 px, so about 8 px (5 yalm) stay open
hd=lambda x0,x1,y:box(x0,y-D,x1,y+D)   # doorway along x
vd=lambda x,y0,y1:box(x-D,y0,x+D,y1)
def mir(g): return Polygon([(2048-x,y) for x,y in g.exterior.coords])
def L(*r): return unary_union([box(*q) for q in r])
# name -> (area, geometry, mirrored too)
sp={
'n-corr':('north',box(1012,738,1036,E(803,797)),0),
'n-ch':('north',ch(1024,832),0),
'nw-bend':('north',L((948,820,E(995,989),844),(948,820,972,E(867,861))),1),
'nw-ch':('north',ch(960,896),1),
'w-dead':('west',ch(832,896),1),
'w-bend':('west',L((756,884,E(803,797),908),(756,884,780,E(928,925))),1),
'w-stair':('west',box(756,E(928,931),780,E(995,989)),1),
'w-bend2':('west',L((948,E(925,931),972,972),(E(928,931),948,972,972)),1),
'w-stair2':('west',box(E(864,867),948,E(928,925),972),1),
'w-bend3':('west',L((820,948,E(864,861),972),(820,948,844,E(995,989))),1),
'w-ch1':('west',ch(768,1024),1),'w-ch2':('west',ch(832,1024),1),'w-ch3':('west',ch(896,1024),1),
'w-stair3':('west',box(884,E(1053,1059),908,E(1123,1117)),1),
'w-ch4':('west',ch(896,1152),1),
'w-stair4':('west',box(820,E(1053,1059),844,E(1120,1117)),1),
'w-stair5':('west',box(820,E(1120,1123),844,E(1187,1181)),1),
's-ch1':('south',ch(832,1216),1),
's-bend':('south',L((820,E(1245,1251),844,1292),(820,1268,E(864,861),1292)),1),
's-hall':('south',L((899,1219,957,1341),(E(864,867),1268,E(995,989),1292)),1),
's-ch':('south',ch(1024,1280),0),
'c-stair':('centre',box(1012,E(1184,1187),1036,E(1251,1245)),0),
'c-hall':('centre',L((963,1027,1085,1149),(1012,E(989,995),1036,E(1184,1181))),0),
'c-ch':('centre',ch(1024,960),0),
}
doors=[vd(1024,797,803),hd(989,995,832),vd(960,861,867),vd(960,925,931),hd(925,931,960),hd(861,867,960),vd(832,989,995),
 hd(797,803,1024),hd(861,867,1024),hd(797,803,896),vd(768,925,931),vd(768,989,995),vd(896,1053,1059),vd(896,1117,1123),
 vd(832,1053,1059),vd(832,1117,1123),vd(832,1181,1187),vd(832,1245,1251),hd(861,867,1280),hd(989,995,1280),
 vd(1024,1245,1251),vd(1024,1181,1187),vd(1024,989,995)]
doors+= [mir(d) for d in doors if abs(d.centroid.x-1024)>1]
spaces={}
for n,(a,g,m) in sp.items():
    if not m: spaces[n]=(a,g); continue
    e=n.replace('nw-','ne-') if n[:2]=='nw' else ('e'+n[1:] if n[0]=='w' else n+'-e')
    w=n+'-w' if n[0]=='s' else n
    spaces[w]=(a,g); spaces[e]=({'west':'east'}.get(a,a),mir(g))
allf=unary_union([g for _,g in spaces.values()]+doors)
wallsbase=unary_union(doors)
f=lambda v:str(int(round(v)))
def dp(cs,close=False):
    cs=[(round(x),round(y)) for x,y in cs]
    if close: cs=cs[:-1]
    out=[]
    k=len(cs)
    for i,p in enumerate(cs):          # drop straight-through points
        if (close or 0<i<k-1):
            a,b=cs[i-1],cs[(i+1)%k]
            if (p[0]-a[0])*(b[1]-p[1])==(p[1]-a[1])*(b[0]-p[0]): continue
        out.append(p)
    return 'M'+' L'.join(f'{x},{y}' for x,y in out)+(' Z' if close else '')
names={'north':'North chambers','west':'West chambers and corridors','east':'East chambers and corridors','south':'South halls','centre':'Central hall'}
out=[];wc=0;taken=[]
# one wall set: the boundary of each space less the doorways, then the jambs; shared walls once
used=None;W={a:[] for a in names}
for n,(a,g) in spaces.items():
    b=g.exterior.difference(wallsbase.buffer(0.001,join_style=2))
    if used is not None: b=b.difference(used.buffer(0.01))
    used=b if used is None else used.union(b)
    b=linemerge(b) if b.geom_type!='LineString' else b
    W[a]+= [q for q in getattr(b,'geoms',[b]) if q.length>1]
if not S or True:
    for d in doors:
        solo=[q for q in getattr(d.exterior.intersection(allf.boundary),'geoms',[])]
        for q in solo:
            if q.length>2:
                q=q if q.geom_type=='LineString' else linemerge(q)
                c=q.centroid
                a=min(spaces.values(),key=lambda s:s[1].distance(c))[0]
                if used.buffer(.01).contains(q): continue
                W[a].append(q)
wid=0
for a,t in names.items():
    fl=unary_union([g for b,g in spaces.values() if b==a])
    dd=[d for d in doors if d.distance(fl)<0.01 and not d.within(fl)]
    # a doorway belongs to the first area it touches
    dd=[d for d in dd if not any(d is x for x in taken)]; taken+=dd
    fl=unary_union([fl]+dd)
    d=' '.join(dp(r.coords,True) for p in getattr(fl,'geoms',[fl]) for r in [p.exterior,*p.interiors])
    out.append(f'<g id="{a}" data-name="{t}">')
    out.append(f'<path id="floor-{list(names).index(a)+1}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>'.replace(' fill-rule="evenodd"',''))
    m=linemerge(W[a]) if len(W[a])>1 else W[a][0]
    L_=list(getattr(m,'geoms',[m]))
    if a=='south':
        for x,y in ((832,1216),(1024,1280),(1216,1216)):
            L_+=[LineString([(x-12,y),(x+12,y)]),LineString([(x,y-12),(x,y+12)])]
    for q in L_:
        wid+=1; cl=q.is_ring
        out.append(f'<path id="wall-{wid}" class="rm-s-wall_built" data-layer="walls" d="{dp(q.coords,cl)}"/>')
    out.append('</g>')
s=open('out/drawing.svg').read()
s=re.sub(r'</defs>.*</svg>',lambda m:'</defs>\n'+'\n'.join(out)+'\n</svg>',s,flags=re.S)
open('out/drawing.svg','w').write(s); print(mode,wid,'walls')
