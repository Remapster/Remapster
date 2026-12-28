import re
p='out/drawing.svg'; s=open(p).read()
o='L974,1560 L981,1560 L981,1630 L857,1630'; assert s.count(o)==1
s=s.replace(o,'L974,1560 L1069,1560 L1069,1630 L857,1630')
o='M981,1560 L1069,1560 L1069,1630 L981,1630 Z'; assert s.count(o)==1
s=s.replace(o,'M974,1560 L974,1500 L1076,1500 L1076,1560 Z')
open(p,'w').write(s)
