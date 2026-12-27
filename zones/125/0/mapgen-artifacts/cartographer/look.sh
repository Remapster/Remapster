./mgpy scratch/build.py | grep -v snapped && ./mg compose 125 --preview 2>&1 | tail -5
for b in "1030,520 1130,620" "1420,580 1520,680" "1400,880 1500,980" "1620,950 1720,1050" "980,1260 1080,1360" "740,1440 840,1540"; do ./xi crop 125 0 $b --zoom 5 --maps floorplan >/dev/null; done
./mgpy - <<'P'
from PIL import Image
import glob
L=sorted(glob.glob('views/floorplan-*-x5.png'))
S=Image.new('RGB',(1500,1000))
for k,p in enumerate(L): S.paste(Image.open(p).convert('RGB'),((k%3)*500,(k//3)*500))
S.save('scratch/m.png')
P
./xi crop 125 0 380,500 1100,1100 --zoom 2 --maps map|tail -1; ./xi crop 125 0 1060,500 1760,1120 --zoom 2 --maps map|tail -1;./xi crop 125 0 380,1100 1120,1610 --zoom 2 --maps map|tail -1
