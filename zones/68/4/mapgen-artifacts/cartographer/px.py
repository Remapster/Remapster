from PIL import Image
im=Image.open('preview/map.png').convert('RGB'); print(im.size); k=im.size[0]/2048
for n,x,y in [('west chamber',925,1055),('hall',1000,1040),('hall N',1040,1005),('tunnel -9',1121,1080),('t -15',1108,1113),('t -21',1104,1138),('t -28',1130,1130),('t -34 exit',1140,1125),('past exit',1150,1120),('N -9',1056,985),('N -15',1056,972),('N -21',1056,962)]:
    b=[im.getpixel((int((x+i)*k),int((y+j)*k))) for i in(-1,0,1) for j in(-1,0,1)]
    print(n,'#%02x%02x%02x'%tuple(sum(c)//9 for c in zip(*b)))
