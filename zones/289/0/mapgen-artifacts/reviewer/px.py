from PIL import Image
import glob
for d in ('isl','isl2'):
  for f in sorted(glob.glob(f'scratch/{d}/*')): print(f)
import re
def c(f,o,z,pts):
  im=Image.open(f).convert('RGB')
  return [im.getpixel((int((x-o[0])*z),int((y-o[1])*z))) for x,y in pts]
for m in('map','original'):
  a=glob.glob(f'scratch/isl/{m}-*.png')
  b=glob.glob(f'scratch/isl2/{m}-*.png')
  if a: print(m,'outer island, land:',c(a[0],(540,560),4,[(692,665),(600,600)]))
  if b: print(m,'east outer, terrace:',c(b[0],(1190,980),3,[(1478,1060),(1400,1000)]))
