from PIL import Image
import glob
fs=sorted(glob.glob('views/view_*ofzone.png'))
o=Image.new('RGB',(1536,768))
for i,f in enumerate(fs):
    o.paste(Image.open(f).convert('RGB').resize((512,384)),((i%3)*512,(i//3)*384)); print(i,f)
o.save('scratch/m.png')
