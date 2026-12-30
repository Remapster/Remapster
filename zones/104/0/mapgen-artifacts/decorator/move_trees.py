import re
f='out/decor.svg'; s=open(f).read()
# id: (middle x, foot y, width, height)
new={'tree-34':(731,1350,28.8,50.4),'tree-35':(977,1353,28.8,50.4),'tree-39':(1060,1101,28.8,50.4),
     'tree-54':(932,1160,28.8,50.4),'tree-31':(1011,1262,28.8,50.4),'tree-23':(901,1158,33.6,58.8)}
for i,(cx,fy,w,h) in new.items():
    old=re.search(r'<use id="%s" [^>]*/>'%i,s)[0]
    print(old)
    t=f' transform="translate({2*cx} 0) scale(-1 1)"' if 'scale(-1' in old else ''
    n=f'<use id="{i}" href="#rm-conifer" data-layer="decorations" x="{cx-w/2:.1f}" y="{fy-h:.1f}" width="{w}" height="{h}"{t}/>'
    s=s.replace(old,n)
open(f,'w').write(s)
