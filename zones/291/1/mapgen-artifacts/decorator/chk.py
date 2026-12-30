import re
W={m[0]:m[1].split() for m in re.findall(r'<polyline id="([^"]+)"[^>]*points="([^"]+)"',open('drawing.svg').read())}
D=open('out/decor.svg').read()
for m in re.findall(r'id="(water\.[^"]+)"[^>]*d="([^"]+)"',D):
    P={f'{a},{b}' for a,b in re.findall(r'(-?\d+) (-?\d+)',m[1])}
    print(m[0],len(P),'not on any bank:',[p for p in P if not any(p in w for w in W.values())])
print({k:v for k,v in W.items() if int(k.split('-')[1] if k[5:].isdigit() else 0)>44 and int(k[5:])<67})
