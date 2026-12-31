from PIL import Image
import re
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
s=open('drawing.svg').read()
for m in re.finditer(r'<path[^>]*id="(wall-\d+)"[^>]*>',s):
    t=m.group(0); d=re.search(r' d="([^"]+)"',t).group(1)
    if 'Z' not in d.upper(): continue
    n=list(map(float,re.findall(r'-?\d+\.?\d*',d)))
    if re.search('[HVhvlmcq]',d): print(m.group(1),'path',d[:60]);
    x=n[::2];y=n[1::2]
    cx,cy=sum(x)/len(x),sum(y)/len(y)
    print(m.group(1),round(cx),round(cy),im.getpixel((round(cx-64),round(cy-64))),max(x)-min(x),max(y)-min(y),'pit' if 'data-pit' in t else '')
