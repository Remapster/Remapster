import re
t=open('scratch/slope.py').read()
t=t[:t.index("i=Image.fromarray(c)")]
exec(t)
gap=[]
for nme,(x0,y0,x1,y1) in {'a':(840,1120,970,1260),'b':(880,615,980,705)}.items():
  k=9;i=Image.fromarray(c).crop((x0,y0,x1,y1)).resize(((x1-x0)*k,(y1-y0)*k),0);d=ImageDraw.Draw(i)
  for y in range(y0,y1,5):
    for x in range(x0,x1,5):
      if ok[y,x]: d.text(((x-x0)*k,(y-y0)*k),'%.1f'%h[y,x],fill=(0,0,0))
  for x in range(x0,x1,20): d.text(((x-x0)*k,0),'x%d'%x,fill=(0,0,255))
  for y in range(y0,y1,20): d.text((0,(y-y0)*k+10),'y%d'%y,fill=(0,0,255))
  gap.append(i)
W_=max(g.width for g in gap);o=Image.new('RGB',(W_,sum(g.height for g in gap)+10));y=0
for g in gap:o.paste(g,(0,y));y+=g.height+10
o.save('scratch/gap.png')
