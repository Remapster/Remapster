import re,json
p='out/drawing.svg';s=open(p).read()
def d(i): return re.search(r'id="%s"[^>]* d="([^"]*)"'%i,s)[1]
ridge=d('wall-t3eaf6').replace('M','L',1)         # 997,1290 -> 1061,1204
inner=d('wall-tfc3e0').replace('M','L',1).split() # 997,1271 -> 1060,1245
inner=' '.join(inner[::-1])
old='M974,1294 L997,1294 L997,1272 L974,1272 Z'
assert s.count(old)==1
# canal and bank are one opening: they share the canal's east side. West edge between the two free ends lies inside the building.
new=f'M974,1294 L997,1294 {ridge} L1057,1212 L1059,1225 L1056,1241 {inner} L997,1272 L974,1272 Z M904,1198 L908,1193 L920,1193 L922,1202 L918,1214 L909,1217 Z'
s=s.replace(old,new)
for i in('wall-tad6d6','wall-t59d9e'):
    s,n=re.subn(r'(id="%s" class="[^"]*" data-layer="walls")'%i,r'\1 data-unreached="1"',s);assert n==1
open(p,'w').write(s)
