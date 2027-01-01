import sys; sys.path.insert(0,'.')
import measure,numpy as np
# heights table round the first large pool and rock
f,k,o=measure.heights('L0',1020,375,1084,445)
for r in range(0,f.shape[0],4): print(int(o[1]+r/k),' '.join('  . ' if np.isnan(x) else '%4.1f'%x for x in f[r,::4]))
print()
f,k,o=measure.heights('L0',904,574,940,620)
for r in range(0,f.shape[0],3): print(int(o[1]+r/k),' '.join('  . ' if np.isnan(x) else '%4.1f'%x for x in f[r,::3]))
