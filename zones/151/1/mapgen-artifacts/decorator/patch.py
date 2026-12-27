p='scratch/decor.py';t=open(p).read()
t=t.replace("""    p=' '.join(p.split()[:-1])+' Z'
""","""    q=[tuple(map(float,a.strip('ML').split(','))) for a in p.split()[:-1]]
    cx=sum(a for a,b in q)/len(q);cy=sum(b for a,b in q)/len(q)
    q=[(a-(a-cx)/math.hypot(a-cx,b-cy)*1.2,b-(b-cy)/math.hypot(a-cx,b-cy)*1.2) for a,b in q]
    p='M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in q)+' Z'
""").replace('import re','import math,re')
open(p,'w').write(t)
