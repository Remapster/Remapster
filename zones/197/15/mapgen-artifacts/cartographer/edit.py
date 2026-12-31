p='out/drawing.svg'; s=open(p).read()
a='L1386,1090 L1368,1096'; assert s.count(a)==2, s.count(a)
s=s.replace(a,'L1386,1090 L1374,1094 L1368,1096')
open(p,'w').write(s)
