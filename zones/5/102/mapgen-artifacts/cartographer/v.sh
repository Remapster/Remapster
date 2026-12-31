# name x,y height yaw pitch
rm -f scratch/list
while read c at h y p; do [ -z "$c" ] && continue
./mg view 5/102 --of zone --at $at --yaw $y --pitch $p --height $h --fov 90 --size 500x500 --out views/$c.png >/dev/null 2>&1 || echo fail $c; echo $c "$at h$h y$y" >> scratch/list; done
./mgpy - <<'E'
from PIL import Image,ImageDraw
L=[l.split(' ',1) for l in open('scratch/list')]
s=Image.new('RGB',(1640,410*((len(L)+3)//4)))
for i,(c,t) in enumerate(L):
    m=Image.open(f'views/{c}.png').convert('RGB').resize((408,408)); ImageDraw.Draw(m).text((5,5),c+' '+t.strip(),fill='red')
    s.paste(m,((i%4)*410,(i//4)*410))
s.save('views/sheet3.png')
E
