import re,glob
from PIL import Image,ImageDraw
im=Image.open('views/citadel-tex-172-142-164.png').convert('RGB')
# axis: 176 at x68, 320 at x1297 ; y 144 at 51, 304 at 1417
sx=(1297-68)/144; sy=(1417-51)/160
im=im.resize((im.width,im.height)); im=Image.blend(im,Image.new('RGB',im.size,'white'),.35); d=ImageDraw.Draw(im)
s=open(sorted(glob.glob('views/walls-*.svg'),key=lambda p:__import__('os').path.getmtime(p))[-1]).read()
for c,p in re.findall(r'class="([^"]*)"[^>]* d="([^"]*)"',s):
    pts=[(68+(float(a)/4-176)*sx,51+(float(b)/4-144)*sy) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
    if 'Z' in p: pts.append(pts[0])
    d.line(pts,fill='red' if 'built' in c else 'blue',width=3)
im.save('views/overlay.png')
