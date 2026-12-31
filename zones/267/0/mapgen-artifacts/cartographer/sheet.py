from PIL import Image
import glob
f=sorted(glob.glob('views/map-*-x8.png'));print(f)
ims=[Image.open(x).convert('RGB').resize((400,400)) for x in f]
s=Image.new('RGB',(1640,1230))
for i,m in enumerate(ims): s.paste(m,(i%4*410,i//4*410))
s.save('scratch/sheet.png')
