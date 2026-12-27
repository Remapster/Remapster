import re
s=open('map.svg').read()
i=s.index('id="shading.gen.tone"'); j=s.index('id="shading.gen.drops"')
for m in re.finditer(r'<path id="(tone[^"]*)"([^>]*?) d="([^"]*)"',s[i:j]):
    for sub in m[3].split('M')[1:]:
        n=[float(v)*4 for v in re.findall(r'-?\d+\.?\d*',sub)]
        xs,ys=n[::2],n[1::2]
        print(m[1],m[2],'box',round(min(xs)),round(min(ys)),round(max(xs)),round(max(ys)))
from PIL import Image
im=Image.open('views/map-832-832-1088-1216-x4.png').convert('RGB')
for p in [(992,1000),(1057,1120),(1055,1165),(1040,1183),(1020,1184),(1005,1182),(992,1165),(992,1150),(990,1135),(980,1123),(970,1120),(962,1120),(950,1120)]:
    print(p,'#%02x%02x%02x'%im.getpixel((int((p[0]-832)*4),int((p[1]-832)*4))))
