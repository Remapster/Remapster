import re
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
R=[(8,13),(32,37),(80,85),(104,109),(152,157),(176,181),(227,232),(251,256),(348,349),(362,363),(390,393),(414,417)]
want={f'wall-{i}' for a,b in R for i in range(a,b+1)}
marked=set(re.findall(r'<path id="([^"]+)"[^>]*data-pit="1"',s))
print(len(want),len(marked),want==marked)
assert want==marked
open(p,'w',encoding='utf-8',newline='').write(s.replace(' data-pit="1"',''))
