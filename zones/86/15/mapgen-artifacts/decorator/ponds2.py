import re,json
d=open('drawing.svg').read();s=open('out/decor.svg').read()
wall=lambda n:re.search(rf'id="{n}".*? d="([^"]+)"',d).group(1)
fl=re.findall(r'[\d.]+,[\d.]+',re.search(r'id="floor-1".*? d="([^"]+)"',d).group(1))
def run(a,b):
    i,j=fl.index(a),fl.index(b);assert i<j;return fl[i:j+1]
for n,w,a,b,x in(('northeast','wall-1','1220,870','1242,889',['1224,870']),('south','wall-2','1050,1093','1030,1112',[]),('northwest','wall-3','934,948','950,932',[])):
    sh=run(a,b);W=wall(w);r=sh[::-1]if n!='south' else sh[::-1]
    print(n,len(sh),r)
    edge='M'+' L'.join(r)
    pond=W+' L'+' L'.join([p for p in r if not W.endswith(p)]+x)+' Z'
    for i,v in((f'pond-{n}',pond),(f'pond-{n}-edge',edge)):
        s,k=re.subn(rf'(id="{i}".*? d=")[^"]+',lambda m:m.group(1)+v,s);assert k==1
open('out/decor.svg','w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='angular-shores']
json.dump(h,open('out/handoff.json','w'),indent=1)
