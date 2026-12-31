from PIL import Image
import glob
fs=sorted(glob.glob('scratch/arr/*/*.png')); print(fs)
W=Image.new('RGB',(4*370,3*370),'white')
for i,f in enumerate(fs): W.paste(Image.open(f).convert('RGB'),((i%4)*370,(i//4)*370))
W.save('scratch/arrows.png')
