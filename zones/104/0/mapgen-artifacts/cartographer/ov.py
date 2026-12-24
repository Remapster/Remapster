# overlay of polygon rings on a texture crop:  ov.py wkt box zoom out
import sys;sys.path.insert(0,'.')
import shapely
from PIL import Image,ImageDraw
import subprocess
def ov(g,b,z,out):
    p=subprocess.run(['./xi','crop','104','0',f'{b[0]},{b[1]}',f'{b[2]},{b[3]}','--zoom',str(z),'--maps','texture','--gamma','1.8'],capture_output=True,text=True).stdout.split('\n')
    f=[l for l in p if '/views/' in l][0].split('  ')[0]
    im=Image.open(f.replace('.webp','.png')).convert('RGB');d=ImageDraw.Draw(im)
    t=lambda c:[((x-b[0])*z,(y-b[1])*z) for x,y,*_ in c]
    for q in getattr(g,'geoms',[g]):
        for r in ([q.exterior,*q.interiors] if q.geom_type=='Polygon' else [q]):
            pts=t(r.coords);d.line(pts,fill=(255,0,60),width=2)
            for x,y in pts:d.ellipse((x-2,y-2,x+2,y+2),fill=(255,255,0))
    for x in range(b[0]//32*32,b[2],32):
        d.text(((x-b[0])*z+2,1),str(x),fill=(0,255,255)); d.line([((x-b[0])*z,0),((x-b[0])*z,8)],fill=(0,255,255))
    for y in range(b[1]//32*32,b[3],32):
        d.text((10,(y-b[1])*z-5),str(y),fill=(0,255,255)); d.line([(0,(y-b[1])*z),(8,(y-b[1])*z)],fill=(0,255,255))
    im.save(out)
