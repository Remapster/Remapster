import re
p='out/decor.svg'; s=open(p).read()
d=' '.join(f'M915,{y} L928,{y}' for y in range(1024,1060,5))
s,n=re.subn(r'(<path id="stairs\.sunken"[^>]* d=")[^"]*',lambda m:m[1]+d,s); assert n==1
open(p,'w').write(s)
p='out/report.md'; s=open(p).read()
s=s.replace('round r0\n','round r1\n',1).replace('Changed in this run:','Round r1: the cartographer took out ledge-5, which closed the head of the sunken stairs east of Firewater Circle. The stair lines there now run over the whole flight, from y 1024 to 1059, as in the texture map. Nothing else changed in this round.\n\nChanged in round r0:',1)
open(p,'w').write(s)
