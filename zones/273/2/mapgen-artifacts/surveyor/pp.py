import subprocess,re
def row(name,pts):
    a=[str(x) for p in pts for x in p]
    subprocess.run(['./mg','extract','probe','273/2','--trim','tunnels','--r','0.3','--at']+a,capture_output=True)
    t=open('scratch/probe.txt').read(); print('##',name)
    for blk in t.split('\nprobe '):
        m=re.search(r'at \(([\d.]+), ([\d.]+)\)',blk)
        if not m: continue
        hs=[float(x) for x in re.findall(r'main \| -1 \| (-?[\d.]+)',blk)]
        s=[a+' '+b for a,b in re.findall(r'^  (-?[\d.]+) \| 0:\d+ (\S+)',blk,re.M)]
        print(m[1],m[2],'floor',hs,'surf',s)
row('ramp139',[(279.5,215),(281,215),(283,215),(284,213),(285,214),(286,213),(287,212),(288,211),(287,210),(288,209)])
row('ramp126',[(239,305),(239,307),(240,308),(241,309),(242,310),(243,311),(245,311),(246,311)])
row('cross108/330',[(u,v) for v in (244,246,248,250,252,254) for u in (248,250,252,254,256,258)])
row('chamber',[(u,v) for v in (244,247,250,253,256) for u in (216,218,220,223,226,228,230)])
