from PIL import Image
im=Image.open('heightmap.mine.webp').convert('RGB')
def h(x,y):
    r,g,b=im.getpixel((int(x*2),int(y*2))); return (r,g,b)
for y in range(944,972,2): print(y,h(1216,y))
for y in range(836,852): print(y,h(640,y))
print(h(884,1044),h(884,1050))
