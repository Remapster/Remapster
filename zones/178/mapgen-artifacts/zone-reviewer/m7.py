from PIL import Image
W=Image.new('RGB',(3*800,2*600))
for i in range(5): W.paste(Image.open(f'scratch/p{i+1}.png').convert('RGB').resize((800,600)),(i%3*800,i//3*600))
W.save('scratch/pass.png')
import json,numpy as np
j=json.load(open('maps/2/heightmap.halls.json')); a=np.asarray(Image.open('maps/2/heightmap.halls.webp'))
lo=j['height']['min'];s=j['range']['yalm_per_step']
# brightness runs with depth or height: print raw, plus both readings
P=[(320,y) for y in range(450,500,3)]+[(x,512) for x in range(330,480,5)]
print([(p,int(a[p[1],p[0],0]),round(lo+(255-int(a[p[1],p[0],0]))*s,1),round(lo+int(a[p[1],p[0],0])*s,1)) for p in P])
