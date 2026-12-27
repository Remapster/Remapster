import json,re,subprocess
t=json.load(open('trim.json'))['trims'][1]['target']
boxes=[(s['box'],2.0 if (s['box'][2]-s['box'][0])>15 else 1.0) for s in t]+[([276,206,292,222],1.0),([256,252,276,266],1.0)]
for b,st in boxes:
    pts=[];x=b[0]+.3
    while x<b[2]:
        y=b[1]+.3
        while y<b[3]: pts+=[round(x,2),round(y,2)]; y+=st
        x+=st
    subprocess.run(['./mg','extract','probe','132/0','--trim','plateau','--r','0.15','--at',*map(str,pts)],capture_output=True,text=True)
    out=[];n=0
    for blk in re.split(r'(?=^probe )',open('scratch/probe.txt').read(),flags=re.M)[1:]:
        n+=1
        p=re.search(r'at \(([^)]*)\)',blk).group(1)
        m=re.search(r'top surface \(as rendered\): h (-?[\d.]+), \S+ (\S+)',blk)
        hs=[float(a) for a in re.findall(r'main \| -?\d+ \| (-?[\d.]+) \|',blk)]
        if m and hs and min(hs)<float(m.group(1))-4: out.append((p,float(m.group(1)),m.group(2),min(hs)))
    print(b,'points',n,'floor >4 under the top:',len(out),out[:25])
