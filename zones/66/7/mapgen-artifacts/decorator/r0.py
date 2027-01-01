import re
fl=re.search(r'<path id="floor-1"[^>]*? d="([^"]*)"',open('drawing.svg').read())[1]
hole=[s.strip() for s in re.findall(r'M[^M]*',fl) if s.startswith('M998,1216')]
assert len(hole)==1
s=open('out/decor.svg').read()
s,n=re.subn(r'(<path id="pool-south"[^>]*? d=")[^"]*"',lambda m:m[1]+hole[0]+'"',s); assert n==1
new='''<path id="hut-west" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M836,915 L847,915 L855,923 L855,933 L847,941 L836,941 L828,933 L828,923 Z"/>
<path id="hut-west-top" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M836,928 L839,924 L844,924 L847,928 L844,932 L839,932 Z"/>'''
s,n=re.subn(r'<path id="hut-west"[^>]*/>',new,s); assert n==1
open('out/decor.svg','w').write(s)
