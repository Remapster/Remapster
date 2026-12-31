from PIL import Image
import glob
im=Image.new('RGB',(1060,260),'white')
for i,f in enumerate(sorted(glob.glob('scratch/n/*.png'))): im.paste(Image.open(f),(i*266,0))
im.save('scratch/s2.png')
