import re,math,subprocess,sys
s=open('drawing.svg').read()
for lid in ['ledge-2','ledge-4','ledge-5','ledge-3']:
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',re.search(r'id="%s"[^>]* d="([^"]+)"'%lid,s).group(1))]
    acc=0;nxt=10
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        L=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/L,(x1-x0)/L
        while nxt<=acc+L:
            t=(nxt-acc)/L;x=x0+t*(x1-x0);y=y0+t*(y1-y0);nxt+=20
            o=subprocess.run(['./mgpy','measure.py','profile']+['%.1f'%v for v in (x-nx*30,y-ny*30,x+nx*30,y+ny*30)]+['--n','12'],capture_output=True,text=True).stdout
            h=[]
            for l in o.splitlines():
                f=l.split()
                if len(f)==4 and f[0][0].isdigit():
                    h.append(None if f[3]=='-' else float(f[3]))
            g=[abs(b-a)/(5/9.6) for a,b in zip(h,h[1:]) if a is not None and b is not None]
            print(lid,round(x),round(y),'max deg',round(math.degrees(math.atan(max(g)))) if g else '-',h,flush=True)
        acc+=L
