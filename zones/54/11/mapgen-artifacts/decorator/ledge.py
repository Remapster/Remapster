import sys;sys.path.insert(0,'scratch')
from regions import *
import subprocess,math
for m in re.finditer(r'<path id="(ledge-\d+)"[^>]* d="([^"]*)"',t):
    p=[tuple(map(float,q)) for q in re.findall(r'([\d.]+),([\d.]+)',m[2])]; L=LineString(p)
    # orientation: signed area gives inside; sample normals
    print(m[1],int(L.length))
    for f in (.1,.3,.5,.7,.9):
        a=L.interpolate(max(0,f*L.length-3));b=L.interpolate(min(L.length,f*L.length+3));c=L.interpolate(f*L.length)
        d=math.hypot(b.x-a.x,b.y-a.y); nx,ny=-(b.y-a.y)/d,(b.x-a.x)/d
        q=[(round(c.x+nx*k),round(c.y+ny*k)) for k in (-16,-10,-5,5,10,16)]
        r=subprocess.run(['./mgpy','measure.py','at','--json']+[str(v) for z in q for v in z],capture_output=True,text=True).stdout
        import json
        try: j=json.loads(r); s=re.findall(r'(?:"h"|"height"|"reef")\s*: *(\[?[^,}\]]*)',json.dumps(j)); print('  ',(round(c.x),round(c.y)),'n',(round(nx,1),round(ny,1)),s or r[:300])
        except Exception as e: print(r[:300])
