import re
s=open('map.svg').read()
i=s.index('id="walls.gen.L0"'); seg=s[i:i+60000]
j=seg.find('</g></g>'); seg=seg[:j if j>0 else None]
for m in re.finditer(r'<g id="(wall-[^"]+)"[^>]*>(.*?)</g>',seg,re.S):
    print(m.group(1), re.sub(r'\s+',' ',m.group(2))[:900])
k=s.rfind('<g',0,i); print(s[k-600:k+100])
print(re.findall(r'\.rm-m-wall_built\{[^}]*\}',s), re.findall(r'<svg[^>]*>',s)[:2])
