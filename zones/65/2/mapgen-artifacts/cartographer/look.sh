./mg compose 65/2 --preview | tail -3
for b in "1140,852 1164,876" "1012,852 1036,876" "1044,1012 1068,1036" "1172,692 1196,716"; do ./xi crop 65 2 $b --zoom 12 --maps map >/dev/null 2>&1; done
./mgpy - <<'P'
from PIL import Image
n=["1140-852-1164-876","1012-852-1036-876","1044-1012-1068-1036","1172-692-1196-716"]
o=Image.new('RGB',(4*298,298),'white')
for i,k in enumerate(n): o.paste(Image.open(f'views/map-{k}-x12.png').convert('RGB'),(i*298,0))
o.save('scratch/doors.png')
P
./xi crop 65 2 590,640 1290,1380 --zoom 2 --maps map >/dev/null
./xi crop 65 2 1090,640 1280,820 --zoom 6 --maps map | tail -1
