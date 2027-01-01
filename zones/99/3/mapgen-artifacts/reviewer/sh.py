import re,base64,io
from PIL import Image
for f in("original.svg","map.svg"):
  s=open(f).read()
  for m in re.finditer(r'<image id="([^"]*)"[^>]*?base64,([^"]+)"',s):
    im=Image.open(io.BytesIO(base64.b64decode(m[2]))); print(f,m[1],im.size,im.mode,[im.convert("RGB").getpixel((x,im.height//2)) for x in range(0,im.width,max(1,im.width//13))][:16])
  print(re.findall(r'\.rm-f-(?:floor_built|paper)\{[^}]*\}',s))
