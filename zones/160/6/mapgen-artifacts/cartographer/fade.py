from PIL import Image
im=Image.open('preview/map.png').convert('L')
g=lambda y,a,b:min(im.getpixel((x*2+d,y*2)) for x in range(a,b) for d in (0,1))
print('y inner outer waterW waterE');
for y in range(864,945,8): print(y,g(y,1190,1202),g(y,1230,1242),g(y,1203,1209),g(y,1222,1229))
