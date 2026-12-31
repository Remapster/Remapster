import re,base64,io
from PIL import Image
t=open('preview/map.svg').read()
m=re.search(r'(?s)<mask id="rm-way-fade".*?</mask>',t)[0]
for k,(x,y,w,h,b) in enumerate(re.findall(r'<image x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*base64,([^"]+)"',m)):
    im=Image.open(io.BytesIO(base64.b64decode(b))).convert('L'); im=im.resize((im.width//4,im.height//4))
    print(float(x)*4,float(y)*4,im.size)
    for r in range(im.height): print(''.join('%x'%(im.getpixel((c,r))//16) for c in range(im.width)))
