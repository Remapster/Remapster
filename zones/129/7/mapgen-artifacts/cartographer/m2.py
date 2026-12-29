from PIL import Image
import glob
fs=sorted(glob.glob('views/v_*.png'))
o=Image.new('RGB',(2048,768))
for i,f in enumerate(fs):
    o.paste(Image.open(f).convert('RGB').resize((512,384)),((i%4)*512,(i//4)*384)); print(i,f)
o.save('scratch/m.png')
