import re
P=r'<path id="([^"]+)"([^>]*) d="([^"]+)"/>'
key=lambda d:frozenset(re.findall(r'\d+,\d+',d))
old={key(d):i for i,_,d in re.findall(P,open('scratch/old.svg').read()) if i[:4]=='wall'}
s=open('out/drawing.svg').read(); n=[max(int(i[5:]) for i in old.values() if i[5:].isdigit())]
used=set()
def f(m):
    i,r,d=m.groups()
    if i[:4]!='wall': return m[0]
    k=old.get(key(d))
    if k and k not in used: i=k
    else: n[0]+=1; i=f'wall-{n[0]}'
    used.add(i); return f'<path id="{i}"{r} d="{d}"/>'
s=re.sub(P,f,s); open('out/drawing.svg','w').write(s)
print('kept',len(used&set(old.values())),'new',len(used-set(old.values())))
