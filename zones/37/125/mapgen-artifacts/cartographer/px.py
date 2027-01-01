import sys
from PIL import Image
P={'corridor 0':(928,740),'square mid 0':(928,1184),'square 2.5':(990,1184),'square ledge 6':(928,1120),'corner':(680,760),'great 6':(1024,990),'balcony 6':(725,992),'west hall 0':(675,1000),'north -4':(945,440),'north -5':(1024,512),'portal':(928,1500)}
for f in sys.argv[1:]:
    im=Image.open(f).convert('RGB'); k=im.width/2048
    print(f,im.size)
    for n,(x,y) in P.items(): print('  ',n,im.getpixel((int(x*k),int(y*k))))
