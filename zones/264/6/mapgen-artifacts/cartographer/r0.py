import json
p='out/drawing.svg'; s=open(p).read()
o='d="M960,1022 L967,1038 L974,1050"'; assert s.count(o)==1
open(p,'w').write(s.replace(o,'d="M960,1022 L961,1034 L964,1040 L970,1050"'))
