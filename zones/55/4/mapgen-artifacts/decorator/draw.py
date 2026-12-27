import re,sys
sys.path.insert(0,'scratch')
from faces import fs
from shapely.geometry import Point,Polygon
import math
out='out/decor.svg'; s=open(out).read()
s=re.sub(r'<(path|line)[^>]* id="(water|stairs)\.[^>]*/>\n?','',s)
seeds={'sea':(1653,1030),'south-bay':(1052,1165),'west-bay':(852,1079),'north-bay':(1128,929),'east-bay':(1221,1184)}
g=re.search(r'id="floor-22"[^>]*? d="([^"]+)"',open('drawing.svg').read()).group(1)
gang=Polygon([tuple(map(float,q)) for q in re.findall(r'([\d.]+),([\d.]+)',g)])
def ring(r):
    p=list(r.coords)[:-1]
    return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in p)+' Z'
def add(area,el):
    global s
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%area,lambda m:m.group(1)+el+'\n',s)
for n,p in seeds.items():
    f=[f for f in fs if f.contains(Point(p))]; assert len(f)==1,(n,len(f)); f=f[0]
    if n=='sea': f=f.union(gang)   # the sea runs on under the gangplank that fades out
    d=' '.join([ring(f.exterior)]+[ring(i) for i in f.interiors])
    print(n,round(f.area),len(f.interiors))
    add('atoll','<path id="water.%s" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%(n,d))
def flight(area,name,c,axis,half,offs):
    ax=math.hypot(*axis); a=(axis[0]/ax,axis[1]/ax); q=(-a[1],a[0]); d=[]
    for o in offs:
        x,y=c[0]+a[0]*o,c[1]+a[1]*o
        d.append('M%.1f,%.1f L%.1f,%.1f'%(x-q[0]*half,y-q[1]*half,x+q[0]*half,y+q[1]*half))
    add(area,'<path id="stairs.%s" data-layer="stairs" class="rm-s-stair" d="%s"/>'%(name,' '.join(d)))
# centres read from the texture crops; offsets run along the ship
N=(0,1);W=(57,55);S=(65,30)
flight('ship-n','ship-n-stern',(1099.5,857),N,3.2,(-8,-4))
flight('ship-n','ship-n-bow-w',(1100.6,883.5),N,3.2,(-4.5,0,4.5))
flight('ship-n','ship-n-bow-e',(1110.5,883.5),N,3.2,(-4.5,0,4.5))
flight('ship-w','ship-w-stern',(806,1128.5),W,3.2,(-8,-4))
flight('ship-w','ship-w-bow-n',(755+540/8,1090+470/8),W,3.8,(-4,0,4))
flight('ship-w','ship-w-bow-s',(755+483/8,1090+530/8),W,3.8,(-4,0,4))
flight('ship-s','ship-s-stern',(1029,1245.5),S,3.2,(-8,-4))
flight('ship-s','ship-s-bow-n',(980+588/8,1215+335/8),S,3.6,(-4,0,4))
flight('ship-s','ship-s-bow-s',(980+552/8,1215+410/8),S,3.6,(-4,0,4))
open(out,'w').write(s)
