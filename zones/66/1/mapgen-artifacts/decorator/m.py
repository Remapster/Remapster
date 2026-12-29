from PIL import Image,ImageDraw
import glob
f=sorted(glob.glob('views/view*pitch10_low-filter-dark.png'))
W=Image.new('RGB',(1440,1240))
for i,p in enumerate(f):
    W.paste(Image.open(p).convert('RGB'),(i%3*480,i//3*410)); ImageDraw.Draw(W).text((i%3*480+5,i//3*410+5),p[11:40],fill='white')
W.save('views/trees.png')
