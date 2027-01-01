import re,base64,io
from PIL import Image
s=open('map.svg').read()
m=re.search(r'<mask id="rm-drops".*?</mask>',s,re.S).group(0)
for x,y,w,h,b in re.findall(r'<image x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)".*?base64,([^"]+)"',m):
    im=Image.open(io.BytesIO(base64.b64decode(b))).convert('RGBA'); print(x,y,w,h,im.size)
    x,y=float(x),float(y); k=im.size[0]/float(w)
    for Y in (1290,1300,1306,1310,1316,1322,1408):
        print(Y,[(X,im.getpixel((int((X/4-x)*k),int((Y/4-y)*k)))[0]) for X in (656,666,672,680,690,730,745,750,756,768,780,786,791) if 0<=(X/4-x)*k<im.size[0]])
