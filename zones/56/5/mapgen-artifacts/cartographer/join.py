from PIL import Image
import glob
fs=sorted(glob.glob('views/view_*pitch-89.9*.png'));print(fs)
o=Image.new('RGB',(1000,1000))
for i,f in enumerate(fs): o.paste(Image.open(f).convert('RGB'),((i%2)*500,i//2*500))
o.save('views/beyond.png')
