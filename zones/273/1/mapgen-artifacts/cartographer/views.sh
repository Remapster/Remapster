i=0; for a in "$@"; do set -- $(echo $a | tr , ' '); i=$((i+1)); ./mg view 273 1 --at $1,$2 --yaw $3 --pitch $4 --height $5 --fov 100 --out scratch/w$i.png | tail -2 | cut -c1-200; done
./mgpy - $i <<'P'
import sys
from PIL import Image
n=int(sys.argv[1]); s=Image.new('RGB',(2100,530*((n+2)//3)))
for i in range(n):
  im=Image.open(f'scratch/w{i+1}.png').convert('RGB'); im.thumbnail((700,525)); s.paste(im,((i%3)*700,(i//3)*530))
s.save('scratch/w.png')
P
