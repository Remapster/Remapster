p='out/report.md';t=open(p).read()
t=t.replace("# Decorator, map 16/0, r0\n","""# Decorator, map 16/0, r1

## Round r1

The cartographer added the iron fences on the South-West Island (wall-34 to wall-84). They touch no decor and no label, so decor.svg and labels.json are as after r0. The preview of the yard was looked at beside the texture map.

## Round r0
""",1)
t=t.rstrip()+"""
- Two things by the fences are left out, as the game map shows neither: the hanging growth over a round dark spot inside the yard, near 889,1113, and the four brick pillars round a low platform near 960,1056, beside a promyvion_exit marker. If the pillars are wanted, the other promyvion_exit places should be looked at too, so that all are treated alike.
"""
open(p,'w').write(t)
