from PIL import Image
m=Image.open('preview/map.png').convert('RGB'); k=m.width/2048
print(m.size,[('%02x%02x%02x'%m.getpixel((int(x*k),int(y*k)))) for x,y in((1024,1060),(990,1024),(1024,990),(1060,1024),(1100,1024),(1024,1024))])
