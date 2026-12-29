from PIL import Image
import glob
f=sorted(glob.glob('views/sheet-walkable*x16*.png')); im=[Image.open(x).convert('RGB') for x in f]
im=[i.resize((i.width*2//3,i.height*2//3)) for i in im]
o=Image.new('RGB',(sum(i.width for i in im),max(i.height for i in im))); x=0
for i in im: o.paste(i,(x,0)); x+=i.width
o.save('scratch/mont3.png'); print(o.size,f)
