import re
W,F={}, {}
names={'west-chamber':'West Chamber','west-crossing':'West Crossing','north-walk':'North Walk','great-hall':'Great Hall','middle-walk':'Middle Walk','east-crossing':'East Crossing','east-chamber':'East Chamber'}
my=lambda P:[(x,2048-y) for x,y in P]
mx=lambda P,c:[(2*c-x,y) for x,y in P]
def ns(P): return [P,my(P)]
Ao=[(256,1015),(256,992),(312,992),(312,1008),(328,1008),(328,968),(440,968),(440,1008),(456,1008),(456,992),(568,992),(568,1008),(576,1008)]
Ai=[(256,1015),(351,1015),(351,991),(417,991),(417,1015),(576,1015)]
W['west-chamber']=ns(Ao)+ns(Ai)
W['east-chamber']=[mx(p,1024) for p in W['west-chamber']]
F['west-chamber']=Ai+my(Ai)[::-1]; F['east-chamber']=mx(F['west-chamber'],1024)
Bo=[(576,1008),(584,1008),(584,968),(624,968),(624,952),(608,952),(608,896),(631,896)]
Bi=[(576,1015),(608,1015),(608,1004),(620,1004),(620,992),(631,992),(631,896)]
b=ns(Bo)+ns(Bi); b+=[mx(p,640) for p in b]
W['west-crossing']=b; W['east-crossing']=[[(x+768,y) for x,y in p] for p in b]
f=Bi+mx(Bi,640)[::-1]; f=f+my(f)[::-1]
F['west-crossing']=f; F['east-crossing']=[(x+768,y) for x,y in f]
low=[(704,1040),(712,1040),(712,1056),(824,1056),(824,1040),(832,1040)]
n1=[(704,1015),(759,1015),(759,951)];n2=[(777,951),(777,1015),(832,1015)]
W['north-walk']=[[(704,1008),(712,1008),(712,992),(736,992),(736,968),(752,968),(752,951)],[(784,951),(784,968),(800,968),(800,992),(824,992),(824,1008),(832,1008)],n1,n2,low,[(704,1033),(832,1033)]]
F['north-walk']=n1+n2+[(832,1033),(704,1033)]
Do=[(832,1008),(840,1008),(840,968),(1208,968),(1208,1008),(1216,1008)]
Di=[(832,1015),(863,1015),(863,991),(1185,991),(1185,1015),(1216,1015)]
W['great-hall']=ns(Do)+ns(Di);F['great-hall']=Di+my(Di)[::-1]
m=[(x+512,y) for x,y in low]
W['middle-walk']=ns(m)+ns([(1216,1015),(1344,1015)]);F['middle-walk']=[(1216,1015),(1344,1015),(1344,1033),(1216,1033)]
C={'west-chamber':[(256,1015),(216,1015),(216,1033),(256,1033)],'east-chamber':[(1792,1015),(1832,1015),(1832,1033),(1792,1033)],'north-walk':[(759,951),(759,915),(777,915),(777,951)]}
C2={}
for n,o in(('west-crossing',0),('east-crossing',768)):
  c=[(631+o,896),(631+o,856),(649+o,856),(649+o,896)];C2[n]=[c,my(c)]
d=lambda P:'M'+' L'.join(f'{x},{y}' for x,y in P)
s=open('drawing.svg').read();out=''
for a in names:
  out+=f'<g id="{a}" data-name="{names[a]}">\n'
  out+=f'<path id="floor-{a}" class="rm-f-floor_built" data-layer="floor-L0" d="{d(F[a])} Z"/>\n'
  for i,c in enumerate(C2.get(a,[C[a]] if a in C else [])): out+=f'<path id="context-{a}-{i+1}" class="rm-f-floor_built" data-layer="context" d="{d(c)} Z"/>\n'
  for i,w in enumerate(W[a]): out+=f'<path id="wall-{a}-{i+1}" class="rm-s-wall_built" data-layer="walls" d="{d(w)}"/>\n'
  out+='</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',out+'</svg>'))
