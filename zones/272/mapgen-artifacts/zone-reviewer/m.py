from PIL import Image,ImageDraw
import glob
fs=sorted(glob.glob('maps/*/views/view*.png'))
W=Image.new('RGB',(3*700,((len(fs)+2)//3)*545))
d=ImageDraw.Draw(W)
for i,f in enumerate(fs):
  x,y=i%3*700,i//3*545
  W.paste(Image.open(f).convert('RGB').resize((693,520)),(x,y+22)); d.text((x+5,y+5),f,fill='white')
W.save('scratch/m.png')
