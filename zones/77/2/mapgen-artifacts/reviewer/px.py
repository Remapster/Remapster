from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,p in {'oct':(656,712),'oct2':(656,824),'terrace':(590,768),'hall':(700,740),'paper':(400,740),'room':(1052,600),'pillar':(1052,522),'pillar in':(1052,512)}.items(): print(n,im.getpixel((p[0]-64,p[1]-64)))
