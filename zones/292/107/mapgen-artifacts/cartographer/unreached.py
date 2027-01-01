import json,re
ids=json.load(open('findings.json'))['findings'][0]['ids']
s=open('out/drawing.svg').read()
for i in ids:
    s,n=re.subn(r'(<path id="%s" class="rm-s-wall_built" data-layer="walls")( d=)'%i,r'\1 data-unreached="1"\2',s)
    assert n==1,i
open('out/drawing.svg','w').write(s)
print(len(ids),s.count('data-unreached="1"'))
