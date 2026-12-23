from PIL import Image
im=Image.open('views/map-832-832-1216-1216-x2.png').convert('RGB');b={}
for y in range(im.height-14):
  for x in range(im.width):
    p=im.getpixel((x,y)); r=b.setdefault(p,[0,9999,9999,0,0]); X=832+x/2;Y=832+y/2
    r[0]+=1;r[1]=min(r[1],X);r[2]=min(r[2],Y);r[3]=max(r[3],X);r[4]=max(r[4],Y)
for p,r in sorted(b.items(),key=lambda t:-t[1][0])[:12]: print(p,r)
