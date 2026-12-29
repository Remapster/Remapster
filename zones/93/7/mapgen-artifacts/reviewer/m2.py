from PIL import Image
import glob
f=sorted(set(glob.glob('views/*of17.png')+glob.glob('views/*of-17.png')+glob.glob('views/*map17*.png')+glob.glob('views/view_992_931*.png')))
o=Image.new('RGB',(1800,1200))
for i,p in enumerate(f): print(i,p); o.paste(Image.open(p).convert('RGB').resize((900,600)),(i%2*900,i//2*600))
o.save('scratch/m2.png')
