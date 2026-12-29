p='out/decor.svg'; s=open(p).read()
a="L1210,1216 L1328,1184 "; assert s.count(a)==1
open(p,'w').write(s.replace(a,"L1210,1216 L1214,1220 L1329,1220 L1327,1202 L1328,1184 "))
