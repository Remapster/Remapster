from PIL import Image,ImageDraw
import glob
fs=sorted(glob.glob('maps/*/views/view_*.png'))
fs=[f for f in fs if 'h60' not in f and 'yaw180_pitch-25' not in f]
W=Image.new('RGB',(3*800,3*620))
d=ImageDraw.Draw(W)
for i,f in enumerate(fs[:9]):
    x,y=i%3*800,i//3*620
    W.paste(Image.open(f).convert('RGB').resize((800,600)),(x,y+20)); d.text((x+5,y+4),f,fill='white')
W.save('scratch/m.png')
