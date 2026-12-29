import re,json,collections
for i in range(1,16):
    print('=====',i)
    print(' frame',json.dumps(json.load(open(f'maps/{i}/frame.json')))[:700])
    print(' gm',json.dumps(json.load(open(f'maps/{i}/gamemap.json')))[:400])
    for f in ('decor','drawing'):
        s=open(f'maps/{i}/{f}.svg').read()
        el=re.findall(r'<(?:path|rect|polygon|polyline|line|use|circle|g)\b[^>]*>',s)
        c=collections.Counter()
        for e in el:
            a=re.search(r'class="([^"]*)"',e); c[a.group(1) if a else e[:60]]+=1
        print(' ',f,dict(c))
