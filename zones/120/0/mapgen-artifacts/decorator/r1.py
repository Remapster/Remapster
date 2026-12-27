S=open('out/decor.svg').read()
i=S.index('id="water.sea"');j=S.index('/>',i);s=S[i:j]
a='L1328,1600 L1328,1650 L1320,1800 L1310,2048'
assert a in s
n=s.replace(a,'L1337,1615 L1346,1625 L1340,1665 L1332,1820 L1320,2048')
S=S[:i]+n+S[j:]
open('out/decor.svg','w').write(S)
