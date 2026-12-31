import re
from shapely.geometry import LineString,Polygon
def pts(d):
    # absolute M/L/Q/C/H/V/Z flattened
    t=re.findall(r'[A-Za-z]|-?[\d.]+',d);i=0;c=(0,0);out=[];cur=[];cmd=''
    def n():
        nonlocal i; v=float(t[i]); i+=1; return v
    while i<len(t):
        if t[i].isalpha(): cmd=t[i]; i+=1
        if cmd in 'Zz':
            cur.append(cur[0]); continue
        if cmd=='M':
            if len(cur)>1: out.append(cur)
            c=(n(),n()); cur=[c]; cmd='L'; continue
        if cmd=='L': c=(n(),n()); cur.append(c)
        elif cmd=='H': c=(n(),c[1]); cur.append(c)
        elif cmd=='V': c=(c[0],n()); cur.append(c)
        elif cmd in 'QC':
            k=2 if cmd=='Q' else 3; q=[c]+[(n(),n()) for _ in range(k)]
            for a in range(1,9):
                w=a/8; r=q
                while len(r)>1: r=[((1-w)*x[0]+w*y[0],(1-w)*x[1]+w*y[1]) for x,y in zip(r,r[1:])]
                cur.append(r[0])
            c=q[-1]
        else: raise SystemExit('cmd '+cmd)
    if len(cur)>1: out.append(cur)
    return out
walls=[]
for m in re.finditer(r'<path\b[^>]*>',open('drawing.svg').read()):
    e=m[0]
    if 'rm-s-' not in e: continue
    d=re.search(r'\sd="([^"]*)"',e)[1]; I=re.search(r'id="([^"]*)"',e)[1]
    cl=re.search(r'rm-s-(\w+)',e)[1]
    for q in pts(d): walls.append((I,cl,LineString(q)))
dec=open('out/decor.svg').read()
black=[(re.search(r'id="([^"]*)"',e)[1],LineString(pts(re.search(r'\sd="([^"]*)"',e)[1])[0])) for e in re.findall(r'<path id="(?:black|gate)[^>]*>',dec)]
st=open('style/stencils/tower-beaucedine.svg').read()
o=pts(re.search(r'<path class="rm-f-floor_built rm-s-step" d="([^"]*)"',st)[1])[0]
for m in re.finditer(r'<use id="(tower-\d)".*? x="([\d.]+)" y="([\d.]+)"',dec):
    P=Polygon([(x+float(m[2]),y+float(m[3])) for x,y in o])
    w=sorted((round(P.distance(l)-1-(1.5 if c=='wall' else 1),1),i,c) for i,c,l in walls)[:3]
    b=min((round(P.distance(l)-2.25,1),i) for i,l in black)
    print(m[1],[round(v,1) for v in P.bounds],'gap ink to ink:',w,'black:',b)
