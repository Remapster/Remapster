import json,collections
for f in ('features.geojson','walkable.geojson'):
    j=json.load(open(f)); print(f,[k for k in j if k!='features'],len(j['features']))
    ks=collections.Counter()
    for x in j['features']: ks[str({k:v for k,v in x['properties'].items() if k in('kind','type','class','role','layer')})]+=1
    print(ks.most_common(20)); print(str(j['features'][0]['properties'])[:500])
from PIL import Image
im=Image.new('RGB',(3150,1400),'white');v='views/texture.caves-'
x=0
for n in ('700-60-1100-740','1100-340-1860-1010'):
    a=Image.open(v+n+'-x2-filter-detail-gamma2.png').convert('RGB'); im.paste(a,(x,0)); x+=a.width+10
im.crop((0,0,x,1400)).save('scratch/n.png')
