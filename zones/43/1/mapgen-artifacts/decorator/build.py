import re,json,subprocess,sys
t=open('drawing.svg').read()
def P(i,rev=False,a=None,b=None):
    d=re.search(r'id="%s"[^>]*? d="([^"]*)"'%re.escape(i),t).group(1)
    p=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',d)]
    if a: p=p[p.index(a):]
    if b: p=p[:p.index(b)+1]
    return p[::-1] if rev else p
r=[]
r+=P('wall-t96fa5.1')+[(731,986),(745,986)]+P('wall-10')+P('wall-t340b0.1')+P('wall-tbc33e.1')+P('wall-t490b6.2')+P('wall-tddd14.1',True)
r+=P('wall-t3c27a.1',True)+P('wall-tc052f.1',True)+P('wall-12',True)
r+=P('wall-t93b82.1',True)+P('wall-t490b6.3')+P('wall-tbc33e.2')
r+=P('wall-t490b6.1',True,(885,1003),(1147,1120))+P('wall-t56098.1')+[(849,998)]
r+=P('wall-tee829.2',True,(758,1005),(849,1005))+P('wall-t68f59.1')+P('wall-t1e0aa.1')+P('wall-t90857.2')
o=[]
for p in r:
    if not o or o[-1]!=p:o.append(p)
from shapely.geometry import Polygon
g=Polygon(o);print(len(o),g.is_valid,g.area)
river='<path id="water-river" class="rm-f-water" data-layer="water" d="M'+' L'.join('%d,%d'%p for p in o)+' Z"/>'
def pond(n,d):
    p=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',d)]
    m=[((p[i][0]+p[(i+1)%len(p)][0])/2,(p[i][1]+p[(i+1)%len(p)][1])/2) for i in range(len(p))]
    cx=sum(q[0] for q in p)/len(p);cy=sum(q[1] for q in p)/len(p)
    z=lambda q:'%.0f,%.0f'%(cx+(q[0]-cx)*1.02,cy+(q[1]-cy)*1.02)
    d='M'+z(m[-1])+''.join(' Q%s %s'%(z(p[i]),z(m[i])) for i in range(len(p)))+' Z'
    return ['<path id="water-pond-%s" class="rm-f-pond" data-layer="water" d="%s"/>'%(n,d),'<path id="pond-edge-%s" class="rm-s-water_edge" data-layer="decorations" d="%s"/>'%(n,d)]
val=pond('north','M819,682 L819,674 L811,670 L801,673 L800,688 L811,690 Z')+pond('south','M754,1301 L750,1300 L744,1293 L736,1295 L735,1308 L743,1313 L754,1310 Z')
def st(name,i,x,y,s=1,m=False):
    S=json.load(open('style/stencils.json'))[name];w,h=[v*s for v in S['size_px']];ax,ay=[v*s for v in S['anchor_px']]
    tr=' transform="translate(%d 0) scale(-1 1)"'%(2*x) if m else ''
    return '<use id="%s" data-layer="decorations" href="#rm-%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f"%s/>'%(i,name,x-ax,y-ay,w,h,tr)
val+=[st('rock','rock-1',907,1280),st('rock','rock-2',1267,1217,1.08),st('rock','rock-3',1155,965,1,True)]
for k,(x,y,s,m) in enumerate([(1066,1228,1,0),(1102,1256,.94,1),(1080,1286,1.07,1),(1050,1304,.95,0),(1094,1324,1,0),(1076,1362,1.05,1)],1): val.append(st('tree','tree-%d'%k,x,y,s,m))
f='out/decor.svg';s=subprocess.check_output(['git','show','HEAD:decor.svg'],text=True) if 0 else open('previous/decor.svg').read()
for a,l in(('river',[river]),('valleys',val)):
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(l)+'\n',s)
open(f,'w').write(s)
