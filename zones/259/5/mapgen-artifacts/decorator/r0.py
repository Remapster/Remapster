import re
s=open('out/decor.svg').read()
s,n=re.subn(r'<path id="stair\.south-room-\d"[^>]*/>\n','',s); assert n==6
V=lambda x,y:f"M{x-16},{y-8} L{x+16},{y-8} L{x+16},{y+8} L{x-16},{y+8} Z"
H=lambda x,y:f"M{x-8},{y-16} L{x+8},{y-16} L{x+8},{y+16} L{x-8},{y+16} Z"
A={'north-chamber':[V(960,736),H(896,800)],
'west-walk':[V(832,992),V(832,1120),H(768,1056)],
'west-chamber':[H(640,1056)],
'middle-hall':[H(896,928),H(1152,928),H(1152,1056)],
'north-east-walk':[V(1344,864),H(1280,928)],
'east-chamber':[H(1280,1056)],
'south-west-hall':[V(960,1120)],
'south-walk':[H(1024,1312),H(1152,1312)],
'south-room':[V(1088,1120)]}
assert sum(map(len,A.values()))==16
for a,l in A.items():
    s,n=re.subn(rf'(<path id="water\.{a}"[^>]* d="[^"]*)"',lambda m:m[1]+' '+' '.join(l)+'"',s); assert n==1
open('out/decor.svg','w').write(s)
