import json,subprocess,sys
L={"A north leg":(992,666,992,806),"B link":(980,800,1062,800),"C south leg":(1056,794,1056,980),"D east":(1184,1056,1184,1382),"E bottom":(1178,1376,1254,1376),"F up":(1248,1382,1248,1344),"G ring":(1120,1099,1120,1175),"H nw":(998,672,870,672)}
for k,(a,b,c,d) in L.items():
    n=int(max(abs(c-a),abs(d-b))*2)
    o=subprocess.run([sys.executable,"measure.py","profile",*map(str,(a,b,c,d)),"--trim","halls","--n",str(n),"--json"],capture_output=True,text=True)
    if o.returncode: print(o.stderr);continue
    j=json.loads(o.stdout)
    if k[0]=="A": print(str(o.stdout)[:400])
    def find(x):
        if isinstance(x,list) and len(x)==n+1: return x
        for y in (x.values() if isinstance(x,dict) else x if isinstance(x,list) else []):
            r=find(y)
            if r: return r
    r=find(j); hs=[]
    for q in r:
        v=q
        while isinstance(v,dict): v=v.get("heights",v.get("height",v.get("h",v.get("halls",v.get("trims")))))
        if isinstance(v,list): v=v[-1]
        hs.append(v)
    print(k); print(" ".join(f"{(b if a==c else a)+ (i/2)*(1 if (d-b)+(c-a)>0 else -1):g}:{h}" for i,h in enumerate(hs)))
