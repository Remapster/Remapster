p='out/report.md'; L=open(p).read().split('\n')
L=[l for l in L if not l.startswith('- The two pillars')]
open(p,'w').write('\n'.join(L))
