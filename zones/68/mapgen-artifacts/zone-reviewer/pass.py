import json,subprocess,re
from PIL import Image,ImageDraw
P=json.load(open('passages.json'))['passages'];ims=[]
for p in P:
  a,b=p['maps'];row=[]
  for m in (a,b):
    x,y=map(int,p['px'][str(m)])
    for t in ('map','walkable'):
      o=subprocess.run(['./xi','crop','68',str(m),f'{x-60},{y-60}',f'{x+60},{y+60}','--zoom','3','--maps',t],capture_output=True,text=True)
      f=re.findall(r'(/\S+\.png)',o.stdout)
      if not f: print(o.stdout,o.stderr);continue
      im=Image.open(f[0]).convert('RGB').resize((360,360));d=ImageDraw.Draw(im);d.text((5,5),f'{m} {t} {x},{y}',fill='blue');row.append(im)
  ims.append(row)
for k in range(0,len(ims),4):
  s=Image.new('RGB',(1460,365*4),'white')
  for r,row in enumerate(ims[k:k+4]):
    for c,im in enumerate(row): s.paste(im,(c*365,r*365))
  s.save(f'scratch/pass{k//4}.png')
