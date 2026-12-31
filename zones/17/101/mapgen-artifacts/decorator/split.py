import re
p='out/decor.svg';s=open(p).read()
R={'north-w':(960,540,26,10),'north-e':(1062,540,26,10),'south-w':(960,1242,26,10),'south-e':(1062,1242,26,10),'west-n':(668,832,10,26),'west-s':(668,934,10,26),'east-n':(1370,832,10,26),'east-s':(1370,934,10,26)}
for n,(x,y,w,h) in R.items():
  s=s.replace(f'<path id="pier.{n}" class="rm-f-paper rm-s-building"',f'<rect id="pier.{n}.fill" class="rm-f-paper" data-layer="landmarks" x="{x}" y="{y}" width="{w}" height="{h}"/>\n<path id="pier.{n}" class="rm-s-building"')
open(p,'w').write(s)
