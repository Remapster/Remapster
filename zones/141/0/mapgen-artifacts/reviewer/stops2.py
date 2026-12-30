import json
from PIL import Image,ImageDraw
d=json.load(open('stops.geojson'))
print({k:v for k,v in d.items() if k!='features'})
S=2
im=Image.open('views/map-576-704-1344-1344-x2.png').convert('RGB');dr=ImageDraw.Draw(im)
def lines(c):
    if isinstance(c[0][0],list):
        for x in c: yield from lines(x)
    else: yield c
for i,f in enumerate(d['features']):
    p=f['properties']
    if p['kind']!='drop' : print(i,p,[round(v) for v in list(lines(f['geometry']['coordinates']))[0][0]])
    elif p['fall']>=9: print(i,p['down_to'] if 'down_to' in p else '-',p['fall'],p['h'],p['length'],list(lines(f['geometry']['coordinates']))[0][0])
    col=(0,60,255) if p['kind']=='drop' else (255,90,0)
    for c in lines(f['geometry']['coordinates']):
        q=[((x-576)*S,(y-704)*S) for x,y in c]
        dr.line(q,fill=col,width=4)
        if p['kind']=='drop' and p['fall']>=9: dr.text(q[0],str(i),fill=(255,0,0))
im.crop((620,60,1536,1060)).resize((1832,2000)).save('scratch/stops-on-map.png')
