import re
from PIL import Image
s=open('map.svg').read()
for m in re.finditer(r'blend-mode:screen',s): print(re.sub(r'base64,[^"]+','B64',s[max(0,m.start()-500):m.start()+300]))
print(re.findall(r'id="tone[^"]*" fill="[^"]*"',s))
im=Image.open('style-guide/sheets/exits.png').convert('RGB')
print(im.size); im.crop((118,245,250,330)).resize((1056,680),3).save('views/e09.png')
