cd .
for h in 180 186 192 198 204 210 216 222 228 234 240 250; do timeout 60 ./mg extract view 5/0 --trim h$h --trim-file $PWD/scratch/slices.json --box 250 220 300 270 --px 640 | grep -iE 'error'; done
./mgpy - <<'E'
from PIL import Image,ImageDraw
import glob
H=[180,186,192,198,204,210,216,222,228,234,240,250]
im=Image.new('RGB',(2000,1500))
for i,h in enumerate(H):
    f=glob.glob(f'views/h{h}-tex-*.png')[0]; a=Image.open(f).convert('RGB').resize((500,500)); ImageDraw.Draw(a).text((200,30),f'cut {h}',fill='red'); im.paste(a,(i%4*500,i//4*500))
im.save('scratch/slices.png')
E
