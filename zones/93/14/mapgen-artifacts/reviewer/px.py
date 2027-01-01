from PIL import Image
im=Image.open('views/map-1030-912-1140-1072-x6.png').convert('RGB')
for n,(x,y) in {'north shelf':(1048,923),'south shelf':(1060,1060),'south shelf b':(1066,1060),'east shelf':(1123,985),'east b':(1124,978),'pillar1':(1041,946),'paper':(1135,990),'hall':(1060,1000),'hall edge':(1080,930)}.items():
    print(n,'#%02x%02x%02x'%im.getpixel((int((x-1030)*6),int((y-912)*6))))
