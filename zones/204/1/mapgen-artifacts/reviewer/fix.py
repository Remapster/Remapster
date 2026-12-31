p='out/report.md';s=open(p,encoding='utf-8').read()
a="The way round is by G-9, G-8, H-8 and the rest of the map."
b="There is no way round on this map: all three ways between the north-western halls and the rest (E-8, H-7, H-6) lead only out of them. People get in by the passages to 204/15 in the west (E-7) and to 204/14 (G-6), which fits the remark rubble-arrows."
assert s.count(a)==1
s=s.replace(a,b)
c="and about 1.2 in the middle."
assert s.count(c)==1
s=s.replace(c,"and about 1.2 in the middle. The upper steps of the southern one have the same heights.")
open(p,'w',encoding='utf-8').write(s)
