import sys;sys.path.insert(0,'scratch')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from chk import *
from shapely.ops import unary_union
ws=unary_union([LineString([tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',m[1])]+([tuple(map(int,re.findall(r'\d+,\d+',m[1])[0].split(',')))] if 'Z' in m[1] else [])) for m in re.finditer(r'<path id="wall[^>]*? d="([^"]+)"',s)])
B=ws.buffer(13);n=0;im=Image.open('views/map-200-520-1800-1760-x1.png').convert('RGB').resize((3200,2480));d=ImageDraw.Draw(im);tot=0
for m in re.finditer(r'<path id="([^"]+)"[^>]*? data-trace="ravine"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    l=LineString([tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',m[2])]);r=l.difference(B)
    for g in getattr(r,'geoms',[r]):
        if g.length<14:continue
        q=g.interpolate(g.length/2)
        if not(220<q.x<1780 and 560<q.y<1760):continue
        a=across(g,5);dr=float(np.nanmedian(a)) if len(a) else 0
        d.line([((x-200)*2,(y-520)*2) for x,y in g.coords],fill=(220,0,220) if dr>6 else (0,90,230),width=4);n+=1
        if dr>6:print(m[1],round(g.length),(round(q.x),round(q.y)),round(dr,1))
im.save('scratch/dropped.png');print(n)
