import re,sys
# r.py: per-corner radius and clean-up
src=open('scratch/round.py').read()
d0,mid=sys.argv[1],sys.argv[2]
src=src.replace("d=min(10,.5*L)",f"d=min({d0} if p in((1051,1089),(1161,1143)) else {mid},.5*L)").replace("mode=sys.argv[1]","mode='Q'")
exec(src)
s=open('out/drawing.svg').read()
s=re.sub(r'(Q[\d.]+,[\d.]+ ([\d.]+,[\d.]+)) L\2(?= )',r'\1',s)
open('out/drawing.svg','w').write(s)
