import re
p='out/decor.svg'; s=open(p).read()
m=re.search(r'<g id="tenshodo-way"[^>]*>\n(.*?\n)</g>\n',s); s=s.replace(m.group(0),'')
h='<g id="inn-passage" data-name="Passage from the inn to the hall">\n'; assert h in s
open(p,'w').write(s.replace(h,h+m.group(1)))
