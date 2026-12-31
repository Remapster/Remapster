import subprocess,json,sys
def prof(a,b,n=24):
    pts=[(round(a[0]+(b[0]-a[0])*i/n,1),round(a[1]+(b[1]-a[1])*i/n,1)) for i in range(n+1)]
    r=subprocess.run(['./mgpy','measure.py','at','--json','--trim','L0']+[str(v) for p in pts for v in p],capture_output=True,text=True)
    return pts,r.stdout or r.stderr
R={'K':[((1366,979),(1386,983)),((1367,988),(1386,988)),((1366,994),(1380,1000)),((1363,1001),(1373,1006)),((1374,972),(1386,977))],
'G':[((853,980),(849,992)),((858,979),(854,994)),((864,979),(860,997)),((870,978),(870,1000)),((877,980),(878,1000)),((882,983),(881,1000))],
'H':[((1046,1044),(1042,1056)),((1050,1044),(1047,1058)),((1056,1045),(1053,1062)),((1063,1046),(1063,1064)),((1070,1046),(1072,1064)),((1075,1046),(1075,1064))]}
first=1
for k,L in R.items():
    for a,b in L:
        p,o=prof(a,b)
        if first: print(o[:500]); first=0
        try:
            d=json.loads(o); d=d if isinstance(d,list) else d.get('points',d)
            hs=[]
            for q,x in zip(p,d):
                h=x.get('L0',x.get('heights',x)) if isinstance(x,dict) else x
                if isinstance(h,dict): h=h.get('L0',h)
                hs.append(f"{q[0]:.0f},{q[1]:.0f}:{h}")
            print(k,a,b,' '.join(hs))
        except Exception as e: print(e,o[:300])
