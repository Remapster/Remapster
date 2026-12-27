from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for l in open('scratch/pts.txt'):
    x,y=map(int,l.split()); print(x,y,im.getpixel((x-64,y-64)))
