import json,subprocess,copy
from concurrent.futures import ThreadPoolExecutor
b=json.load(open('labels.json'))
def t(a):
    dx,dy=a; d=copy.deepcopy(b)
    for l in d['labels']:
        if l['id']=='place.north-gate': l['type']='region'; l['label']['offset']=[71+dx,-11+dy]
    p=f'scratch/ng_{dx}_{dy}.json'; json.dump(d,open(p,'w'))
    r=subprocess.run(['./mgpy','svgq.py','labels','-l',p,'--label','place.north-gate'],capture_output=True,text=True).stdout
    return a,r.splitlines()[0]
with ThreadPoolExecutor(8) as e:
    R=list(e.map(t,[(x,y) for x in range(-16,16,2) for y in range(-16,1,2)]))
ok=[r for r in R if 'NOT OK' not in r[1]]
print(len(R),"tried, ok:",[r[0] for r in ok])
