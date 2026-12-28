s=open('scratch/build.py').read()
s=s.replace("s=open('drawing.svg').read()","""import math
def curves(d):
    # each arc as short cubic curves: compose cuts an arc into coarse pieces, a curve into fine ones
    out=[];cur=None
    for c,a in re.findall(r'([MLACZ])([^MLACZ]*)',d):
        v=[float(x) for x in re.findall(r'-?[0-9.]+',a)]
        if c=='A':
            r,_,_,lg,sw,x,y=v; x0,y0=cur
            dx,dy=x-x0,y-y0; q=math.hypot(dx,dy); r=max(r,q/2); h=math.sqrt(max(0,r*r-q*q/4))
            sg=1 if lg!=sw else -1
            cx,cy=(x0+x)/2-sg*h*dy/q,(y0+y)/2+sg*h*dx/q
            t0=math.atan2(y0-cy,x0-cx); t1=math.atan2(y-cy,x-cx); dt=t1-t0
            if sw and dt<0: dt+=2*math.pi
            if not sw and dt>0: dt-=2*math.pi
            n=max(1,math.ceil(abs(dt)/(math.pi/4)-.15)); st=dt/n; k=4/3*math.tan(st/4)*r
            p=(x0,y0)
            for i in range(1,n+1):
                a0=t0+st*(i-1);a1=t0+st*i
                e=(x,y) if i==n else (round(cx+r*math.cos(a1)),round(cy+r*math.sin(a1)))
                c1=(p[0]-k*math.sin(a0),p[1]+k*math.cos(a0)); c2=(e[0]+k*math.sin(a1),e[1]-k*math.cos(a1))
                out.append('C'+' '.join(f'{round(u)},{round(w)}' for u,w in (c1,c2,e))); p=e
            cur=(x,y)
        else:
            out.append(c+a.strip())
            if v: cur=tuple(v[-2:])
    return ' '.join(out)
s=open('drawing.svg').read()""")
s=s.replace("open('out/drawing.svg','w')","body=re.sub(r' d=\"([^\"]*)\"',lambda m:' d=\"'+curves(m[1])+'\"',body)\nopen('out/drawing.svg','w')")
# the quarter over the lower flight is floor of this map, inside the full circle
s=s.replace("L832,1271 L832,1234","").replace(" A55 55 0 0 1 832,1271 L832,1234 '\n 'A18 18 0 1 0 814,1216 C806,1225 787,1225 777,1218 A55 55 0 0 1 780,1198"," A55 55 0 1 1 780,1198")
s=s.replace("f'A55 55 0 1 1 1161,1216 {xSE} A55 55 0 0 1 1253,1175","f'A55 55 0 1 1 1253,1175").replace("f'A55 55 0 0 1 1161,832 {xNE} A55 55 0 0 1 1268,850 Z'","f'A55 55 0 1 1 1268,850 Z {hNE} {hSE}'")
s=s.replace("L966,1082 Z')\neast","L966,1082 Z '+hSW)\neast")
for a in ("f(3,'context',cSW),","f(4,'context',cNE),","f(5,'context',cSE),"): s=s.replace(a,'')
open('scratch/build.py','w').write(s)
