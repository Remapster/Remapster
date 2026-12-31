import glob,os
from PIL import Image
f=sorted([p for p in glob.glob('views/*.png') if Image.open(p).size==(1024,768)],key=os.path.getmtime)
print(f)
s=Image.new('RGB',(2048,768*((len(f)+1)//2)))
for i,p in enumerate(f): s.paste(Image.open(p).convert('RGB'),(i%2*1024,i//2*768))
s.resize((s.width*3//4,s.height*3//4)).save('scratch/sheet.png')
