import re,runpy,sys
f='out/decor.svg'; s=open(f).read()
new={'tree-17':(1322,928.9,30.4,53.2),'tree-20':(1153,995.8,28.8,50.4),'tree-22':(854,1172.1,33.6,58.8),'tree-23':(902,1162,28.8,50.4),
'tree-34':(730,1350,28.8,50.4),'tree-40':(904,1427.9,30.4,53.2),'tree-41':(988,1463.9,30.4,53.2),'tree-51':(800,1046.8,28.8,50.4),
'tree-5':(831,904,28.8,50.4),'tree-50':(864,904,28.8,50.4)}
for i in ('tree-47','tree-55'): s=re.sub(r' *<use id="%s" [^>]*/>\n'%i,'',s)
for i,(cx,fy,w,h) in new.items():
    old=re.search(r'<use id="%s" [^>]*/>'%i,s)[0]
    t=f' transform="translate({2*cx} 0) scale(-1 1)"' if 'scale(-1' in old else ''
    s=s.replace(old,f'<use id="{i}" href="#rm-conifer" data-layer="decorations" x="{cx-w/2:.1f}" y="{fy-h:.1f}" width="{w}" height="{h}"{t}/>')
# road: a hair away from ledge-306 and ledge-316
assert 'L1258,831 L1259,846' in s or 'L1259,846 L1258,831' in s
s=s.replace('L1259,846 ','L1261,846 ').replace('L849,1104 L851,1105','L850,1103 L852,1104')
open(f,'w').write(s)
