import json,re
t=json.load(open('decorator.feedback.json'))['remarks'][1]['text']
want={(int(a),int(b),int(c),int(d),bool(m)) for a,b,c,d,m in re.findall(r'\((\d+), (\d+)\) (\d), (\d+)( m)?',t)}
for f in ('decor.svg','map.svg'):
    got=set()
    for u in re.findall(r'<use[^>]*mesh-edge-\d[^>]*>',open(f).read()):
        k=int(re.search(r'mesh-edge-(\d)',u)[1]); m=re.search(r'rotate\((\d+) (\d+) (\d+)\)',u)
        got.add((int(m[2]),int(m[3]),k,int(m[1]),'scale(-1' in u))
    print(f,len(want),len(got),'missing',want-got,'extra',got-want)
