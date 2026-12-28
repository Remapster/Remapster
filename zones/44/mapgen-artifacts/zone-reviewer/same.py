import re
D={m:[(i,d) for i,d in re.findall(r'<path id="(wall-[^"]*)"[^>]* d="([^"]*)"',open(f'maps/{m}/drawing.svg').read())] for m in '12'}
S={m:{d for _,d in D[m]} for m in D}
i0={m:[i for i,d in D[m] if d not in S['21'[int(m)-1]]] for m in D}
print(i0)
