from PIL import Image
import glob
fs=sorted(glob.glob('views/view_*.png'))
W=Image.new('RGB',(1536,384*((len(fs)+2)//3)))
for i,f in enumerate(fs):
    print(i,f); W.paste(Image.open(f).convert('RGB').resize((512,384)),((i%3)*512,i//3*384))
W.save('views/mont.png')
