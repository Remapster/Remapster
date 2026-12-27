import json,math
from PIL import Image
for t in('turn3','turn5'):
    m=json.load(open(f'heightmap.{t}.json'))['height'];im=Image.open(f'heightmap.{t}.webp').convert('RGB')
    v=[]
    for k in range(-890,2680):
        a=math.radians(k/10);p=im.getpixel((int(1024+42*math.cos(a)),int(1024+42*math.sin(a))))[0]
        v.append(round(m['min']+p/255*(m['max']-m['min']),2))
    r=[(round(k/10-89,1),round(b-a,2)) for k,(a,b) in enumerate(zip(v,v[1:])) if abs(b-a)>.05]
    print(t,len(r),'rises from',v[0],'to',v[-1],r[:14])
