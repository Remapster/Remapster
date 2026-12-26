import re,subprocess,sys
from shapely.geometry import LineString,Polygon,box,Point
from shapely.ops import unary_union
s=open('drawing.svg').read()
P=lambda d:[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
els=re.findall(r'<path id="([^"]+)" class="([^"]+)" data-layer="([^"]+)"[^>]* d="([^"]+)"',s)
D={i:d for i,c,l,d in els}
w=lambda n:P(D['wall-%s'%n])
f=lambda pts:'M'+' L'.join('%d,%d'%p for p in pts)+' Z'
ring=[(0,0),(0,400),(250,470),(500,550),(720,640),(850,695),(930,732)]+w(9)\
 +[(638,1120),(615,1050),(550,970),(430,890),(250,810),(0,740),(0,1640),(250,1560),(430,1470),(550,1390),(612,1310),(636,1245)]\
 +w(10)+w(20)+w(17)[::-1]+w(16)+[(1126,735),(1205,697),(1335,640),(1550,560),(1800,470),(2048,400),(2048,0)]
islet=[(926,875),(931,872),(936,875),(935,881),(929,882)]
sea=f(ring)+' '+' '.join(f(w(n)) for n in (28,29,30,31,32,33,34,35))+' '+f(islet)
main=Polygon(ring); print('valid',main.is_valid)
out=[]
add=lambda area,x:out.append((area,x))
W='<path id="%s" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="%s"/>'
add('coast',W%('water.sea',sea)); add('south-beach',W%('water.southwest',f(w(12)))); add('south-beach',W%('water.southeast',f(w(13))))
add('coast','<path id="islet.northwest" data-layer="decorations" data-unreached="1" class="rm-s-decoration" d="%s"/>'%f(islet))
SZ={'mountain':(120,80,60,78),'hill':(36,34,18,32),'palm':(48,52,24,50)}
def use(area,i,k,x,y,sc=1,m=0,layer='decorations'):
    a,b,c,d=(v*sc for v in SZ[k])
    t=' transform="translate(%g 0) scale(-1 1)"'%(2*x) if m else ''
    add(area,'<use id="%s" data-layer="%s" href="#rm-%s" x="%g" y="%g" width="%g" height="%g"%s/>'%(i,layer,k,round(x-c,1),round(y-d,1),round(a,1),round(b,1),t))
L='landmarks'
use('hollows-north','mt-tokopekko','mountain',1010,1164,1.05,0,L)
for n,(x,y,q,m) in enumerate([(942,1136,1.05,0),(1080,1130,1,1),(1112,1140,1.1,0),(1090,1154,.95,0)],1): use('hollows-north','mt-tokopekko.foothill-%d'%n,'hill',x,y,q,m,L)
use('hollows-west','hill.south','hill',984,1232,1.1,0,L); use('hollows-west','hill.south-2','hill',1004,1240,.95,1,L)
add('pier','<path id="stairs.pier" data-layer="stairs" class="rm-s-stair" d="M983,944 L999,944"/>')
lines=unary_union([LineString(P(q)) for i,c,l,d in els if 'wall' in l for q in d.split('M') if len(P(q))>1])
floors=unary_union([Polygon(P(d.split('Z')[0])).buffer(0) for i,c,l,d in els if l.startswith('floor')])
water=unary_union([main.buffer(0),Polygon(w(12)).buffer(0),Polygon(w(13)).buffer(0)])
bad=unary_union([lines.buffer(2),floors,water])
want=[(930,962),(905,985),(952,985),(860,1005),(815,1030),(840,1045),(850,1085),(825,1255),(845,1290),(885,1300),(1150,1000),(1185,1005),(1215,1000),(1175,1035),(1160,1140),(1190,1200),(1215,1265),(1240,1285),(1180,1300),(1165,1330),(1190,1335),(1120,1320),(835,1240)]
done=[]
for n,(x0,y0) in enumerate(want):
    q=[1,1.08,.92,1.05,.95][n%5]; best=None
    for x in range(int(x0)-34,int(x0)+35,2):
        for y in range(int(y0)-34,int(y0)+35,2):
            t=unary_union([box(x-20*q,y-44*q,x+20*q,y-26*q),box(x-3,y-44*q,x+4,y)])
            if any(((x-a)**2+(y-b)**2)**.5<32 for a,b in done): continue
            c=t.intersection(bad).area+((x-x0)**2+(y-y0)**2)**.5*.35
            if t.intersection(bad).area<6 and (best is None or c<best[0]): best=(c,x,y)
    if not best: print('no palm',x0,y0); continue
    _,x,y=best; done.append((x,y))
    area='hollows-north' if y<1070 and 900<x<1160 else 'hollows-west' if x<900 else 'hollows-east' if y<1290 or x>1140 else 'hollows-south'
    use(area,'palm.%d'%(n+1),'palm',x,y,q,n%2)
print(done)
base=open('decor.svg').read()
for a,x in out: base=re.sub(r'(<g id="%s"[^>]*>\n)((?:(?!</g>).)*)</g>'%a,lambda m:m[1]+m[2]+x+'\n</g>',base,flags=re.S)
open('out/decor.svg','w').write(base)
