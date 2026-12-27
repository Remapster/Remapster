from PIL import Image
import math,json
im=Image.open('heightmap.tunnels.webp'); print(im.size,im.mode)
import subprocess
def prof(pts):
    a=[str(round(v,2)) for p in pts for v in p]
    o=subprocess.run(['./mgpy','measure.py','at']+a,capture_output=True,text=True).stdout
    r=[]
    for l in o.splitlines():
        t=l.split()
        try: r.append(float(t[2]))
        except: pass
    return r
for name,c,angs in [('N',(925,1245),range(-60,181,15)),('S',(925,1316),range(-180,61,15))]:
    for A in angs:
        th=math.radians(A); pts=[(c[0]+math.cos(th)*d*.5,c[1]+math.sin(th)*d*.5) for d in range(4,72)]
        h=prof(pts)
        if len(h)<len(pts): print(name,A,'short',len(h)); 
        # steepest 1-px (0.62 yalm) and 2.5px (1.56 yalm) falls
        n=len(h)
        s=max(((h[i]-h[i+2],i) for i in range(n-2)),default=0); w=max(((h[i]-h[i+5],i) for i in range(n-5)),default=0)
        i=w[1]; print(name,A,'top',h[0],'end',h[-1],'1px fall %.1f'%s[0],'2.5px fall %.1f (%.0f deg)'%(w[0],math.degrees(math.atan(w[0]/1.56))),'at',tuple(round(v) for v in pts[i]),'to',tuple(round(v) for v in pts[i+5]),'h',h[i],h[i+5])
