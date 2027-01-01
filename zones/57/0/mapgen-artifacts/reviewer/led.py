import re,subprocess,math
t=open('drawing.svg').read()
for m in re.finditer(r'id="(ledge-[^"]+)"[^>]*? d="([^"]+)"',t):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m[2])]
    print(m[1],p[0],p[-1])
    L=[math.dist(a,b) for a,b in zip(p,p[1:])];T=sum(L)
    for f in(.1,.3,.5,.7,.9):
        s=f*T
        for (a,b),l in zip(zip(p,p[1:]),L):
            if s<=l:break
            s-=l
        x=a[0]+(b[0]-a[0])*s/l;y=a[1]+(b[1]-a[1])*s/l
        nx,ny=-(b[1]-a[1])/l,(b[0]-a[0])/l
        o=subprocess.run(['./mgpy','measure.py','profile',*[f'{v:.1f}' for v in(x-nx*16,y-ny*16,x+nx*16,y+ny*16)],'--n','16','--trim','cave'],capture_output=True,text=True).stdout
        h=[]
        for r in o.splitlines():
            w=r.split()
            try:h.append(float(w[-1]))
            except: 
                if w and w[-1]=='-':h.append(None)
        g=[abs(a-b)/.625 for a,b in zip(h,h[1:]) if a is not None and b is not None]
        print('  %d,%d'%(x,y),h, 'max slope %.0f deg'%math.degrees(math.atan(max(g))) if g else o[:300])
