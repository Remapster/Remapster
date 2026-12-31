from PIL import Image
import numpy as np, json
im=Image.open('heightmap.arena.webp'); print(im.size,im.mode)
a=np.array(im.convert('RGBA')); print(a[5,5], a[im.size[1]//2,int(im.size[0]*.545)])
im2=Image.open('views/walls.arena-440-60-1620-1680-x1-ruler.png').convert('RGB') if 0 else Image.open('views/walkable.arena-440-60-1620-1680-x1.png').convert('RGB')
b=np.array(im2).astype(int); m=(b.sum(2)<600)
def row(y,x0,x1):
    r=np.where(m[y-60,x0-440:x1-440])[0]; return (y,r[0]+x0,r[-1]+x0) if len(r) else (y,)
def col(x,y0,y1):
    r=np.where(m[y0-60:y1-60,x-440])[0]; return (x,r[0]+y0,r[-1]+y0) if len(r) else (x,)
print('north',[row(y,840,1010) for y in range(404,860,12)])
print('sw vert',[row(y,460,640) for y in range(1186,1370,14)])
print('sw horiz',[col(x,1300,1500) for x in range(560,780,14)])
print('se',[row(y,1240,1400) for y in range(1530,1650,8)])
print('e',[col(x,920,1060) for x in range(1450,1572,8)])
