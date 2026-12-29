import re
for m in range(1,11):
    s=open(f'maps/{m}/decor.svg').read()
    t=re.findall(r'<(?:path|line|polyline)[^>]*>',s)
    st=[x for x in t if 'stair' in x]
    print('==',m,len(st))
    for x in st[:40]:
        i=re.search(r' id="([^"]*)"',x);d=re.search(r' (?:d|points)="([^"]*)"',x)
        print('  ',i and i[1],(d[1] if d else x)[:40],end=';')
    print()
    d=open(f'maps/{m}/drawing.svg').read()
    for x in re.findall(r'<[^>]*data-(?:hole|pit)[^>]*>',d): print('PIT',x[:330])
    for x in re.findall(r'<[^>]*(?:id="context[^>]*|data-layer="context"[^>]*)>',d): print('CTX',re.sub(r'\s+',' ',x)[:200])
