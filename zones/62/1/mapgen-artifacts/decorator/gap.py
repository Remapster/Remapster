import re,math
s=open('drawing.svg').read()
walls=[]
for t in re.findall(r'<path[^>]*>',s):
    if 'rm-s-wall' not in t: continue
    i=re.search(r'id="([^"]*)',t).group(1)
    if i.startswith('ledge'): continue
    d=re.search(r' d="([^"]*)',t).group(1)
    for sub in re.split('(?=M)',d):
        p=[(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+)[, ](-?[\d.]+)',sub)]
        walls+= [(i,a,b) for a,b in zip(p,p[1:])]
T=[(27.7,19.6),(27.7,22.2),(34.2,19.3),(40.6,19.2),(47.1,23.1),(60,24.7),(78,25.9),(54,11.4),(50.5,32.4)]
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];l=dx*dx+dy*dy
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/l)) if l else 0
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
for n,X,Y,f in [("e7",650,860,-1),("b7",246,860,1),("g12",842,1501,-1)]+[("h5",1078,y,1) for y in (667,668,668.5,669)]+[("m6",1654,y,1) for y in (741,740,739.5,739,738)]:
    best={}
    for q in T:
        p=(X+f*.4*(q[0]-44),Y+f*.4*(q[1]-21))
        for i,a,b in walls:
            g=dist(p,a,b)-1.5
            if g<15 and g<best.get(i,(99,))[0]: best[i]=(round(g,2),q)
    print(n,Y,best)
