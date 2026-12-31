import subprocess
from PIL import Image
P=dict(fore=(980,820),bow=(1024,740),main=(1024,1040),land=(973,1175),plat18=(1050,1200),hold=(1030,1270),alc=(1080,1270),slan=(1000,1375),cabin=(1024,1510),side=(1125,1350))
def r(*a): return subprocess.run(a,capture_output=True,text=True)
for main in (16,18,19,20,21,22,23,24,26):
  for d in (30,45,60,75,90):
    r('./mg','tone','60/0',f'--lowest={main-d}',f'--main={main}',f'--highest={main+120-d}')
    c=r('./mg','compose','60/0','--preview')
    if c.returncode: print(main,d,c.stderr[-200:]);continue
    im=Image.open('preview/map.png').convert('RGB');k=im.width/2048
    print(main,d,' '.join(f'{n}:%02x%02x%02x'%im.getpixel((int(x*k),int(y*k))) for n,(x,y) in P.items()),flush=True)
