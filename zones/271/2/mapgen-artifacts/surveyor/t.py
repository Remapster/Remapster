import re
s=open('views/walls-all.svg').read(); print(len(s), len(re.findall(r' d="([^"]+)"',s)))
