from PIL import Image
import glob
f=sorted(glob.glob('views/sheet-*x10.png'))
im=[Image.open(x).convert('RGB').resize((620,640)) for x in f]
o=Image.new('RGB',(1860,1280))
for i,a in enumerate(im): o.paste(a,((i%3)*620,(i//3)*640))
o.save('views/all.png'); print(f)
