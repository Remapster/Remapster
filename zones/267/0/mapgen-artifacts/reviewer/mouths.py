import re,subprocess
el=[]
for l in open('drawing.svg'):
    m=re.search(r' d="([^"]+)"',l); c=re.search(r'class="([^"]+)"',l); i=re.search(r'id="([^"]+)"',l)
    if m and c and i:
        v=[float(t) for t in re.findall(r'-?\d+\.?\d*',m[1])]; el.append((i[1],c[1],list(zip(v[::2],v[1::2]))))
W={p for i,c,q in el if c=='rm-s-wall' for p in (q[0],q[-1])}
T={}
for i,c,q in el:
    if c=='rm-s-trail':
        for a,b in ((q[0],q[1]),(q[-1],q[-2])):
            if a in W: T[a]=(i,b)
seen=set()
for a in sorted(T):
    if a in seen: continue
    o=[b for b in T if b!=a and b not in seen and abs(a[0]-b[0])+abs(a[1]-b[1])<14]
    if not o: print('single',a,T[a]); continue
    b=min(o,key=lambda b:abs(a[0]-b[0])+abs(a[1]-b[1])); seen|={a,b}
    cx,cy=(a[0]+b[0])/2,(a[1]+b[1])/2
    dx,dy=(a[1]-b[1]),(b[0]-a[0]); n=(dx*dx+dy*dy)**.5; dx/=n;dy/=n
    ix,iy=T[a][1][0]-a[0],T[a][1][1]-a[1]
    if dx*ix+dy*iy<0: dx,dy=-dx,-dy
    r=subprocess.run(['./mgpy','measure.py','profile']+[f'{t:.1f}' for t in (cx+12*dx,cy+12*dy,cx-12*dx,cy-12*dy)]+['--n','12'],capture_output=True,text=True)
    hs=[x.split()[3] for x in r.stdout.splitlines()[2:] if len(x.split())>3]
    print((cx,cy),'in->out',' '.join(hs) or r.stderr[-200:])
