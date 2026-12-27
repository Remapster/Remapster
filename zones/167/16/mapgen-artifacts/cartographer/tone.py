import re
s=open('preview/map.svg').read()
for m in re.finditer(r'<path id="(tone[^"]*)" fill="([^"]*)"[^>]*? d="([^"]*)"',s):
    n=[float(x)*4 for x in re.findall(r'-?\d+\.?\d*',m[3])]; print('  ',m[1],m[2],[round(v) for v in (min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2]))])
