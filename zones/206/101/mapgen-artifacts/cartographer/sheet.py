from PIL import Image,ImageDraw
import glob
f=sorted(glob.glob('scratch/v/*.png'));f=[x for x in f if 'sheet' not in x]
W=Image.new('RGB',(4*640,-(-len(f)//4)*480))
for i,n in enumerate(f):
  im=Image.open(n).convert('RGB').resize((640,480));ImageDraw.Draw(im).text((5,5),n,fill='red');W.paste(im,(i%4*640,i//4*480))
W.save('scratch/v/sheet.png')
