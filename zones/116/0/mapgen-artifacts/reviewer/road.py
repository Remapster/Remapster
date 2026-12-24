from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
def s(x,y): return im.getpixel((x-64,y-64))
print('nw1 y prof x=790',[(y,s(790,y)) for y in range(585,656,6)])
print('nw2 y prof x=1090',[(y,s(1090,y)) for y in range(630,690,6)])
print('x prof y=1000 E road',[(x,s(x,1000)) for x in range(1080,1160,8)])
print('x prof y=1300',[(x,s(x,1250)) for x in range(925,1000,8)])
