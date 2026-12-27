import re,sys
s=open('preview/map.svg').read()
for i in sys.argv[1:]:
    for m in re.finditer(r'<path[^>]*%s[^>]*>'%re.escape(i),s): print(m.group(0)[:700],'\n')
