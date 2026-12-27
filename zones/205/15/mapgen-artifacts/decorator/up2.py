p='out/report.md'; t=open(p).read()
t=t.replace(', r1\n',', r2\n',1).replace('in r0 and r1.','in r0, r1 and r2.')
new='''## Round r2

The cartographer now draws the two side caves as floor with solid walls, and the pit's walls dashed under the bridge (F002). Nothing in `decor.svg` or `labels.json` had to change. The caves get no name, as the game map prints none, and no arrow, as people get in from the bottom of the pit.

## What I am unsure of
'''
t=t.replace('## What I am unsure of\n',new,1).rstrip('\n')+'''
- **The side caves** have the same tone as the chamber, though they lie about 9 yalms lower. With a closed line at each mouth, a player may not see that the way in is through the pit. This is the floorplan's, and the cartographer's handoffs explain it.
'''
open(p,'w').write(t)
