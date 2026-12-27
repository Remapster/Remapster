import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage as nd
X0,Y0=640,610
z=np.load('scratch/h.npz');G,s,bad=z['G'],z['s'],z['bad']
gj=json.load(open('walkable.geojson'))
print(gj['features'][0]['properties'], len(gj['features']))
for T in (33,):
    m=(s<T)&~bad
    m=nd.binary_opening(m,iterations=1)
    lab,n=nd.label(m)
    sizes=nd.sum(m,lab,range(n+1))
    rng=np.random.RandomState(3)
    pal=rng.randint(70,255,(n+1,3)).astype(np.uint8); pal[sizes<800]=(40,40,40); pal[0]=0
    im=Image.fromarray(pal[lab]).resize((1440,1500))
    d=ImageDraw.Draw(im)
    def ring(r,c): d.line([((x-X0)*2,(y-Y0)*2) for x,y in r],fill=c,width=1)
    for f in gj['features']:
        g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        lv=f['properties'].get('level')
        for p in ps:
            for r in p: ring(r,(255,0,0) if lv==0 else (255,255,0))
    for x in range(700,1360,100): d.text(((x-X0)*2,2),str(x),fill=255); d.line([((x-X0)*2,0),((x-X0)*2,1500)],fill=(90,90,90))
    for y in range(700,1360,100): d.text((2,(y-Y0)*2),str(y),fill=255); d.line([(0,(y-Y0)*2),(1440,(y-Y0)*2)],fill=(90,90,90))
    im.save('scratch/flood%d.png'%T)
