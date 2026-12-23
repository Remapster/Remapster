./mgpy scratch/draw.py | grep -vE "ledge|aery" && timeout 60 ./mg compose 121 --preview | tail -1; ./mgpy svgq.py lint; ./mgpy svgq.py reach | grep -E "reachable|island"
rm -rf scratch/c; for b in "735,835 795,895" "700,930 760,990" "845,1140 925,1200" "950,1340 1010,1400" "630,1010 690,1070" "890,1010 950,1070" "730,620 790,680" "890,1240 950,1300" "1170,1200 1230,1260" "760,1110 820,1170" "560,940 620,1000" "690,1200 750,1260"; do timeout 60 ./xi crop 121 0 $b --zoom 6 --maps map --out scratch/c >/dev/null 2>&1; done
./mgpy -c "
from PIL import Image,ImageDraw;import glob
fs=sorted(glob.glob('scratch/c/map*.png'));W=Image.new('RGB',(1520,1120))
for i,f in enumerate(fs):
  m=Image.open(f).convert('RGB');m.thumbnail((370,370));W.paste(m,((i%4)*380,(i//4)*375));ImageDraw.Draw(W).text(((i%4)*380+5,(i//4)*375+5),f[14:],fill=(255,0,0))
W.save('scratch/c/all.png')"
