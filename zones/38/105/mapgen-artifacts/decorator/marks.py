import json,re,math
r=json.load(open('decorator.feedback.json'))['remarks'][1]['text']
want=[(int(a),int(b),int(c),int(d),bool(m)) for a,b,c,d,m in re.findall(r'\((\d+), (\d+)\) (\d), (\d+)( m)?',r)]
d=open('drawing.svg').read();P=[]
for q in re.findall(r'id="floor-\d"[^>]*? d="([^"]*)"',d): P.append([tuple(map(int,z.split(','))) for z in re.findall(r'\d+,\d+',q)])
def ds(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1];u=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/(vx*vx+vy*vy)));return math.hypot(p[0]-a[0]-u*vx,p[1]-a[1]-u*vy)
A={1:(46.3,32.9),2:(31.8,46.6),3:(29.8,55.5),4:(23.3,65.2)}
got=[]
for l in re.findall(r'<use id="mesh.*',open('out/decor.svg').read()):
    k=int(re.search(r'edge-(\d)',l)[1]);x,y=[float(re.search(rf' {c}="([\d.]+)"',l)[1]) for c in 'xy']
    a,cx,cy=map(int,re.search(r'rotate\((\d+) (\d+) (\d+)\)',l).groups());m='scale(-1' in l
    assert abs(x+A[k][0]-cx)<.2 and abs(y+A[k][1]-cy)<.2
    got.append((cx,cy,k,a,m))
print(len(want),len(got),'differences',set(want)^set(got))
for g in got:print(g,'foot to edge %.1f'%min(ds(g[:2],a,b) for q in P for a,b in zip(q,q[1:]+q[:1])))
