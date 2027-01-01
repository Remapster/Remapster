from PIL import Image
def g(f,x0,y0,z,pts):
  im=Image.open('views/'+f).convert('RGB')
  for x,y in pts: print(f[:22],(x,y),im.getpixel((int((x-x0)*z),int((y-y0)*z))))
g('map-905-720-960-765-x14.png',905,720,14,[(x,y) for y in (734,736,738) for x in (921,922,923,928,932,940)])
g('map-1100-1100-1155-1145-x14.png',1100,1100,14,[(x,y) for y in (1118,1120,1122) for x in (1113,1114,1115,1120,1126,1140)])
for f,y0,ys in (('map-700-590-820-720-x3.png',590,(640,648,656)),('map-700-980-820-1060-x3.png',980,(1011,1017,1018,1024))):
  im=Image.open('views/'+f).convert('RGB')
  for y in ys: print(f,y,[im.getpixel((x,(y-y0)*3)) for x in range(83,98)])
