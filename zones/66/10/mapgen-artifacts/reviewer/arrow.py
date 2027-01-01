from PIL import Image
import glob,math,sys
f=glob.glob('views/map-1225-1155-1270-1210-x16.png')[0]
im=Image.open(f).convert('RGB');W,H=im.size;px=im.load();z=16
red=[(x,y) for y in range(H) for x in range(W) if px[x,y][0]>130 and px[x,y][1]<70 and px[x,y][2]<70]
dark=[(x,y) for y in range(H-30) for x in range(W) if sum(px[x,y])<140]
xs=[a for a,b in red];ys=[b for a,b in red]
print('red box px',1225+min(xs)/z,1155+min(ys)/z,1225+max(xs)/z,1155+max(ys)/z)
for Y in range(1165,1198,2):
    y=(Y-1155)*z
    r=[x for x in range(W) if (px[x,y][0]>130 and px[x,y][1]<70)]
    d=[x for x in range(W) if sum(px[x,y])<140]
    if r:
        l=[x for x in d if x<min(r)];k=[x for x in d if x>max(r)]
        print(Y,'red',1225+min(r)/z,1225+max(r)/z,'free L',(min(r)-max(l))/z if l else None,'R',(min(k)-max(r))/z if k else None)
