# Tor close-up: height colours with contours, drawn floor pieces tinted, grid, heights as text
import sys,re;sys.path[:0]=['.','scratch']
import numpy as np,shapely,measure
from shapely.geometry import Polygon
from PIL import Image,ImageDraw

S=np.array([[.19,.07,.23],[.27,.35,.86],[.16,.67,.95],[.1,.92,.71],[.5,1,.32],[.9,.9,.15],[1,.6,.15],[.89,.26,.04],[.48,0,0]])
cm=lambda v:np.stack([np.interp(v,np.linspace(0,1,9),S[:,c]) for c in range(3)],-1)
x0,y0,x1,y1=map(float,sys.argv[1:5]);Z=int(sys.argv[5]);lo,hi=float(sys.argv[6]),float(sys.argv[7]);out=sys.argv[8];svg=sys.argv[9] if len(sys.argv)>9 else 'out/drawing.svg'
f,k,o=measure.heights('land',int(x0),int(y0),int(x1),int(y1))
v=np.clip((np.nan_to_num(f,nan=lo)-lo)/(hi-lo),0,1);im=(cm(v)[...,:3]*255);im[~np.isfinite(f)]=(0,0,0)
s=int(round(Z/k));im=Image.fromarray(im.astype('uint8')).resize((f.shape[1]*s,f.shape[0]*s),0);d=ImageDraw.Draw(im)
q=lambda a,b:((a-o[0])*Z,(b-o[1])*Z)
for m in re.finditer(r'<path [^>]*/>',open(svg).read()):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]))
    c='white' if a['data-layer'].startswith('floor') else 'black'
    for r in a['d'].split('M')[1:]:
        p=[tuple(map(float,t.split(','))) for t in re.findall(r'-?[\d.]+,-?[\d.]+',r)]
        if a['d'].strip().endswith('Z'):p.append(p[0])
        if any(x0-9<u<x1+9 and y0-9<t<y1+9 for u,t in p): d.line([q(*t) for t in p],fill=c,width=2)
for g in range(int(x0),int(x1)+1,2 if Z>20 else 5): d.line([q(g,y0),q(g,y0+.4)],fill='red',width=2);d.text(q(g,y0+.4),str(g),fill='red',stroke_width=2,stroke_fill='white')
for g in range(int(y0),int(y1)+1,2 if Z>20 else 5): d.line([q(x0,g),q(x0+.4,g)],fill='red',width=2);d.text(q(x0+.4,g-.2),str(g),fill='red',stroke_width=2,stroke_fill='white')
if Z>20:
    for y in np.arange(y0+.5,y1,1):
        for x in np.arange(x0+1.5,x1,1):
            h=f[int((y-o[1])*k),int((x-o[0])*k)]
            if np.isfinite(h): d.text(q(x-.3,y-.1),f'{h:.1f}',fill='black',stroke_width=1,stroke_fill='white')
im.save(out);print(im.size,k)
