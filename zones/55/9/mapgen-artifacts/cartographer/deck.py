import subprocess,math,json
def at(pts):
    o=subprocess.run(['./mgpy','measure.py','at']+[str(round(c,1)) for p in pts for c in p]+['--trim','island','--json'],capture_output=True,text=True).stdout
    return json.loads(o)
r=at([(1060,700)]); print(json.dumps(r)[:300])
def h(e):
    s=json.dumps(e)
    return s
for name,c,d in (('w2',(1059,708),(-0.43,0.903)),('w1',(860,862),(0.755,-0.656))):
    n=(-d[1],d[0])
    print(name)
    pts=[(c[0]+d[0]*t+n[0]*s,c[1]+d[1]*t+n[1]*s) for t in range(-58,60,3) for s in range(-20,21,4)]
    r=at(pts); R=r['points']
    i=0
    for t in range(-58,60,3):
        row=[]
        for s in range(-20,21,4):
            e=R[i]; i+=1
            v=e.get('island')
            v=v.get('island') if isinstance(v,dict) else v
            if isinstance(v,dict): v=v.get('h')
            row.append('%5.1f'%v if isinstance(v,(int,float)) else '    -')
        print('%4d (%4d,%4d)'%(t,c[0]+d[0]*t,c[1]+d[1]*t),' '.join(row))
