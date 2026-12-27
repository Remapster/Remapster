from PIL import Image
im=Image.open('heightmap.keep.webp'); print(im.size,im.mode)
print(im.getpixel((2240,1700)))
s=im.size[0]/2048
def h(x,y):
    p=im.getpixel((int(x*s),int(y*s))); p=p if isinstance(p,tuple) else (p,)
    return round(35.24+p[0]*0.2012,1)
print('N1',[(x,h(x,800)) for x in range(1072,1128,2)])
print('N2',[(y,h(1120,y)) for y in range(794,858,2)])
print('E1',[(x,h(x,1184)) for x in range(1194,1256,2)])
print('E2',[(y,h(1248,y)) for y in range(1138,1192,2)])
print('S1',[(y,h(864,y)) for y in range(1256,1320,2)])
print('S2',[(x,h(x,1312)) for x in range(858,914,2)])
