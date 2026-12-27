from PIL import Image
import glob,sys
fs=sorted(f for f in glob.glob('views/sheet-*-x5-*.png'))
for i,f in enumerate(fs):
    im=Image.open(f); im.thumbnail((900,1000)); fs[i]=im
W=Image.new('RGB',(2700,2000),'white')
for i,im in enumerate(fs): W.paste(im,((i%3)*900,(i//3)*1000))
W.save('scratch/m.png')
vs=['views/view_640_680_yaw0_pitch-20_low.png','views/view_1100_1330_yaw0_pitch-20_low.png','views/view_960_1000_yaw0_pitch-20_low.png']
W=Image.new('RGB',(3072,768))
for i,v in enumerate(vs): W.paste(Image.open(v),(i*1024,0))
W.save('scratch/v.png')
