import json,re,subprocess
t=json.load(open('out/trim.json'))['trims'][1]['target']
for s in t:
    x0,y0,x1,y1=s['box'];lo,hi=s['h'];r=2
    pts=[];x=x0+1
    while x<x1:
        y=y0+1
        while y<y1: pts+=[x,y]; y+=3
        x+=3
    subprocess.run(['./mg','extract','probe','132/0','--trim','plateau','--r',str(r),'--at',*map(str,pts)],capture_output=True,text=True)
    txt=open('scratch/probe.txt').read()
    n=0;tot=0;stack=[]
    for blk in re.split(r'(?=^probe )',txt,flags=re.M)[1:]:
        p=re.search(r'at \(([^)]*)\)',blk).group(1)
        top=re.search(r'top surface \(as rendered\): h (-?[\d.]+)',blk)
        top=float(top.group(1)) if top else None
        hs=[(float(a),int(b)) for a,b in re.findall(r'main \| -?\d+ \| (-?[\d.]+) \| \w+ \| (\d+)',blk)]
        k=sum(b for a,b in hs if lo<=a<=hi); n+=k; tot+=sum(b for a,b in hs)
        hs.sort(); gaps=[(a[0],b[0]) for a,b in zip(hs,hs[1:]) if b[0]-a[0]>2.5]
        if gaps: stack.append((p,top,gaps))
    print(s['box'],s['h'],'points',len(pts)//2,'spans at target h',n,'of',tot,'| height gaps',stack[:8])
