import re
p='out/report.md'; s=open(p).read()
s,n=re.subn(r"- `stops.geojson` says there is.*?\n(?=- )","",s,flags=re.S); assert n==1
open(p,'w').write(s)
