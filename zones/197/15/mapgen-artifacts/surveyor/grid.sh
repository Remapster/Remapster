u0=$1;u1=$2;v0=$3;v1=$4
pts=$(for v in $(seq $v0 $v1); do for u in $(seq $u0 $u1); do echo -n "$u $v "; done; done)
./mg extract probe 197/15 --r 0.35 --trim nest --trim-file $PWD/scratch/nonf.json --at $pts | grep -E '^[0-9]+ [0-9]+ \|' > scratch/grid.txt
./mgpy - <<'P'
import re
d={}
for l in open('scratch/grid.txt'):
    p=[x.strip() for x in l.split('|')]; u,v=map(int,p[0].split())
    n=[float(x) for x in re.findall(r'\d+\.\d+',p[1])]
    d[u,v]=f'{min(n):.0f}-{max(n):.0f}' if n else '.'
us=sorted({k[0] for k in d}); vs=sorted({k[1] for k in d})
print('     '+''.join(f'{u:>7}' for u in us))
for v in vs: print(f'{v:>5}'+''.join(f'{d[u,v]:>7}' for u in us))
P
