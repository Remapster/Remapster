import re,json,collections
for i in range(1,16):
    print('=====',i)
    for f in ('decor','drawing'):
        s=open(f'maps/{i}/{f}.svg').read()
        c=collections.Counter()
        for e in re.findall(r'<(?:path|rect|polygon|polyline|line|use|circle)\b[^>]*>',s):
            a=re.search(r'class="([^"]*)"',e); l=re.search(r'data-layer="([^"]*)"',e)
            c[(a and a.group(1),l and l.group(1))]+=1
            if f=='decor' and a and ('water' not in a.group(1)): 
                if 'stair' in a.group(1): continue
                print('   ',e[:230])
        print(f,{'|'.join(map(str,k)):v for k,v in c.items()})
