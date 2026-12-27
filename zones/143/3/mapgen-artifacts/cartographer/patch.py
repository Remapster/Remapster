import re
s=open('scratch/draw.py').read()
a,rest=s.split('# shores\n'); sh,rest=rest.split('for x in (987',1)
sh=re.sub(r',1032\b',',1033',sh); sh=re.sub(r',1077\b',',1075',sh); sh=re.sub(r',1080\b',',1079',sh)
rest='for x in (987'+rest
i=rest.index('# platform'); j=rest.index('# south halls')
pl=rest[i:j].replace(',1046',',1047').replace(',1056',',1055').replace(',1062',',1063')
rest=rest[:i]+pl+rest[j:]
s=a+'# shores\n'+sh+rest
s=s.replace("'1124,984 1110,984 1110,995 1126,995'","'1124,984 1110,984 1110,995 1124,995'")
s=s.replace("# way to Waugh","w(SW,N,'854,1249 857,1253 864,1257 867,1264')\nw(SW,N,'864,1229 862,1235 856,1239')\n# way to Waugh",1)
s=s.replace('data-layer="context" d=','data-layer="context"{"" if a==H else chr(32)+chr(100)+"ata-covered="+chr(34)+"no"+chr(34)} d=')
open('scratch/draw.py','w').write(s)
