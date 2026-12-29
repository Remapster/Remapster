import glob
from PIL import Image
for n,c in (('A',(1,8,14)),('B',(9,16,10))):
    im=[Image.open(glob.glob(f'maps/{i}/views/sheet-map+texture*.png')[0]).convert('RGB') for i in c]
    im=[x.resize((int(x.width*1300/x.height),1300)) for x in im]
    o=Image.new('RGB',(sum(x.width for x in im),1300));X=0
    for x in im: o.paste(x,(X,0));X+=x.width
    o.save(f'scratch/{n}.png')
im=[Image.open(glob.glob(f'maps/{i}/views/sheet-map+texture*height*-x8.png')[0]).convert('RGB') for i in (16,3,5,13)]
o=Image.new('RGB',(max(x.width for x in im),sum(x.height for x in im)));Y=0
for x in im: o.paste(x,(0,Y));Y+=x.height
o.save('scratch/C.png')
