import re
s=open('map.svg').read()
i=s.index('id="context.sides"');d=s[i:s.index('/>',i)]
for sub in re.split(r'(?=M)',d.split(' d="')[1])[1:]:
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
    print([round(v*4) for v in (min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2]))],len(n)//2)
i=s.index('id="rm-way-fade"');print(s[i-50:i+1800])
