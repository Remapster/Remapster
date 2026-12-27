import subprocess,math
pts=[]
for d in range(60,121,1):
    a=math.radians(d); pts.append((1024+36*math.cos(a),1024+36*math.sin(a)))
from PIL import Image
im=Image.open('heightmap.turn-5.webp'); print(im.size,im.mode)
print([ (d+60, im.getpixel((int(x*im.size[0]/2048),int(y*im.size[1]/2048)))) for d,(x,y) in enumerate(pts)])
