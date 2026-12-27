import json,numpy as np,pickle
from PIL import Image,ImageDraw
from scipy import ndimage as N
from shapely.geometry import shape,Point
from shapely.ops import unary_union
Image.MAX_IMAGE_PIXELS=None
im=np.array(Image.open('heightmap.sea.webp'))
h=im[...,0]*50.3/255-12.14; ok=im[...,3]>0
sea=(ok&(h<2.0))[::2,::2]  # 2 per px
# structures (thin) belong to the sea: close boxes, pillars go by area
def box(x0,y0,x1,y1): sea[y0*2:y1*2,x0*2:x1*2]=True
box(1009,1240,1039,1550);box(1009,1632,1040,1691)
box(673,608,712,662);box(1336,608,1375,662);box(462,1248,520,1282);box(1528,1248,1586,1282)
yy,xx=np.mgrid[0:4096,0:4096]/2
sea|=((xx-1024)**2+(yy-1088)**2<200**2)
sea=N.binary_opening(sea,N.generate_binary_structure(2,1),iterations=2)
lab,n=N.label(sea);sea=lab==lab[1160*2,900*2]
land,n=N.label(~sea);a=N.sum(~sea,land,range(1,n+1))
for i in range(n):
  if a[i]<4*60: sea[land==i+1]=True
  elif a[i]<60000: c=N.center_of_mass(land==i+1);print('island',round(c[1]/2),round(c[0]/2),a[i]/4)
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
pickle.dump((sea,W),open('scratch/sea.pkl','wb'))
wi=Image.new('L',(4096,4096));d=ImageDraw.Draw(wi)
for g in getattr(W,'geoms',[W]):
  d.polygon([(x*2,y*2) for x,y in g.exterior.coords],fill=1)
  for r in g.interiors:d.polygon([(x*2,y*2) for x,y in r.coords],fill=0)
w=np.array(wi)>0
o=np.zeros((4096,4096,3),np.uint8)+240
o[sea]=(90,130,220);o[sea&w]=(110,200,120)
g=np.array(Image.open('gamemap.webp').convert('L').resize((4096,4096)))
g=g.astype(float)-N.uniform_filter(g.astype(float),60)
o[g<-9]=(200,60,40)
Image.fromarray(o[800:3560,800:3400]).resize((1300,1380)).save('scratch/sea.png')
Image.fromarray(o[800:3560,800:3400]).save('scratch/sea2.png')
