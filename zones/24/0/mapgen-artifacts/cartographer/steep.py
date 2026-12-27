import numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import shape
Image.MAX_IMAGE_PIXELS=None
a=np.array(Image.open('heightmap.field.webp')); h=-15.95+a[...,0]*.27333
B=[(710,930,800,985),(900,960,1045,1050),(1190,1065,1275,1145),(1030,1222,1105,1262),(1445,850,1495,920)]
S=8; ims=[]
g=json.load(open('walkable.geojson')); s=shape(g['features'][0]['geometry']); 
for x0,y0,x1,y1 in B:
    H=nd.gaussian_filter(h[y0*4:y1*4,x0*4:x1*4],.8); gy,gx=np.gradient(H,1/3.2); d=np.degrees(np.arctan(np.hypot(gx,gy)))
    im=np.zeros(d.shape+(3,),np.uint8)+240
    for t,c in ((30,(255,220,120)),(40,(255,150,60)),(50,(200,0,0))): im[d>t]=c
    im=Image.fromarray(im).resize(((x1-x0)*S,(y1-y0)*S),0); dr=ImageDraw.Draw(im)
    for p in s.geoms if s.geom_type=='MultiPolygon' else [s]:
        for i in p.interiors: dr.line([((x-x0)*S,(y-y0)*S) for x,y in i.coords],fill=(0,0,255),width=2)
    for x in range(x0-x0%10+10,x1,10): dr.line([((x-x0)*S,0),((x-x0)*S,im.size[1])],fill=(200,200,200)); dr.text(((x-x0)*S,0),str(x),fill=0)
    for y in range(y0-y0%10+10,y1,10): dr.line([(0,(y-y0)*S),(im.size[0],(y-y0)*S)],fill=(200,200,200)); dr.text((0,(y-y0)*S),str(y),fill=0)
    ims.append(im)
W=max(i.size[0] for i in ims); o=Image.new('RGB',(W+620,1200),'white')
o.paste(ims[1],(0,0)); o.paste(ims[0],(0,730)); o.paste(ims[2],(730,730)); o.paste(ims[3],(1170,0)); o.paste(ims[4],(1420,340)); o.save('scratch/steep.png')
