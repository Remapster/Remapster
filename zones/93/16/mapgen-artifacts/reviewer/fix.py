p='out/review-delta.json'; s=open(p).read()
for a,b in (("within 1 px at (1111,1050) to (1110,1050)","within 1 px at (1110.5,1050) to (1109.5,1050)"),("at (1117,1049))","at (1117,1048))")):
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
import json; json.loads(s); print('ok')
