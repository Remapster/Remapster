import re
s=open('decor.svg').read()
for i in re.findall(r'<[^>]*id="(conifer-\d+)"[^>]*>',s): pass
for m in re.finditer(r'<[^>]*id="(?:conifer-\d+|islet[^"]*|water[^"]*)"[^>]*>',s): print(m.group(0)[:400])
