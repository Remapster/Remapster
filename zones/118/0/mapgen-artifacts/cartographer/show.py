import json,shapely
from PIL import Image,ImageDraw
d=json.load(open('scratch/cov.json'));col=['#fff','#789ab4','#96786e','#f0d396','#fff0c8','#bedc96']
im=Image.new('RGB',(1190,1050),'white');q=ImageDraw.Draw(im)
gs=[(c,shapely.from_wkt(g)) for c,g in d]
gs=[(c,p) for c,g in gs for p in getattr(g,'geoms',[g])]
for c,p in sorted(gs,key=lambda t:-t[1].area):
    for i,ring in enumerate([p.exterior]):
        q.polygon([(x-430,y-430) for x,y in ring.coords],fill=col[c],outline='black')
im.save('scratch/cov.png')
