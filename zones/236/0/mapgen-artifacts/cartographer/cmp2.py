from PIL import Image, ImageChops
a,b=[Image.open(x).convert('L') for x in('scratch/before.png','preview/map.png')]
d=ImageChops.difference(a,b)
for t in(1,3,8,20,60): print(t,[v/2 for v in d.point(lambda v:255 if v>=t else 0).getbbox() or ()])
box=(1680,1380,2180,1740)
o=Image.new('L',(1000,1080))
o.paste(a.crop(box),(0,0));o.paste(b.crop(box),(500,0));o.paste(d.crop(box).point(lambda v:min(255,v*8)),(0,360))
o.save('scratch/cmp.png')
