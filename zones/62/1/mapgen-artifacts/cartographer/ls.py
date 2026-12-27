import re
s=open('walls.svg').read()
for m in re.finditer(r'<path ([^>]*)/>',s):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[1]))
    t={a['data-trace'],*a.get('data-also','').split()}
    if 'halls' in t and re.fullmatch(r'M(\d+),(\d+) L(\d+),(\d+)',a['d']): print(a['id'],a['d'],a.get('data-kind'),a['data-h'],sorted(t))
