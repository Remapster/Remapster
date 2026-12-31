import re,base64,io
from PIL import Image
s=open('map.svg').read()
m=re.search(r'<mask id="rm-drops".*?</mask>',s,re.S).group(0)
print(re.findall(r'<image [^>]{0,130}',m))
im=Image.open(io.BytesIO(base64.b64decode(re.search(r'base64,([^"]+)',m).group(1)))).convert('L')
print(im.size, im.getextrema())
for y in range(0,60,4): print(937+y,[im.getpixel((x,y)) for x in range(0,76,5)])
