p='out/drawing.svg'; s=open(p).read()
hole='M1028,1024 L1034,1026 L1036,1029 L1035,1032 L1030,1037 L1025,1035 L1023,1030 Z'
old='<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_field" d="'
assert s.count(old)==1 and '1152 Z' not in hole
i=s.index(old); j=s.index(' Z"/>',i)
s=s[:i]+old.replace(' d="',' fill-rule="evenodd" d="')+s[i+len(old):j]+' Z '+hole+'"/>'+s[j+5:]
open(p,'w').write(s)
