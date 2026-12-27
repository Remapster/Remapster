import re
p='out/decor.svg'; s=open(p).read()
D={'house-north':'M886,912 L891,907 L901,907 L906,911 L903,914 L899,917 L893,917 L889,914 Z',
'house-south':'M886,1009 L889,1006 L893,1003 L899,1003 L903,1006 L906,1009 L901,1013 L891,1013 Z',
'house-west':'M1071,982 L1074,985 L1076,989 L1076,995 L1074,999 L1071,1002 L1068,997 L1067,992 L1068,987 Z',
'house-east':'M1142,1137 L1145,1134 L1149,1132 L1155,1132 L1159,1134 L1162,1137 L1158,1140 L1147,1141 Z'}
for k,d in D.items(): s=re.sub(r'(<path id="%s"[^>]* d=")[^"]+'%k,lambda m:m.group(1)+d,s)
open(p,'w').write(s)
