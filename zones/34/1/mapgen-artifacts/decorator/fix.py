import re
p='out/decor.svg';s=open(p).read()
P={'n1':[883,887,891],'n2':[911,915,919],'w1':[922,926,930],'w2':[949,953,957],'e1':[1091,1095,1099],'e2':[1118,1122,1126]}
for n,v in P.items():
  for k,a in enumerate(v,1):
    pts=f'1019,{a} 1029,{a}' if n[0]=='n' else f'{a},1019 {a},1029'
    s,c=re.subn(rf'(<polyline id="stair-{n}-{k}"[^>]*points=")[^"]*',lambda m:m[1]+pts,s);assert c==1
open(p,'w').write(s)
