import re,collections
d={}
for l in open('scratch/meshes.txt'):
    p=[x.strip() for x in l.split('|')]
    if len(p)<9 or not p[0].startswith('0:'):continue
    b=[float(x) for x in re.findall(r'-?[\d.]+',p[7])]; h=[float(x) for x in re.findall(r'-?\d+\.\d+',p[8])]
    c=int(p[6].split()[0]) if p[6] else 0
    e=d.setdefault(p[0],[p[1],b[:],h[:],0,0]); 
    e[1]=[min(e[1][0],b[0]),min(e[1][1],b[1]),max(e[1][2],b[2]),max(e[1][3],b[3])]
    e[2]=[min(e[2][0],h[0]),max(e[2][1],h[1])]; e[3]+=c; e[4]+=int(p[2])
for k,e in sorted(d.items(),key=lambda x:(x[1][0],x[0])):
    a=(e[1][2]-e[1][0])*(e[1][3]-e[1][1])
    if e[3] and a>12: print(k,e[0],e[1],e[2],'cut',e[3],'/',e[4])
