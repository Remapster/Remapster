import re
s=open('preview/map.svg').read()
for m in list(re.finditer(r'<g [^>]*>',s))[:60]: print(m.start(),m[0][:200])
print(re.findall(r'<filter[^>]*>',s)[:20])
i=s.find('id="floor-200"'); print(s[i-300:i+300])
i=s.find('id="cliff-faces"'); print(s[i-300:i+100])
