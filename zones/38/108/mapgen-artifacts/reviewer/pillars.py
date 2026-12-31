import re,subprocess
from PIL import Image,ImageDraw
s=open('decor.svg').read()
P=[(int(a),int(b)+5,int(c)+5) for a,b,c in re.findall(r'id="pillar-(\d+)".*?x="(\d+)" y="(\d+)"',s)]
W=Image.new('RGB',(8*240,4*240))
for i,(n,x,y) in enumerate(P):
    o=f'views/pp{n}.png'
    subprocess.run(['./mg','view','38/108','--at',f'{x},{y+44}','--yaw','0','--pitch','-5','--fov','60','--height','1.6','--size','480x480','--out',o],stdout=subprocess.DEVNULL)
    im=Image.open(o).convert('RGB').resize((240,240)); ImageDraw.Draw(im).text((5,5),f'{n} ({x},{y})',fill='red')
    W.paste(im,(i%8*240,i//8*240))
W.save('views/pillars.png')
