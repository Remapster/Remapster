# overlay remark lines (cyan), stops (yellow unseen / orange drop), drawing (magenta) on texture: x0 y0 x1 y1 zoom out
import sys,json,re,subprocess
sys.path.insert(0,'scratch')
from lines import L
from PIL import Image,ImageDraw
x0,y0,x1,y1,z=map(int,sys.argv[1:6]); out=sys.argv[6]; m=sys.argv[7] if len(sys.argv)>7 else 'texture'
r=subprocess.run(['./xi','crop','291','1',f'{x0},{y0}',f'{x1},{y1}','--zoom',str(z),'--maps',m],capture_output=True,text=True).stdout
p=[l for l in r.splitlines() if '.png' in l][-1].split('.png')[0]+'.png'
im=Image.open(p).convert('RGB'); d=ImageDraw.Draw(im); T=lambda q:[((a-x0)*z,(b-y0)*z) for a,b in q]
for t in re.findall(r'<polyline[^>]*>',open('out/drawing.svg').read()):
    d.line(T([tuple(map(float,s.split(','))) for s in re.search(r'points="([^"]*)"',t)[1].split()]),fill=(255,0,255),width=2)
for f in json.load(open('stops.geojson'))['features']:
    g=f['geometry']['coordinates']
    d.line(T(g),fill=(255,240,0) if f['properties']['kind']=='unseen' else (255,120,0),width=4)
for k,v in L.items():
    d.line(T(v),fill=(0,255,255),width=2); a=T(v)[0]; d.text((a[0]+4,a[1]),k,fill=(255,255,255))
for a,b in [(802,1525),(870,1087),(755,828),(732,670),(1276,665),(1373,1063),(961,742),(1086,664)]:
    if x0<a<x1 and y0<b<y1: q=T([(a,b)])[0]; d.ellipse([q[0]-5,q[1]-5,q[0]+5,q[1]+5],outline=(255,0,0),width=2)
im.save(out)
