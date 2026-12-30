import sys
s=open('out/drawing.svg').read()
old,new=sys.argv[1:3]
assert s.count(old)==2,s.count(old)
open('out/drawing.svg','w').write(s.replace(old,new))
