# overlay of traced (or drawn) lines with ids: ov.py traced|drawing x0 y0 x1 y1 zoom maptype layer out
import sys,subprocess,re,glob,os
from PIL import Image,ImageDraw,ImageFont
import xml.etree.ElementTree as ET
src,x0,y0,x1,y1,z,mt,lay,out=sys.argv[1:10]
x0,y0,x1,y1,z=map(int,(x0,y0,x1,y1,z))
r=subprocess.run(['./xi','crop','241','0',f'{x0},{y0}',f'{x1},{y1}','--zoom',str(z),'--maps',mt],capture_output=True,text=True)
p=[l.split()[0] for l in r.stdout.splitlines() if l.startswith('/')][-1]
im=Image.open(p).convert('RGB'); d=ImageDraw.Draw(im); 
cols=['#ff40ff','#40ffff','#ffff40','#ff8040','#80ff60','#ff6080','#60a0ff','#ffffff']
root=ET.parse('walls.svg' if src=='traced' else 'out/drawing.svg').getroot()
try:f=ImageFont.truetype('DejaVuSans.ttf',12)
except Exception:f=ImageFont.load_default()
n=0
for g in root.iter():
    t=g.tag.split('}')[-1]
    if t not in('polyline','polygon','line','path'):continue
    L=g.get('data-layer') or ''
    if src=='traced' and lay!='all' and lay not in (L+' '+(g.get('data-also') or '')+' '+str(g.attrib)):continue
    if src!='traced' and lay!='all' and lay not in L:continue
    s=g.get('points') or g.get('d') or ''
    if t=='line':s=f"{g.get('x1')} {g.get('y1')} {g.get('x2')} {g.get('y2')}"
    subs=[q for q in re.split('[Mm]',s) if q.strip()]
    for q in subs:
        v=list(map(float,re.findall(r'-?\d+\.?\d*',q)));P=[((v[i]-x0)*z,(v[i+1]-y0)*z) for i in range(0,len(v)-1,2)]
        if 'Z' in q or 'z' in q or t=='polygon':P.append(P[0])
        if max(a for a,b in P)<0 or min(a for a,b in P)>im.width or max(b for a,b in P)<0 or min(b for a,b in P)>im.height:continue
        c=cols[n%8];n+=1
        d.line(P,fill=c,width=2)
        ins=[k for k in P if 5<k[0]<im.width-50 and 5<k[1]<im.height-14]
        if ins:
            m=ins[len(ins)//2];d.text((m[0]+3,m[1]+1),(g.get('id') or '').replace('wall-',''),fill=c,font=f,stroke_width=2,stroke_fill='black')
im.save(out)
