import re
from PIL import Image,ImageDraw
s=open('views/walls-all.svg').read()
im=Image.new('RGB',(1080,1960),'white');d=ImageDraw.Draw(im)
for i,p in enumerate(re.findall(r'\sd="([^"]+)"',s)):
    for sub in re.split('(?=M)',p):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        pts=[((x-895)*4,(y-780)*4) for x,y in zip(n[::2],n[1::2])]
        if len(pts)>1:d.line(pts+(pts[:1] if 'Z' in sub else []),fill=['red','blue','green','black','purple'][i%5],width=4)
im.save('views/wl.png')
