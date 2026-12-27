import re
s=open('drawing.svg').read()
def pts(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s).group(1)
    return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)]
def arc(p,a,b):
    i,j=p.index(a),p.index(b)
    return p[i:j+1] if i<=j else p[i:]+p[:j+1]
nw=arc(pts('floor-1'),(1008,750),(750,1015))
sw=arc(pts('floor-3'),(750,1041),(1010,1293))
w=arc(pts('wall-t647f6')[::-1],(1010,1293),(1126,1400))
# floor-5 starts at 1299,1042 and closes there: the shore is its tail
f5=pts('floor-5'); se=f5[f5.index((1126,1400)):]+[f5[0]]
ne=arc(pts('floor-2')+[pts('floor-2')[0]],(1299,1015),(1033,762)) 
if ne[-1]!=(1033,750): ne.append((1033,750))
isl=pts('floor-4')
D=lambda p:'M'+' L'.join('%d,%d'%q for q in p)
out='<path id="water.pond" data-layer="water" class="rm-f-pond" fill-rule="evenodd" d="%s Z %s Z"/>\n'%(D(nw+sw+w[1:]+se[1:]+ne),D(isl))
for n,p,z in(('northwest',nw,''),('southwest',sw,''),('southeast',se,''),('northeast',ne,''),('island',isl,' Z')):
    out+='<path id="shore.%s" data-layer="water" class="rm-s-water_edge" d="%s%s"/>\n'%(n,D(p),z)
# canopy stencil 60x56, anchor 30,54; centred on the trunk 1026,1022
out+='<use id="great-tree" data-layer="landmarks" href="#rm-canopy" x="996" y="994" width="60" height="56"/>\n'
o=open('decor.svg').read()
k='<g id="great-cavern" data-name="Great Cavern">\n'
assert k in o
open('out/decor.svg','w').write(o.replace(k,k+out))
print(out)
