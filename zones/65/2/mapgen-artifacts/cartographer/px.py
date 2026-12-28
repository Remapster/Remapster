from PIL import Image
im=Image.open('views/map-590-640-1290-1380-x2.png').convert('RGB')
for n,x,y in [('north -21',1185,736),('north ch',1180,664),('NEch -24',1200,670),('J5 bend',1247,672),('J6 -33',1245,736),('J6 lower',1247,780),('J6 foot',1240,803),('mid -42',1150,804),('mid2',1180,870),('W low -45',1000,1000),('hall -48',765,1310),('boss',640,1285)]:
  print(n,(x,y),im.getpixel(((x-590)*2,(y-640)*2)))
