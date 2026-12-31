from PIL import Image
a=Image.open('views/map-832-832-1600-1472-x2.png').convert('RGB')
b=Image.open('views/before/H-8.webp').convert('RGB');print(b.size)
for n,(x,y) in {'foot':(1062,1066),'foot2':(1059,1072),'mid':(1080,1022),'stairs low':(1074,1056),'ring':(1100,1050),'top':(1030,970),'pit':(1010,1030)}.items():
  print(n,a.getpixel(((x-832)*2,(y-832)*2)))
