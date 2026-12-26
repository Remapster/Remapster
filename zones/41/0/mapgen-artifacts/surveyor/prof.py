import re,sys
t=open('scratch/probe.txt').read()
for b in t.split('\nprobe ')[0:]:
    m=re.search(r'at \(([\d.]+), ([\d.]+)\)',b)
    if not m: continue
    s=[(float(a),st) for a,st in re.findall(r'main \| -?\d+ \| (-?[\d.]+) \| (\w+)',b)]
    s.sort(); out=[]
    for h,st in s:
        if out and h-out[-1][1]<=1.0 : out[-1][1]=h; out[-1][2].add(st[0])
        else: out.append([h,h,{st[0]}])
    surf=re.findall(r'^\s+(-?[\d.]+) \| 0:(\d+) (\w+)',b,re.M)
    print(m.group(1),m.group(2),'floor',[f"{a}..{c}{''.join(sorted(x))}" for a,c,x in out][:7],'| surf',[f"{h}:{n}" for h,i,n in surf][:9])
