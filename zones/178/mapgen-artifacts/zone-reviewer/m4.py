from PIL import Image
import glob
f=[g for m in (1,2,3,5,15) for g in sorted(glob.glob(f'maps/{m}/views/sheet-gamemap+water*.png'))[-1:]]+['scratch/d5.png','scratch/d1.png']
W=Image.new('RGB',(4*620,2*500))
for i,g in enumerate(f):
    im=Image.open(g).convert('RGB'); im.thumbnail((610,490)); W.paste(im,(i%4*620,i//4*500))
W.save('scratch/water.png'); print(f)
