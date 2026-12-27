import re
from shapely.geometry import Polygon, box, LineString, Point
from shapely.ops import unary_union, linemerge
from lxml import etree
def U(*a): return unary_union([box(*r) if isinstance(r,tuple) else r for r in a])
OCT=[(-19,-38),(19,-38),(38,-19),(38,19),(19,38),(-19,38),(-38,19),(-38,-19)]
def oc(c,p=OCT): return Polygon([(c[0]+x,c[1]+y) for x,y in p])
# a mouth, as at the north-east corner with the corridor going north; T turns it
M=[(23,-34),(26,-37),(26,-44),(38,-44),(38,-32),(34,-23),(20,-20)]
F=[[(23,-34),(15,-26)],[(34,-23),(26,-15)]]
N=lambda x,y:(x,y); SWw=lambda x,y:(y,x); SEs=lambda x,y:(x,-y); SWs=lambda x,y:(-x,-y); NEe=lambda x,y:(-y,-x); NWw=lambda x,y:(y,-x)
frames=[]
def mouth(c,T,area=None):
    t=lambda p:(c[0]+T(*p)[0],c[1]+T(*p)[1])
    if area: frames.extend((area,[t(p) for p in f]) for f in F)
    return Polygon([t(p) for p in M])
R,S,L1,L2,E=(1024,1216),(1280,1280),(1280,896),(1344,896),(1472,896)
A={}
A['entrance-stairs']=('Entrance stairs',U((538,1242,640,1254),(538,1178,550,1254),(538,1178,614,1190),(602,1114,614,1190),(602,1114,784,1126)))
A['crossing-room']=('Crossing room',U((784,1104,816,1136)))
A['stairs-down']=('Stairs down',U((816,1114,870,1126),(858,1114,870,1152)))
A['north-halls']=('North halls',U((794,1002,806,1104),(784,982,944,1002),(922,938,934,982),(912,918,1136,938),(1114,816,1126,918),(1104,784,1136,816)))
A['west-sewers']=('West sewers',U((730,1126,742,1190),(730,1178,806,1190),(794,1178,806,1254),(794,1242,980,1254),(922,1050,934,1242),(986,938,998,1062),(922,1050,998,1062),(986,986,1126,998),(1114,986,1126,1126),(1072,1050,1114,1062),(1040,1040,1072,1072),(1050,1072,1062,1172),(934,1114,1050,1126)))
A['round-chamber']=('Round chamber',U(oc(R),mouth(R,N,'round-chamber'),mouth(R,SWw,'round-chamber'),mouth(R,SEs,'round-chamber')))
A['east-sewers']=('East sewers',U((1050,1260,1062,1382),(1050,1370,1104,1382),(1104,1360,1136,1392),(1050,1306,1126,1318),(1114,1178,1126,1318),(1114,1178,1318,1190),(1242,1050,1254,1190),(1200,1050,1254,1062),(1168,1040,1200,1072),(1242,1114,1318,1126),(1306,986,1318,1126),(1242,986,1318,998),(1242,940,1254,998),(1306,1190,1318,1236)))
A['southeast-chamber']=('Southeast chamber',U(oc(S),mouth(S,N,'southeast-chamber')))
A['twin-basin-chamber']=('Twin basin chamber',U(oc(L1),oc(L2),(1280,858,1344,934),mouth(L1,SWs,'twin-basin-chamber'),mouth(L2,NEe,'twin-basin-chamber')))
A['east-chamber']=('East chamber',U(oc(E),mouth(E,NWw),(1388,858,1428,870)))
P=[(-6,-19),(6,-19),(19,-6),(19,6),(6,19),(-6,19),(-19,6),(-19,-6)]
B=lambda *r:Polygon([(r[0],r[1]),(r[2],r[1]),(r[2],r[3]),(r[0],r[3])])
pits=[('round-chamber',oc(R,P)),('southeast-chamber',oc(S,P)),
 ('twin-basin-chamber',Polygon([(1306,877),(1274,877),(1261,890),(1261,902),(1274,915),(1306,915)])),
 ('twin-basin-chamber',Polygon([(1318,877),(1350,877),(1363,890),(1363,902),(1350,915),(1318,915)])),
 ('crossing-room',B(784,1104,796,1116)),('crossing-room',B(804,1104,816,1116)),('crossing-room',B(784,1124,816,1136)),
 ('north-halls',B(973,918,979,928)),('north-halls',B(973,934,979,938)),
 ('north-halls',B(1053,918,1059,922)),('north-halls',B(1053,928,1059,938)),
 ('north-halls',B(861,982,867,986)),('north-halls',B(861,992,867,1002))]
ctx=[('entrance-stairs',box(640,1242,676,1254)),('stairs-down',box(858,1152,870,1186))]
allf=unary_union([g for _,g in A.values()])
pu=unary_union([p for _,p in pits]); cu=unary_union([c for _,c in ctx])
assert allf.geom_type=='Polygon'
# traced lines, for their ids
tr={}
for e in etree.parse('walls.svg').iter():
    i=e.get('id') if isinstance(e.tag,str) else None
    if i and i.startswith('wall-t'):
        n=[float(v) for v in re.findall(r'-?\d+\.?\d*',e.get('points') or e.get('d') or '')]
        q=list(zip(n[::2],n[1::2]))
        if len(q)>1: tr[i]=LineString(q)
print(len(tr),'traced')
used=set()
def name(line):
    b=line.buffer(4); c=[(t.intersection(b).length,i) for i,t in tr.items() if i not in used and t.intersection(b).length>.7*t.length]
    if not c: return 'auto'
    i=max(c)[1]; used.add(i); return i
r=lambda v:str(int(round(v)))
def dpoly(g):
    out=''
    for ring in [g.exterior,*g.interiors]:
        out+='M'+' L'.join(f'{r(x)} {r(y)}' for x,y in list(ring.simplify(.01).coords)[:-1])+' Z'
    return out
out={k:[] for k in A}
nf=0
def floor(k,g,layer):
    global nf
    for p in getattr(g,'geoms',[g]):
        nf+=1; out[k].append(f'<path id="floor-{nf}" data-layer="{layer}" class="rm-f-floor_built" d="{dpoly(p)}"/>')
for k,(_,g) in A.items(): floor(k,g.difference(pu),'floor-L0')
for k,c in ctx: floor(k,c,'context')
walls=[]
edge=allf.boundary.difference(cu.boundary.intersection(allf.boundary))
m=linemerge(edge) if edge.geom_type!='LineString' else edge
# cut only at corners, where the wall passes from one area to the next
for l in getattr(m,'geoms',[m]):
    c=list(l.simplify(.01).coords); runs=[]
    for p,q in zip(c,c[1:]):
        k=max(A,key=lambda k:LineString([p,q]).intersection(A[k][1].boundary).length)
        if runs and runs[-1][0]==k: runs[-1][1].append(q)
        else: runs.append((k,[p,q]))
    if len(runs)>1 and c[0]==c[-1] and runs[0][0]==runs[-1][0]:
        k,last=runs.pop(); runs[0]=(k,last+runs[0][1][1:])
    walls+=[(k,LineString(v)) for k,v in runs]
walls.sort(key=lambda w:-w[1].length)
nw=0
def wid(l):
    global nw
    i=name(l)
    if i=='auto': nw+=1; i=f'wall-{nw}'
    return i
for k,p in pits:
    out[k].append(f'<path id="{wid(p.exterior)}" data-layer="walls" data-pit="1" class="rm-s-wall_built" d="{dpoly(p)}"/>')
for k,l in walls+[(a,LineString(f)) for a,f in frames]:
    out[k].append(f'<polyline id="{wid(l)}" data-layer="walls" class="rm-s-wall_built" points="'+' '.join(f'{r(x)},{r(y)}' for x,y in l.coords)+'"/>')
s=open('drawing.svg').read()
body=''.join(f'<g id="{k}" data-name="{A[k][0]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in out.items())
open('out/drawing.svg','w').write(s[:s.rindex('</svg>')]+body+'</svg>\n')
print(len(walls),'walls',nf,'floors')
