import sys,re
s=open('out/decor.svg').read()
new=sys.argv[1]
s,n=re.subn(r'(L1064,1426 L1076,1440 ).*?( Z M1145,1071)',lambda m:m[1]+new+m[2],s)
assert n==1
open('out/decor.svg','w').write(s)
