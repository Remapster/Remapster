from PIL import Image
im=Image.open('heightmap.caves.webp')
for (x0,y0,x1,y1) in [(1090,1230,1135,1150),(1100,1220,1112,1170)]:
    print([round(-23.95+im.getpixel((round(x0+(x1-x0)*i/24),round(y0+(y1-y0)*i/24)))[0]/255*88.3,1) for i in range(25)])
