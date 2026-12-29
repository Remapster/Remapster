import re,sys
rec=[]
for b in open(sys.argv[1]).read().split('\nprobe ')[0:]:
  m=re.search(r'at \(([\d.-]+), ([\d.-]+)\)',b)
  sp=re.findall(r'^  \S+ \| (-?\d+) \| (-?[\d.]+) \| (\w+) \| (\d+)',b,re.M)
  top=re.search(r'top surface \(as rendered\): h (-?[\d.]+), \S+ (\S+)',b)
  g={}
  for l,h,s,n in sp: g.setdefault(round(float(h)/4)*4,[]).append((float(h),s[0]))
  d=sorted({s:0 for x in g.values() for _,s in x})
  txt=','.join('%s%.0f'%(max(set(s for _,s in g[k]),key=[s for _,s in g[k]].count),g[k][0][0]) for k in sorted(g,reverse=True))
  rec.append((float(m[1]),float(m[2]),(top[1] if top else '-'),txt))
import itertools
W=int(sys.argv[2])
for i in range(0,len(rec),W):
  if W==5 and i%25==0: print('--- centre',rec[i+12][:2])
  print('y%.0f '%rec[i][1]+' | '.join(('%.0f: %s'%(float(r[2]) if r[2]!='-' else -999,r[3])).ljust(20) for r in rec[i:i+W]))
