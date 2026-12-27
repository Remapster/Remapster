import sys; sys.path.insert(0,'scratch')
from build import E,H,walls,d
import re
F='class="rm-f-floor_field"'; W='class="rm-s-wall"'
n=[0,0]
def fl(layer,dd,extra=''): n[0]+=1; return f'<path id="floor-{n[0]}" {F} data-layer="{layer}"{extra} d="{dd}"/>'
def wa(p,layer='walls',close=False,extra='',k='wall'): n[1]+=1; return f'<path id="{k}-{n[1]}" {W} data-layer="{layer}"{extra} d="{d(p,close)}"/>'
heap=[(1034,759),(1040,755),(1050,753),(1052,748),(1058,746),(1064,748),(1069,753),(1076,755),(1079,762),(1078,770),(1078,775),(1072,777),(1067,784),(1060,782),(1053,785),(1048,782),(1044,776),(1037,770),(1034,765)]
nalc=[(1031,734),(1040,732),(1047,737),(1056,736),(1062,732),(1068,732)]
salc=[(1048,805),(1053,801),(1060,801),(1064,798),(1069,801),(1073,805),(1078,804)]
g={}
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
M=Polygon(E,[*H,heap]); B=unary_union([box(1048,850,1092,895),box(1148,850,1194,895)])
up=[p for p in M.intersection(B).geoms if p.area>200 and (p.distance(box(1091,860,1092,866))<1 or p.distance(box(1148,860,1149,866))<1)]
up=[Polygon([(round(x),round(y)) for x,y in p.exterior.coords]) for p in up]; low=M.difference(unary_union(up).buffer(.01))
low=max(getattr(low.buffer(-.6),'geoms',[low.buffer(-.6)]),key=lambda p:p.area).buffer(.6,join_style=2,mitre_limit=4).simplify(.3)
def dd(q): return ' '.join(d([(round(x),round(y)) for x,y in r.coords[:-1]],1) for p in getattr(q,'geoms',[q]) if p.area>5 for r in [p.exterior,*p.interiors])
print('upper climbs',[p.bounds for p in up],low.geom_type)
g['tunnels']=[fl('floor-L0',dd(low))]+[
  wa(w[:-1],close=True) if w[0]==w[-1] else wa(w) for w in walls]
g['great-hall']=[wa(heap,close=True),wa(nalc,k='ledge'),wa(salc,k='ledge')]
Wwall=[(1092,922),(1094,923),(1094,917),(1092,914),(1092,904),(1094,899),(1094,891),(1098,882),(1098,873)]
Wh=[(1098,873),(1100,864),(1100,852),(1103,849)]
shA=[(1103,849),(1110,849),(1114,845),(1123,844),(1130,848),(1133,852),(1135,858)]
shB=[(1135,858),(1136,863),(1133,876),(1130,882),(1123,886),(1113,888),(1111,890)]
shC=[(1111,890),(1108,901),(1106,912),(1104,922),(1106,930),(1110,940),(1111,954),(1111,970)]
Wb=[(1111,954),(1103,951),(1097,944),(1095,938),(1095,930),(1092,934)]
Ew=[(1141,871),(1143,881),(1145,888),(1146,893),(1146,938),(1142,947),(1136,952),(1124,954)]
Es=[(1143,881),(1137,885),(1133,892),(1133,902),(1130,911),(1130,920),(1128,932),(1124,944),(1124,954),(1124,970)]
hole=[(1104,849),(1104,845),(1110,839),(1118,838),(1130,838),(1137,843),(1140,850),(1138,855),(1131,862),(1130,867),(1110,867),(1108,864),(1108,857)]
arc=[(1092,857),(1095,857),(1097,852),(1097,844),(1100,838),(1104,830),(1108,827),(1114,825),(1126,825),(1132,826),(1138,831),(1141,839),(1145,846),(1146,855),(1148,857)]
sE=[(1148,871),(1141,871),(1136,872),(1130,884),(1126,896)]
sW=[(1114,896),(1111,890),(1107,877),(1098,873),(1092,871)]
g['mill-chamber']=[
 fl('floor-L0',d(Wwall+Wh[1:]+shA[1:]+shB[1:]+shC[1:-1]+Wb[1:],1)),
 fl('floor-L0',d(Ew[1:]+Es[1:-2][::-1],1)),
 fl('floor-L0',d([(1114,825),(1126,825),(1126,837),(1114,837)],1)),
 fl('floor-L1',dd(unary_union([Polygon(arc+sE+sW,[hole]),*up]))),
 wa(arc),wa(sE),wa(sW),wa(hole,close=True),
 wa(Wwall),wa(shA),wa(shC),wa(Wb),wa(Ew),wa(Es),
 wa([(1114,825),(1114,838)],'walls-hidden'),wa([(1126,825),(1126,838)],'walls-hidden'),
 wa(shB,'walls-hidden')]
g['passages']=[fl('context',d([(896,794),(896,806),(860,806),(860,794)],1)),
 fl('context',d([(1178,832),(1190,832),(1199,864),(1187,864)],1)),
 fl('context',d([(1114,896),(1126,896),(1123,928),(1111,928)],1),' data-covered="yes"')]
s=open('drawing.svg').read(); s=s[:s.rindex('</svg>')]
nm={'tunnels':'Tunnels','great-hall':'Great hall','mill-chamber':'Mill chamber','passages':'Passages'}
for k,v in g.items(): s+=f'<g id="{k}" data-name="{nm[k]}">\n'+'\n'.join(v)+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
