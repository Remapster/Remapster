import re
f='scratch/build.py'
s=open(f).read()
i=s.index("    # a soft corner"); j=s.index("    add('circuit',f'rock-{k}'")
s=s[:i]+"    d=D(q,True)\n"+s[j:]
s=s.replace("    if c: peak('circuit',f'rock-{k}-peak',c)","""    if c:
        x,y,rx,ry=c; add('circuit',f'rock-{k}-peak','decorations','rm-s-detail',D([(x-rx,y+1),(x-1,y-ry),(x+rx,y-1),(x+1,y+ry)],True))""")
s=s.replace("(602,662),(581,673),(577,683),(581,714),(575,725),(575,740),(581,748),(582,759),(597,768),(592,820),(563,837)","(602,662),(608,672),(600,760),(612,790),(602,826),(563,840)")
s=s.replace("(0,0),(482,0)]","(0,0),(455,0),(455,440),(470,560)]")
open(f,'w').write(s)
