import re,sys
from PIL import Image,ImageDraw
import glob
t=open('decor.svg').read()
roads=re.findall(r'id="(road\.\d+)"[^>]*? d="([^"]+)"',t)
trees=[(m[0],*map(float,m[1:])) for m in re.findall(r'id="(tree\.\d+)"[^>]*? x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',t)]
print(len(roads),len(trees))
Z=4
im=Image.open(sys.argv[1]).convert('RGB'); X0,Y0=float(sys.argv[2]),float(sys.argv[3])
z=float(sys.argv[4])
for rid,d in roads:
    mask=Image.new('1',im.size)
    dr=ImageDraw.Draw(mask)
    for sub in d.split('M')[1:]:
        p=[tuple(map(float,q)) for q in re.findall(r'([\d.]+),([\d.]+)',sub)]
        dr.polygon([((x-X0)*z,(y-Y0)*z) for x,y in p],fill=1)
    mp=mask.load(); px=im.load()
    for id,x,y,w,h in trees:
        n=0;ys=[];xs=[]
        for j in range(int((y-Y0)*z),int((y+h-Y0)*z)):
            for i in range(int((x-X0)*z),int((x+w-X0)*z)):
                if 0<=i<im.size[0] and 0<=j<im.size[1] and mp[i,j]:
                    r,g,b=px[i,j]
                    if r<175 and r>120 and g<140 and b<90: n+=1;ys.append(j/z+Y0);xs.append(i/z+X0)
        if n>2: print(rid,id,'overlap px2 %.1f'%(n/z/z),'x %.0f-%.0f y %.0f-%.0f'%(min(xs),max(xs),min(ys),max(ys)))
