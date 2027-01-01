import subprocess,json,re
for y0 in (828,1148):
  for dy in (1,2.5,4,5.5,7,8):
    y=y0+dy
    a=[]
    xs=[1336+i for i in range(0,30)]
    for t in ('L0','L1'):
        o=subprocess.run(['./mgpy','measure.py','at']+[str(v) for x in xs for v in (x,y)]+['--trim',t,'--json'],capture_output=True,text=True)
        a.append(o.stdout.strip() or o.stderr)
    if y0==828 and dy==1: print(a[0][:300])
    def hs(s):
        try: d=json.loads(s)
        except Exception: return s[:200]
        d=d if isinstance(d,list) else d.get('points',d)
        r=[]
        for p in d:
            v=[x for k,x in (p.get('heights') or p).items() if k in('L0','L1')] if isinstance(p,dict) else p
            r.append(v[0] if v else None)
        return r
    print(y,'L0',hs(a[0]));print(y,'L1',hs(a[1]))
