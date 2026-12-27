import json,re,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
import heapq
def route_through_array(c,a,b,geometric=True):
    lo=[max(0,min(a[k],b[k])-60) for k in (0,1)]; hi=[max(a[k],b[k])+60 for k in (0,1)]
    c=c[lo[0]:hi[0],lo[1]:hi[1]]; a=(a[0]-lo[0],a[1]-lo[1]); b=(b[0]-lo[0],b[1]-lo[1])
    D={a:0};prev={};h=[(0,a)]
    while h:
        d,u=heapq.heappop(h)
        if u==b:break
        if d>D[u]:continue
        for i in(-1,0,1):
            for j in(-1,0,1):
                v=(u[0]+i,u[1]+j)
                if (i or j) and 0<=v[0]<c.shape[0] and 0<=v[1]<c.shape[1]:
                    e=d+(c[u]+c[v])/2*(i*i+j*j)**.5
                    if e<D.get(v,1e18):D[v]=e;prev[v]=u;heapq.heappush(h,(e,v))
    p=[b]
    while p[-1]!=a:p.append(prev[p[-1]])
    return [(y+lo[0],x+lo[1]) for y,x in p[::-1]],0
from shapely.geometry import LineString
from shapely.ops import unary_union
im=np.asarray(Image.open('views/texture.field-640-480-1420-1320-x2.png').convert('RGB')).astype(float)
road=np.array([158,141,130.])
im=np.dstack([gaussian_filter(im[...,k],1.5) for k in range(3)])
cost=(np.linalg.norm(im-road,axis=2)/15)**2+.3
R=[ # waypoints, px of the x2 crop
[(480,20),(480,250),(530,290),(605,320),(610,412)],
[(610,412),(680,413),(737,460),(745,520),(800,570),(800,675),(800,840),(765,864),(735,865)],
[(610,412),(550,440),(500,480),(420,500),(400,605),(300,620),(260,670),(165,690),(165,780),(220,815),(280,866),(390,866),(416,920)],
[(416,920),(530,925),(560,866),(735,865)],
[(735,865),(750,920),(800,960),(880,990)],
[(416,920),(405,985),(360,1005),(290,1080),(270,1118),(110,1125),(80,1180),(35,1220),(40,1300),(140,1310),(180,1373),(390,1376),(417,1420),(400,1500),(300,1510),(290,1645)],
[(800,675),(900,670),(930,600),(980,541),(1040,550),(1080,607),(1230,606),(1265,548),(1378,543)],
[(1378,543),(1380,430),(1430,400),(1439,270)],
[(1378,543),(1430,550),(1460,605),(1504,640),(1500,780),(1445,820),(1430,915),(1375,950),(1340,995),(1105,990)]]
lines=[]
for w in R:
    p=[]
    for a,b in zip(w,w[1:]):
        s,_=route_through_array(cost,a[::-1],b[::-1],geometric=True); p+=s[(1 if p else 0):]
    p=np.array(p,float)[:,::-1]/2+[640,480]
    q=p.copy()
    for k in (0,1): q[:,k]=gaussian_filter(p[:,k],5,mode='nearest')
    q[0],q[-1]=p[0],p[-1]
    lines.append(LineString(q).simplify(.5))
# drop hooks: buffer all as one shape
g=unary_union([l.buffer(3) for l in lines]).simplify(.4)
def ring(r):
    c=[]
    for x,y in r.coords[:-1]:
        t=f'{round(x)},{round(y)}'
        if not c or c[-1]!=t:c.append(t)
    return 'M'+' L'.join(c)+' Z'
polys=g.geoms if hasattr(g,'geoms') else [g]
roads=[]
for i,p in enumerate(polys,1):
    roads.append(f'<path id="road-{i}" class="rm-f-road" data-layer="decorations" fill-rule="evenodd" d="{" ".join(ring(r) for r in [p.exterior,*p.interiors])}"/>')
print(len(roads),sum(map(len,roads)))
P=lambda pts:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in pts)
L=lambda i,pts,c='rm-s-decoration',layer='decorations',z='':f'<path id="{i}" class="{c}" data-layer="{layer}" d="{P(pts)}{z}"/>'
def smooth(pts,sharp=(),close=False):
    """Catmull-Rom through pts, a corner at each point in sharp"""
    p=[(round(x),round(y)) for x,y in pts]; sh={(round(x),round(y)) for x,y in sharp}
    if close:p=p+[p[0]]; sh.add(p[0])
    o=f'M{p[0][0]},{p[0][1]}'
    for i in range(len(p)-1):
        a,b=p[i],p[i+1]
        z=a if i==0 or a in sh else p[i-1]; n=b if i+2>=len(p) or b in sh else p[i+2]
        c1=[a[k]+(b[k]-z[k])/6 for k in(0,1)]; c2=[b[k]-(n[k]-a[k])/6 for k in(0,1)]
        o+=' C'+' '.join(f'{u:.1f},{v:.1f}' for u,v in(c1,c2,b))
    return o+(' Z' if close else '')
SM=lambda i,pts,c='rm-s-decoration',layer='decorations',sharp=(),close=False:f'<path id="{i}" class="{c}" data-layer="{layer}" d="{smooth(pts,sharp,close)}"/>'
px=lambda pts:[(1060+x/4,760+y/4) for x,y in pts]; mir=lambda pts:[(1120-x,y) for x,y in pts]
half=[(560,200),(535,250),(527,300),(480,332),(480,365),(505,385),(480,415),(440,440),(425,460),(395,460),(370,425),(350,372),(330,450),(335,500),(365,530),(372,580),(360,625),(338,630),(318,575),(295,620),(280,720),(300,745),(325,735),(355,712),(535,712),(545,755),(560,775)]
crag=px(half+mir(half[1:-1])[::-1]); sh=[(560,200),(527,300),(480,332),(480,365),(505,385),(425,460),(350,372),(338,630),(318,575),(355,712),(535,712),(560,775)]; sharp=px(sh+mir(sh)); inn=[(425,460),(430,530),(415,590),(392,632)]
rh=[(740,452),(770,452),(820,466),(870,458),(905,460),(945,472),(1010,468)]
ridge=px(rh+[(1056,480)]+[(x,960-y) for x,y in rh[::-1]])
C='rm-f-paper rm-s-building'
hl=roads+[L('crag-ridge',ridge,C,'landmarks',' Z'),SM('crag-of-dem',crag,C,'landmarks',sharp,True),SM('crag-line-w',px(inn),'rm-s-building','landmarks'),SM('crag-line-e',px(mir(inn)),'rm-s-building','landmarks')]
S=json.load(open('style/stencils.json'))
def st(i,n,x,y,s=1,m=False):
    w,h=S[n]['size_px'];a,b=S[n]['anchor_px']
    f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    return f'<use id="{i}" data-layer="decorations" href="#rm-{n}" x="{f(x-a*s)}" y="{f(y-b*s)}" width="{f(w*s)}" height="{f(h*s)}"{t}/>'
hl+=[st('tree-1','tree',967,672,.93),st('tree-2','tree',1001,666,1.07,True),st('tree-3','tree',802,890),
 st('tree-4','tree',1318,838,.93,True),st('tree-5','tree',1354,876,1.08),st('tree-6','tree',1344,917,.95,True)]
for i,(x,y) in enumerate([(908,773),(890,707),(862,706),(862,986),(833,770),(827,1020),(801,1155),(798,800),(770,1053),(766,899),(738,1055),(735,1152),(832,896),(767,1155)],1):
    y+=5
    hl.append(L(f'mill-{i}',[(x-5,y),(x-4,y-11),(x,y-15),(x+4,y-11),(x+5,y)],'rm-f-paper rm-s-decoration','landmarks',' Z'))
    hl.append(f'<path id="mill-{i}-sails" class="rm-s-decoration" data-layer="landmarks" d="M{x-7},{y-19} L{x+7},{y-5} M{x+7},{y-19} L{x-7},{y-5}"/>')
hills=[SM('hill-c',[(950,857),(955,853),(963,853),(971,861),(976,874)]),
 SM('hill-w',[(689,1001),(691,986),(698,973),(704,969),(717,971),(730,974),(744,984),(750,1000)]),
 SM('hill-n1',[(1229,653),(1233,634),(1244,630),(1257,626),(1267,635)]),
 SM('hill-n2',[(1211,701),(1214,690),(1229,681),(1244,681),(1257,686),(1263,699)]),
 SM('hill-n3',[(1197,743),(1203,728),(1214,719),(1230,728),(1237,741)])]
hills+=[st('rock-7','rock',937,674,.95,True),st('rock-1','rock',927,681),st('rock-2','rock',824,815,1.05),st('rock-3','rock',834,826,.95,True),st('rock-4','rock',949,1602,.9),st('rock-5','rock',679,1182,1,True),st('rock-6','rock',650,1039)]
crys=[(1448,749),(1448,741),(1451,734),(1459,725),(1461,714),(1465,703),(1477,695),(1483,682),(1491,673),(1498,673),(1494,687),(1488,694),(1479,700),(1473,711),(1463,721),(1461,734),(1455,746)]
hl.append(L('crystal-ridge',crys,C,'landmarks',' Z'))
s=open('decor.svg').read()
for g,items in (('highlands',hl),('hills',hills)):
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(items)+'\n',s)
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json')); by={l['id']:l for l in d['labels']}
def ex(z,anchor=None,gap=46,length=84,wrap=320,**lab):
    l=by['exit.zone_line:'+z]
    if anchor:l['anchor']['map']=anchor
    l['arrow'].update(gap=gap,length=length); l['label'].update(lab,wrap=wrap)
ex('z304',offset=[0,-160])
ex('z302',offset=[30,-142],wrap=460)
ex('z300',anchor=[1119,1546],gap=68,offset=[60,118],align='left',valign='middle',wrap=240)
ex('z306',gap=30,length=60,offset=[102,-18])
new=[{"id":"landmark.crag-of-dem","type":"place","anchor":{"map":[1216,914]},"label":{"text":"Crag of Dem","offset":[278,110],"align":"left","valign":"middle"},"leader":{"points":[[84,110]],"shape":"straight","start":"dot"},"note":"gamemap: printed at (1626, 1064)"},
{"id":"region.aulgung-pass","type":"region","anchor":{"map":[1116,1152]},"label":{"text":"Aulgung\nPass","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1116, 1184), on two lines; 32 px higher here, clear of the grid line at 1216"}]
ids={n['id'] for n in new}
d['labels']=[l for l in d['labels'] if l['id'] not in ids]+new
json.dump(d,open('out/labels.json','w'),indent=1)
