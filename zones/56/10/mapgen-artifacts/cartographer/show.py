import pickle,sys
from PIL import Image,ImageDraw
S,ids,_=pickle.load(open('scratch/cov.pkl','rb'));z=2;o=(720,850)
im=Image.new('RGB',(1400,1268),'white');d=ImageDraw.Draw(im)
c=dict(water='#9bc',beach='#edc',rock='#877',islands='#cb9');n=0
for g,i in zip(S,ids):
  P=lambda r:[((x-o[0])*z,(y-o[1])*z) for x,y in r.coords]
  col=c.get(i) or ['#fd9','#9d9','#d9d','#9dd'][sum(map(ord,i))%4]
  d.polygon(P(g.exterior),fill=col,outline='black')
  for h in g.interiors: d.polygon(P(h),fill='white',outline='black')
for g,i in zip(S,ids):
  if i in('water','rock'): d.polygon([((x-o[0])*z,(y-o[1])*z) for x,y in g.exterior.coords],outline='blue')
im.save('views/cov.png')
