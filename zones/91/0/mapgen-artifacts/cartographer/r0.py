import re,math,json
p='out/drawing.svg';s=open(p).read()
def one(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
one('d="M1033,1592 L1039,1584"','d="M1033,1592 L1043,1577"')
ids=set(re.findall(r'id="(wall-\d+)"',s)); n=910
new=''
for d in('M1118,860 L1124,860','M1118,868 L1124,868','M1282,682 L1279,688','M1288,685 L1285,691'):
    while f'wall-{n}' in ids:n+=1
    ids.add(f'wall-{n}'); new+=f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n'
a=re.search(r'<path id="wall-t56644".*?/>\n',s).end()
s=s[:a]+new+s[a:]
open(p,'w').write(s)
print(new)
