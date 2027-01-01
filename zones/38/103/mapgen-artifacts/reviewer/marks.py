import json,re
t=json.load(open('decorator.feedback.json'))['remarks'][1]['text']
want=sorted((int(a),int(b),int(n),int(r),bool(m)) for a,b,n,r,m in re.findall(r'\((\d+), (\d+)\) (\d), (\d+)( m)?',t))
got=[]
for l in open('decor.svg'):
    m=re.search(r'rm-mesh-edge-(\d)".*rotate\((\d+) (\d+) (\d+)\)(.*)',l)
    if m: got.append((int(m[3]),int(m[4]),int(m[1]),int(m[2]),'scale(-1' in m[5]))
print(len(want),len(got),want==sorted(got))
