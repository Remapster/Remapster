from PIL import Image
import glob
a=sorted(glob.glob('views/a/map*.png')); b=[p.replace('/a/','/b/') for p in a]; w=[p.replace('[path]','[path]') for p in a]
S=Image.new('RGB',(1600,1200))
for r,l in enumerate((a,b,w)):
  for i,p in enumerate(l): S.paste(Image.open(p).convert('RGB').resize((400,400)),(i*400,r*400))
S.save('views/sheet1.png')
c=sorted(glob.glob('views/c/map*.png'))
S=Image.new('RGB',(1440,1440))
for i,p in enumerate(c):
  for r,k in enumerate(('map','texture.L0','walkable.L0')): S.paste(Image.open(p.replace('/map','/'+k)).convert('RGB').resize((480,480)),(i*480,r*480))
S.save('views/sheet2.png')
