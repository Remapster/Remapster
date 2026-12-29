import re
from PIL import Image
import glob
S=glob.glob('scratch/whole2/*.png')
ims={m:Image.open([f for f in S if f'/{m}-' in f][0]).convert('RGB') for m in('map','original')}
pts={'NW':[(692,665),(705,650),(680,672),(745,608)],'N':[(1230,585),(1245,580),(1215,575)],'E':[(1478,1040),(1470,1060),(1485,1075)],'W':[(618,1200),(610,1190),(625,1215)],'ring':[(1024,815),(850,960)],'terrace 40':[(765,760),(925,1130)],'bridge':[(1024,1240)],'court 8':[(805,690)],'tower landing 41':[(1024,600)]}
for k,v in pts.items():
  for m,i in ims.items(): print(k,m,[i.getpixel((x-64,y-64)) for x,y in v])
