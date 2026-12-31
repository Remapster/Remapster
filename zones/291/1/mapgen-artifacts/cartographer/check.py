import re,subprocess
from shapely.geometry import LineString
from shapely.ops import unary_union
def load(s):
    d={}
    for t in re.findall(r'<polyline[^>]*>',s):
        if '"walls"' not in t: continue
        d[re.search('id="([^"]*)',t)[1]]=('L' if 'data-landing' in t else 'e' if 'water' in t else 'W',LineString([tuple(map(float,q.split(','))) for q in re.search('points="([^"]*)',t)[1].split()]))
    return d
o=load(subprocess.run(['git','show','HEAD:out/drawing.svg'],capture_output=True,text=True).stdout); n=load(open('out/drawing.svg').read())
O=unary_union([g for c,g in o.values()]);N=unary_union([g for c,g in n.values()])
print('gone',[(round(g.length,1),g.bounds) for g in getattr(O.difference(N.buffer(.3)),'geoms',[O.difference(N.buffer(.3))])])
print('new',[(round(g.length,1),g.bounds) for g in getattr(N.difference(O.buffer(.3)),'geoms',[N.difference(O.buffer(.3))])])
k=list(n)
for i in range(len(k)):
    if n[k[i]][1].is_simple is False: print('not simple',k[i])
    for j in range(i): 
        l=n[k[i]][1].intersection(n[k[j]][1]).length
        if l>0: print('double',k[i],k[j],l)
for a,(c,g) in n.items():
    if c!='W': print(c,a,g.coords[0],g.coords[-1])
