from PIL import Image
import glob
fs=sorted(glob.glob('views/view_*.png'));print(fs)
W=Image.new('RGB',(1600,2400))
for i,f in enumerate(fs[:8]): W.paste(Image.open(f).convert('RGB'),((i%2)*800,(i//2)*600))
W.save('views/m.png')
