from PIL import Image
v='views/'
a=[Image.open(v+n).convert('RGB') for n in ('map-1360-860-1500-1000-x5.png','map-330-600-460-830-x5.png','w1.png')]
im=Image.new('RGB',(2300,1200),'white');x=0
for i in a: im.paste(i,(x,0));x+=i.width+10
im.save('scratch/p.png')
