from PIL import Image,ImageChops
a=Image.open('scratch/before.png').convert('RGB');b=Image.open('preview/map.png').convert('RGB')
d=ImageChops.difference(a,b).convert('L');k=b.width/2048;n=int(64*k)
for y in range(0,2048,64):
  for x in range(0,2048,64):
    c=d.crop((int(x*k),int(y*k),int(x*k)+n,int(y*k)+n)); m=c.getextrema()[1]
    if m>12: print(x,y,'max',m,'count',sum(c.histogram()[13:]))
