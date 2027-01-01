import glob,os
from PIL import Image
f=sorted([p for p in glob.glob('views/*.png') if Image.open(p).size==(640,480)],key=os.path.getmtime)[-8:]
s=Image.new('RGB',(1280,1920))
for i,p in enumerate(f): s.paste(Image.open(p).convert('RGB'),(i%2*640,i//2*480)); print(p)
s.save('scratch/sheet.png')
