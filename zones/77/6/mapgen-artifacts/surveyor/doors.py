import re
M=[]
for l in open('scratch/meshes.txt'):
    p=[x.strip() for x in l.split('|')]
    if len(p)==4 and p[0].startswith('0:'):
        M.append((p[0],p[1],[float(x) for x in re.findall(r'-?[\d.]+',p[3])]))
print([m for m in M if m[1]=='ar_rm_wall03'][:3])
print([m for m in M if m[1]=='ar_rm_wall01'][:3])
print([m for m in M if m[1]=='ar_rm_wall02'][:3])
def near(b,x,y,r=2.6): return b[0]-r<=x<=b[2]+r and b[1]-r<=y<=b[3]+r
D=[(m[0],(m[2][0]+m[2][2])/2,(m[2][1]+m[2][3])/2) for m in M if m[1]=='ar_dr_dmyopen']
for i,x,y in D:
    ns=[(m[1],m[0]) for m in M if near(m[2],x,y) and not m[1].startswith('_') and re.search('wall|jo01|jo0[123]|dummy',m[1])]
    from collections import Counter
    print(i,x,y,dict(Counter(n for n,_ in ns)))
