import re
from importlib import util
for m in (1,2,4,6,7,8,10,9):
    for f in ('drawing','decor'):
        s=open(f'maps/{m}/{f}.svg').read()
        for t in re.findall(r'<(?:path|polygon)[^>]*>',s):
            d=re.search(r'\b(?:d|points)="([^"]+)"',t)[1]; i=re.search(r'\bid="([^"]+)"',t)[1]; c=re.search(r'class="([^"]+)"',t)
            for k,sub in enumerate(re.split(r'(?<=[Zz])\s*',d)):
                n=list(map(float,re.findall(r'-?\d+\.?\d*',sub)))
                if len(n)<6: continue
                X=n[::2];Y=n[1::2]
                if max(X)-min(X)<80 and max(Y)-min(Y)<80 and ('Z' in sub or 'z' in sub) and 'context' not in t:
                    print(m,f,i,k,c and c[1],[round(v) for v in(min(X),min(Y),max(X),max(Y))],'pit' if 'data-pit' in t else '')
