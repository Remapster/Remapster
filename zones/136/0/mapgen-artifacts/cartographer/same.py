# every element of the finished map that is in one map.svg but not in the other
import re
r=lambda p:set(re.findall(r'<(?:path|polygon|circle|use|image|g|rect)[^>]*>',open(p).read()))
a,b=r('scratch/map-before.svg'),r('preview/map.svg')
idof=lambda s:sorted({(re.search(r'id="([^"]+)"',x) or [0,x[:120]])[1] for x in s})
print('only before',len(a-b),idof(a-b)); print('only after',len(b-a),idof(b-a))
