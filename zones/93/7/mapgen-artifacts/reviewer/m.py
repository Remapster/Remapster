from PIL import Image
import glob
f=sorted(glob.glob('views/*ofzone.png'))
o=Image.new('RGB',(1500,800))
for i,p in enumerate(f): print(i,p); o.paste(Image.open(p).convert('RGB').resize((500,400)),(i%3*500,i//3*400))
o.save('scratch/m.png')
