import sys
x=int(sys.argv[1]); step=int(sys.argv[2])
s=open('scratch/A.svg').read()
ys=list(range(1200-step,1104,-step))
w=' '.join(f'L{1079-x},{y}' for y in ys); e=' '.join(f'L{1097+x},{y}' for y in ys)
s=s.replace('L1072,1217 L1079,1200 Z"/>\n<path id="wall-42"',f'L1072,1217 L1079,1200 {w} Z"/>\n<path id="wall-42"').replace('L1104,1217 L1097,1200 Z',f'L1104,1217 L1097,1200 {e} Z')
open('out/drawing.svg','w').write(s)
