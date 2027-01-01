import glob,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
areas={'F-5 exit':(690,600,900,760),'C-9 exit':(300,1130,440,1210),'M-10 exit':(1580,1150,1740,1330),'H-8 down':(960,890,1030,1070),'L-7':(1400,890,1540,1000)}
ims={}
for f in sorted(glob.glob('scratch/tone_*.png')): ims[f[13:-4]]=np.array(Image.open(f).convert('RGB')).astype(int)
b=ims['-60_60'];s=b.shape[0]//2048
for f,a in ims.items():
  o=[]
  for n,(x,y,X,Y) in areas.items():
    d=(a-b)[y*s:Y*s,x*s:X*s].sum(2)
    o.append(f'{n}: +{(d>6).sum()} -{(d<-6).sum()}')
  print(f,' | '.join(o))
k=['-60_60','-40_80','-72_48','-80_40']
k=[q for q in k if q in ims]
for n,(x,y,X,Y) in {'north':(690,560,960,760),'h8':(900,880,1060,1080),'se':(1560,1120,1760,1340),'sw':(290,1110,500,1230)}.items():
  c=[Image.fromarray(ims[q][y*s:Y*s,x*s:X*s].astype('uint8')) for q in k]
  w,h=c[0].size;im=Image.new('RGB',(w*2+10,h*2+10))
  for i,z in enumerate(c): im.paste(z,((i%2)*(w+10),(i//2)*(h+10)))
  im.save(f'scratch/cmp_{n}.png')
