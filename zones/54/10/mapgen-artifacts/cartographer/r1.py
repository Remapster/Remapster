import re,json,subprocess
p='out/drawing.svg'; t=open(p).read()
def sub(a,b,n):
    global t
    assert t.count(a)==n,(a,t.count(a)); t=t.replace(a,b)
# F010: wall-32 starts here; floor-15 runs the same way round
sub('1016,812 L1015,803 L1012,799 L1009,799 L1007,797 L1006,792 L1005,792 L1005,786',
    '1016,812 L1015,809 L1004,809 L998,806 L997,793 L1000,789 L1005,788 L1005,786',2)
# F009
N9='671,1011 L677,1013 L684,1013 L690,1011 L696,1009'
m=re.search(r'<path id="floor-5" .*?/>',t).group(0)
f=m.replace('M671,1011 L667,1015 L667,1019 L669,1029 L673,1034 L678,1036 L685,1036 L696,1032 L699,1029 L702,1016 L701,1013 L696,1009','M'+N9)
f=f.replace(' M690,1016 L689,1022 L686,1022 L686,1023 L681,1022 L679,1019 L682,1014 L689,1015 Z','')
assert len(m)-len(f)>120
sub(m,f,1)
# F011
m=re.search(r'<path id="floor-9" .*?/>',t).group(0)
d=re.search(r' d="([^"]*)"',m).group(1)
subs=['M'+s.strip() for s in d.split('M')[1:]]
o=re.findall(r'\d+,\d+',subs[0])
a,b=o.index('686,1283'),o.index('680,1267'); c,e=o.index('660,1266'),o.index('655,1289')
S=['655,1289','662,1287','670,1285','677,1286','686,1283']
N=['660,1266','665,1269','671,1270','676,1267','680,1267']
main=o[:a]+S[::-1]+o[e+1:]
north=o[b:c]+N[:-1]
hole=[s for s in subs if s.startswith('M683,1275')]; assert len(hole)==1
P=lambda q:'M'+' L'.join(q)+' Z'
new=' '.join([P(main),P(north)]+[s for s in subs[1:] if s not in hole])
sub(m,m.replace(d,new),1)
open(p,'w').write(t)
sh=lambda *a:subprocess.run(['./mgpy','svgq.py',*a],check=True)
sh('rm','wall-65','wall-66')
w='<path id="auto" class="rm-s-wall" data-layer="walls" d="M%s"/>'
sh('add','middle-isles',w%N9)
sh('add','south-west-shore',w%' L'.join(N))
sh('add','south-west-shore',w%' L'.join(S))
