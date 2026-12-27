import re,json
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
D=open('drawing.svg').read()
def w(n): 
    d=re.search(r'id="wall-%d"[^>]* d="([^"]+)"'%n,D).group(1)
    return re.findall(r'-?\d+,-?\d+',d)
out={}
def add(a,x): out.setdefault(a,[]).append(x)
def ring(ns): 
    p=[]
    for n in ns:
        for q in w(n):
            if not p or p[-1]!=q: p.append(q)
    return 'M'+' L'.join(p)+' Z'
for i,ns in(('main',range(30,39)),('north',range(39,43))):
    add('cheval-river',f'<path id="water-{i}" data-layer="water" class="rm-f-water" d="{ring(ns)}"/>')
# roads: centre lines read off the texture
R=json.load(open('scratch/roads.json'))
def smooth(p):
    for _ in range(2):
        q=[p[0]]
        for a,b in zip(p,p[1:]):
            q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        p=q+[p[-1]]
    return p
u=unary_union([LineString(smooth(r)).buffer(4,quad_segs=2) for r in R]).simplify(.7)
river=unary_union([Polygon([tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',ring(ns))]) for ns in(range(30,39),range(39,43))]).buffer(2)
u=u.difference(river)
for i,g in enumerate(sorted((g for g in u.geoms if g.area>30),key=lambda g:g.bounds),1):
    d=' '.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in r.coords[:-1])+' Z' for r in [g.exterior,*g.interiors])
    add('field',f'<path id="road-{i}" data-layer="decorations" class="rm-f-road" fill-rule="evenodd" d="{d}"/>')
S=json.load(open('style/stencils.json'))
def st(a,i,k,x,y,s=1,m=0,layer='decorations'):
    W,H=S[k]['size_px'];ax,ay=S[k]['anchor_px']
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    add(a,f'<use id="{i}" data-layer="{layer}" href="#rm-{k}" x="{f(x-ax*s)}" y="{f(y-ay*s)}" width="{f(W*s)}" height="{f(H*s)}"{t}/>')
# city walls of San d'Oria (data where it has them, the game map past that)
for i,d in(('inner-east','M902,572 L902,739 L874,767'),('inner-west','M865,776 L835,806 L731,806 L676,751 L676,572'),('outer','M791,814 L727,814 L676,763'),('west','M777,814 L777,905')):
    add('city-wall',f'<path id="city-{i}" data-layer="landmarks" class="rm-s-building" d="{d}"/>')
add('west-cliffs','<path id="cliff-west" data-layer="decorations" class="rm-s-decoration" d="M791,907 L777,905 L760,909 L742,903 L728,906 L714,911"/>')
add('north-field','<rect id="north-square" data-layer="landmarks" class="rm-f-paper rm-s-building" x="1193" y="615" width="14" height="14"/>')
add('west-cliffs','<rect id="cliff-hut" data-layer="landmarks" class="rm-f-paper rm-s-building" x="914" y="1273" width="13" height="13"/>')
st('field','fort-tower','tower',1044,1084,layer='landmarks')
for i,p in enumerate(json.load(open('scratch/hills.json')),1):
    st(p[4] if len(p)>4 else 'central-hill',f'hill-{i}','hill',*p[:4],layer='landmarks')
T=json.load(open('scratch/trees.json'))
for i,(x,y,s) in enumerate(sorted(T,key=lambda t:t[1]),1): st('field',f'tree-{i}','tree',x,y,s,i%3==0)
o=open('decor.svg').read()
for a,l in out.items():
    o,n=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(l)+'\n',o); assert n==1,a
open('out/decor.svg','w').write(o)
