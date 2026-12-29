# the 16 gas gaps: height over local ground, unwalkable floor tinted, drawn walls and grid; one sheet
import sys,re,json;sys.path[:0]=['.','scratch']
import numpy as np,shapely,measure
from shapely.geometry import shape
from PIL import Image,ImageDraw
G=[(1386,998),(1220,1042),(695,888),(696,983),(699,1050),(808,1129),(808,1159),(776,1194),(1315,974),(1400,1000),(1429,1160),(1234,1219),(1323,1224),(1225,1255),(754,956),(1303,967)]
W=shapely.union_all([shape(q['geometry']).buffer(0) for q in json.load(open('walkable.geojson'))['features']]);shapely.prepare(W)
src=open(sys.argv[1] if len(sys.argv)>1 else 'out/drawing.svg').read();out=sys.argv[2] if len(sys.argv)>2 else 'scratch/gapsheet.png'
R=16;Z=24;ims=[]
for n,(x,y) in enumerate(G):
    f,k,o=measure.heights('land',x-R,y-R,x+R,y+R)
    yy,xx=np.mgrid[0:f.shape[0],0:f.shape[1]];w=shapely.contains_xy(W,o[0]+(xx+.5)/k,o[1]+(yy+.5)/k)
    lo=np.nanpercentile(f,5);v=np.clip((np.nan_to_num(f,nan=lo+9)-lo)/9,0,1)*200+40
    im=np.stack([v,v,v],-1);im[~w]=im[~w]*.6+np.array([110,0,0])
    s=int(Z/k);im=Image.fromarray(im.clip(0,255).astype('uint8')).resize((f.shape[1]*s,f.shape[0]*s),0);d=ImageDraw.Draw(im)
    q=lambda a,b:((a-o[0])*Z,(b-o[1])*Z)
    for g in range(x-R,x+R+1,4):
        d.line([q(g,y-R),q(g,y+R)],fill=(70,90,130));d.text(q(g,y-R),str(g),fill='cyan')
    for g in range(y-R,y+R+1,4):
        d.line([q(x-R,g),q(x+R,g)],fill=(70,90,130));d.text(q(x-R,g),str(g),fill='cyan')
    for m in re.finditer(r'<path [^>]*/>',src):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]))
        if a['data-layer']!='walls':continue
        for r in a['d'].split('M')[1:]:
            p=[tuple(map(float,c.split(','))) for c in re.findall(r'-?[\d.]+,-?[\d.]+',r)]
            if a['d'].strip().endswith('Z'):p.append(p[0])
            if not any(abs(u-x)<R+8 and abs(t-y)<R+8 for u,t in p):continue
            d.line([q(*c) for c in p],fill='yellow',width=4)
            for u,t in p:
                if abs(u-x)<R and abs(t-y)<R:
                    d.ellipse([q(u,t)[0]-4,q(u,t)[1]-4,q(u,t)[0]+4,q(u,t)[1]+4],fill='orange')
            u,t=min(p,key=lambda c:abs(c[0]-x)+abs(c[1]-y));d.text(q(u+.3,t+.3),a['id'],fill='lime')
    c=q(x,y);d.line([(c[0]-9,c[1]),(c[0]+9,c[1])],fill='magenta',width=3);d.line([(c[0],c[1]-9),(c[0],c[1]+9)],fill='magenta',width=3)
    d.rectangle((0,14,110,30),fill='white');d.text((3,16),f'{n}: {x},{y}',fill='red');ims.append(im)
w,h=768,768
for part in range(4):
    S=Image.new('RGB',(2*w,2*h))
    for j,im in enumerate(ims[part*4:part*4+4]): S.paste(im.crop((0,0,w,h)),(j%2*w,j//2*h))
    S.save(out.replace('.png',f'{part}.png'))
