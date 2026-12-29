import sys,re
from PIL import Image,ImageDraw
svg,tex,out=sys.argv[1:4]
s=open(svg).read()
im=Image.open(tex).convert('RGB'); d=ImageDraw.Draw(im)
# picture: 190->50px, 336->1187px ; 208->105, 336->1115
k=(1187-50)/(336-192)
f=lambda x,y:(50+(x/4-192)*k,105+(y/4-208)*k)
n=0
for p in re.findall(r'<path[^>]*?\sd="([^"]+)"',s):
    for sub in re.split(r'(?=M)',p):
        v=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        if len(v)>3:
            pts=[f(*q) for q in zip(v[::2],v[1::2])]; d.line(pts,fill=(255,0,255),width=3); n+=1
print(n,re.findall(r'[a-zA-Z]',''.join(re.findall(r'\sd="([^"]+)"',s)))[:12]); im.save(out)
