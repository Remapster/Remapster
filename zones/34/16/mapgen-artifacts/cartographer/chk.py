from PIL import Image,ImageChops
a=Image.open('scratch/before.png').convert('RGB');b=Image.open('preview/map.png').convert('RGB')
k=b.width/2048;print(a.size,'changed box',[round(v/k) for v in ImageChops.difference(a,b).getbbox()])
q=lambda im,x,y:im.getpixel((int(x*k),int(y*k)))
for cx,cy in((1024,576),(512,960),(1536,960),(768,1536),(1280,1536)):
  for dx in(-15,15):
    for dy in(-15,15):print((cx+dx,cy+dy),q(a,cx+dx,cy+dy),q(b,cx+dx,cy+dy))
print('outside',q(b,700,700),q(b,1024,440))
