import re
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
MX=lambda P:[(2048-x,y) for x,y in P]
MY=lambda P:[(x,1824-y) for x,y in P]
els=[]  # (area,layer,cls,pts,closed,extra,ledge)
def add(area,pts,layer='walls',cls='rm-s-wall_built',closed=False,extra='',ledge=False): els.append([area,layer,cls,pts,closed,extra,ledge])
def quads(name,pts,mirror='xy',**k):
    # name: function (n/s, w/e) -> area
    for sy in ('n','s') if 'y' in mirror else ('n',):
        for sx in ('w','e') if 'x' in mirror else ('w',):
            P=pts
            if sy=='s': P=MY(P)
            if sx=='e': P=MX(P)
            add(name(sy,sx),P,**k)
corner=lambda a,b:f'hall-{a}{b}'
arm=lambda a,b:f'ramp-hall-{a}{b}'
side=lambda a,b:'hall-west' if b=='w' else 'hall-east'
small=lambda a,b:'rooms-west' if b=='w' else 'rooms-east'
mid=lambda a,b:'hall-middle'
# corner halls
quads(corner,[(627,797),(627,783),(614,783),(614,758),(602,746),(538,746),(525,733),(525,579),(563,541),(717,541),(730,554),(730,618),(742,630),(768,630)])
quads(corner,[(653,797),(653,783),(666,783),(666,694),(678,682),(768,682)])
quads(corner,[(768,630),(768,638)]); quads(corner,[(768,674),(768,682)])
quads(corner,[(730,592),(684,592)],ledge=True)
quads(corner,[(576,746),(576,702)],ledge=True)
quads(corner,[(613,704),(613,655),(638,629),(688,629)],ledge=True)
# ramp halls
for sx in 'we':
    f=(lambda P:P) if sx=='w' else MX
    add('ramp-hall-n'+sx,f([(768,630),(858,630),(870,618),(870,530),(922,530),(922,618),(934,630),(1024,630)]))
    add('ramp-hall-s'+sx,f([(768,1194),(858,1194),(870,1206),(870,1297)]))
    add('ramp-hall-s'+sx,f([(922,1297),(922,1206),(934,1194),(1024,1194)]))
L=[(768,682),(782,682),(794,694),(794,733),(819,758),(870,758),(870,784),(880,784),(880,821)]
R=[(1024,682),(1010,682),(998,694),(998,733),(973,758),(922,758),(922,784),(912,784),(912,821)]
quads(arm,L); quads(arm,R)
quads(arm,[(870,676),(870,758)],ledge=True); quads(arm,[(922,676),(922,758)],ledge=True)
for y0,y1 in ((630,638),(674,682),(1142,1150),(1186,1194)): add('ramp-hall-nw' if y0<900 else 'ramp-hall-sw',[(1024,y0),(1024,y1)])
# west and east halls
for b,f in (('w',lambda P:P),('e',MX)):
    o=[(627,797),(550,797),(525,822)]
    add(side('',b),f(o+MY(o)[::-1]))
    rim=[(655,862),(612,862),(597,868),(590,885)]
    add(side('',b),f(rim+MY(rim)[::-1]),ledge=True)
    foot=[(655,875),(614,875),(603,886)]
    add(side('',b),f(foot+MY(foot)[::-1]),layer='walls-hidden')
    BALC=rim+MY(rim)[::-1]
    add(side('',b),f(BALC),layer='floor-L1',cls='rm-f-floor_built',closed=True)
quads(side,[(653,797),(669,797),(669,862),(655,862)])
room=[(758,899),(758,883),(730,883),(730,864),(746,864),(746,851),(755,845),(755,826),(746,820),(746,806),(733,806),(730,797),(704,797),(701,806),(688,806),(688,822),(682,828),(682,842),(688,848),(688,864),(704,864),(704,883),(676,883),(676,899),(655,899),(655,862)]
quads(small,[(770,899)]+room)
quads(mid,[(770,899),(770,834),(794,834),(806,821),(880,821)])
quads(mid,[(912,821),(1024,821)],mirror='y')
for i in (-1,-2): els[i][3]=[(912,els[i][3][0][1]),(1136,els[i][3][0][1])]
# shaft chambers
outer=[(864,1297),(864,1388),(852,1388),(822,1443),(864,1517),(928,1517),(970,1443),(940,1388),(928,1388),(928,1297)]
pl=[(882,1400),(882,1429),(873,1440),(871,1452),(876,1465),(887,1473),(896,1475),(905,1473),(916,1465),(921,1452),(919,1440),(910,1429),(910,1400)]
rim=[(910,1400),(928,1412),(944,1443),(915,1494),(877,1494),(848,1443),(864,1412),(882,1400)]
for a,f in (('chamber-west',lambda P:P),('chamber-east',MX)):
    add(a,f([(878,1297)]+outer+[(914,1297)]))
    for sp in ([(836,1417),(856,1428)],[(843,1480),(863,1469)],[(896,1517),(896,1494)],[(949,1480),(929,1469)],[(956,1417),(936,1428)]): add(a,f(sp))
    add(a,f(pl+rim[1:-1]),closed=True,extra=' data-pit="1"')
    add(a,f(pl),layer='floor-L1',cls='rm-f-floor_built',closed=True)
# floors
F={}
def fl(name,P): F.setdefault(name,[]).append(Polygon(P).buffer(0))
def fq(name,P):
    for sy in 'ns':
        for sx in 'we':
            Q=P if sy=='n' else MY(P); Q=Q if sx=='w' else MX(Q); fl(name(sy,sx),Q)
fq(corner,[(627,797),(627,783),(614,783),(614,758),(602,746),(538,746),(525,733),(525,579),(563,541),(717,541),(730,554),(730,618),(742,630),(768,630),(768,682),(678,682),(666,694),(666,783),(653,783),(653,797)])
top=[(768,630),(858,630),(870,618),(870,530),(922,530),(922,618),(934,630),(1024,630)]
bot=L+R[::-1]
fq(arm,top+bot[::-1])
for x in (870,1126):
  for a in ('ramp-hall-sw' if x<1000 else 'ramp-hall-se',): fl(a,[(x,1280),(x+52,1280),(x+52,1297),(x,1297)])
for b,f in (('w',lambda P:P),('e',MX)):
    h=[(627,797),(550,797),(525,822)]; e=[(653,797),(669,797),(669,862),(655,862)]
    fl(side('',b),f(h+MY(h)[::-1]+MY(e)+e[::-1]))
    r=[(770,899)]+room[:-1]
    fl(small('',b),f(r+MY(r)[::-1]))
m=[(770,899),(770,834),(794,834),(806,821)]; q=m+MX(m)[::-1]
fl('hall-middle',q+MY(q)[::-1])
hole=Polygon(rim)
for a,f in (('chamber-west',lambda P:P),('chamber-east',MX)): F[a]=[Polygon(f(outer)).difference(Polygon(f(rim)))]
whole=unary_union([g for v in F.values() for g in v]).buffer(0)
print('floor',whole.geom_type,whole.area/40.96,'yalm2')
d='';G=[whole] if whole.geom_type=='Polygon' else whole.geoms
for g in G:
    for i,r in enumerate([g.exterior]+list(g.interiors)):
        c=list(r.simplify(0.01).coords)[:-1]
        if (r.is_ccw)==(i>0): c=c
        else: c=c[::-1]
        d+='M'+' L'.join(f'{round(x)},{round(y)}' for x,y in c)+' Z '
# ids from the traced lines
T={}
for m_ in re.finditer(r'<path id="(wall-t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    T[m_[1]]=LineString([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m_[2])])
pairs=[]
for i,e in enumerate(els):
    if e[1]!='walls' or e[4]: continue
    l=LineString(e[3]); 
    for t,g in T.items():
        if g.distance(l)<9:
            pairs.append((g.intersection(l.buffer(9)).length,i,t))
ids={};used=set()
for s,i,t in sorted(pairs,reverse=True):
    if i in ids or t in used or s<.4*min(T[t].length,LineString(els[i][3]).length): continue
    ids[i]=t; used.add(t)
names={'hall-nw':'Northwest hall','hall-ne':'Northeast hall','hall-sw':'Southwest hall','hall-se':'Southeast hall','ramp-hall-nw':'North ramp hall, west','ramp-hall-ne':'North ramp hall, east','ramp-hall-sw':'South ramp hall, west','ramp-hall-se':'South ramp hall, east','hall-west':'West hall','hall-east':'East hall','rooms-west':'Small rooms, west','rooms-east':'Small rooms, east','hall-middle':'Middle hall','chamber-west':'West shaft chamber','chamber-east':'East shaft chamber'}
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
out=[head,'<g id="floors" data-name="Floor of all halls">',f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{d.strip()}"/>','</g>']
nw=nl=nf=0; nf=1
for a,n in names.items():
    out.append(f'<g id="{a}" data-name="{n}">')
    for i,(ar,la,cl,P,cz,ex,led) in enumerate(els):
        if ar!=a: continue
        if la.startswith('floor'): nf+=1; id_=f'floor-{nf}'
        elif i in ids: id_=ids[i].replace('wall-','ledge-') if led else ids[i]
        elif led: nl+=1; id_=f'ledge-{nl}'
        else: nw+=1; id_=f'wall-{nw}'
        out.append(f'<path id="{id_}" class="{cl}" data-layer="{la}"{ex} d="M'+' L'.join(f'{x},{y}' for x,y in P)+(' Z' if cz else '')+'"/>')
    out.append('</g>')
open('out/drawing.svg','w').write('\n'.join(out)+'\n</svg>\n')
print(len(els),'elements',len(ids),'traced ids')
