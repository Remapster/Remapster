s=open('map.svg').read()
for k in ['<g id="shading.gen.tone">','<g id="terrain.gen.tone"','<g id="tone"','<g id="shading.gen.drops">']:
    i=s.find(k); print(k,i, s[i:i+700].replace('\n',' '),'\n')
i=s.find('<g id="tone"'); j=s.find('</g>',i); print(j-i)
import re
print(re.findall(r'id="([^"]*(?:tone|height|shade)[^"]*)"',s)[:40])
print(re.findall(r'fill="[^"]*"',s[i:j])[:40])
