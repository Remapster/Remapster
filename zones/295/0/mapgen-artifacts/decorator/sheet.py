from PIL import Image
import glob
fs=sorted(glob.glob('views/view_*.png'))
W,H=640,480
s=Image.new('RGB',(W*3,H*((len(fs)+2)//3)))
for i,f in enumerate(fs):
    s.paste(Image.open(f).convert('RGB').resize((W,H)),(W*(i%3),H*(i//3))); print(i,f)
s.save('scratch/views3d.png')
