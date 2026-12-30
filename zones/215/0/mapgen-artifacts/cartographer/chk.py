from lib import *
E={a['id']:a for a in els()}
def D(i):
    o=shapely.Polygon()
    for p,c in E[i]['subs']: o=o.union(shapely.Polygon(p).buffer(0))
    return o
for i,x in(('wall-571',(1247,1109)),('wall-571',(1252,1213)),('wall-518',(1404,1181)),('wall-568',(1208,1145)),('wall-515',(1430.5,1223)),('wall-715',(1439,1222)),('wall-712',(1228,1222)),('wall-570',(1262,976)),('wall-524',(1402,1019))):
    print(i,x,'in wall' if i in E and D(i).contains(shapely.Point(x)) else 'not', 'floor200' if poly(E['floor-200']).contains(shapely.Point(x)) else '')
b=open('scratch/before.svg').read().split('\n');n=open(SVG).read().split('\n')
import difflib
print(sorted({re.search(r'id="([^"]+)',l).group(1) for l in difflib.unified_diff(b,n,n=0,lineterm='') if 'id=' in l}))
