import re,math
from shapely.geometry import LineString,Polygon,box
from shapely import affinity
d=open('drawing.svg').read()
W={}
for m in re.finditer(r'<path ([^>]*)/>',d):
    a=m[1]; i=re.search(r'id="([^"]+)"',a)[1]
    if not re.match('wall|ledge',i): continue
    for k,sub in enumerate(re.search(r' d="([^"]+)"',a)[1].split('M')[1:]):
        pts=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if 'Z' in sub: pts.append(pts[0])
        W[i+('' if k==0 else f'#{k}')]=LineString(pts)
def near(name,g):
    r=sorted((round(g.distance(l)-1.5,1),i) for i,l in W.items())[:5]; print(name,r)
def rep(tag,s):
    print('==',tag)
    for m in re.finditer(r'<use id="([^"]+)"[^>]*x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"(?: transform="rotate\(([-\d.]+) ([\d.]+) ([\d.]+)\)")?',s):
        x,y,w,h=map(float,m.groups()[1:5]); g=box(x,y,x+w,y+h)
        if m[6]: 
            K=h/40; g=box(x+8*K,y+h/2-10.5*K,x+w-8*K,y+h/2+10.5*K); g=affinity.rotate(g,float(m[6]),origin=(float(m[7]),float(m[8])))
        near(m[1],g)
rep('now',open('out/decor.svg').read())
rep('remark','''
<use id="two-way.ne" x="1280" y="422" width="56" height="20" transform="rotate(96 1308 432)"/>
<use id="two-way.mid" x="1046" y="1115" width="56" height="20" transform="rotate(28 1074 1125)"/>
<use id="two-way.east" x="1167" y="1049" width="56" height="20" transform="rotate(12 1195 1059)"/>''')
