import json
s=open('scratch/draw.py').read()
import re
s=s.replace("poly([(1098,1072),(1107,1074),(1113,1084),(1114,1104),(1104,1104),(1104,1084),(1098,1081)],CTX)\n","")
s=s.replace("k=tuple(x for x,_ in ks)","k=tuple(x for x,_ in ks)\n    if len(k)>2: print('odd',a,b,k); continue")
open('scratch/draw.py','w').write(s)
o=json.load(open('scratch/l1.json'))
o.append(['cavern-mouths','<path id="floor-107" class="rm-f-floor_field" data-layer="context" data-covered="yes" d="M1098,1072 L1107,1074 L1113,1084 L1114,1104 L1104,1104 L1104,1084 L1098,1081 Z"/>'])
json.dump(o,open('scratch/l1.json','w'))
