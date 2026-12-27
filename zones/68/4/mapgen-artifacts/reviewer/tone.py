import re
s=open('map.svg').read()
i=s.index('<g id="shading.gen.tone">'); g=s[i:s.index('<g id="shading.gen.drops">')]
for m in re.finditer(r'<path id="(tone[^"]*)" ([^>]*?) d="([^"]*)"',g):
    n=[float(v)*4 for v in re.findall(r'-?\d+\.\d+|-?\d+',m[3])]
    print(m[1],m[2],'x',min(n[::2]),max(n[::2]),'y',min(n[1::2]),max(n[1::2]),'subpaths',m[3].count('M'))
