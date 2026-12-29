s=open('scratch/build.py').read()
a=s.index("for g, f in (('north-pool'"); b=s.index("for s in (\"1023,1242")
new='''# one line past the bridges: the inner edge of a bridge is part of the ledge
RUNS = [['n2','ne','e','se','in','so','s','sw','w1'], ['w2','nw','n1']]
SRUNS = [['n2'], ['ne','e','se','in'], ['so','s','sw','w1'], ['w2','nw','n1']]
RID = {'north-pool': ['tcf887','t696b9'], 'east-pool': ['tb184f','tbf5c1'], 'south-pool': ['t5a1ab','t4a254','t28b80','tb968e']}
for g, f in (('north-pool', idt), ('east-pool', rot), ('south-pool', mir)):
    south = g == 'south-pool'
    for rid, run in zip(RID[g], SRUNS if south else RUNS):
        pts = []
        for name in run:
            q = P(SOUTH[name]) if south and name in SOUTH else [f(p) for p in P(LEDGES[name])]
            pts += [p for p in q if not pts or p != pts[-1]]
        add(g, 'ledge-' + rid, 'walls', 'rm-s-wall', d(pts))
    for name, (a, b, r) in BR.items():
        if south and name in SOUTH_NONE:
            continue
        a, b = [f(p) for p in P(a)], [f(p) for p in P(b)]
        if south and name in SOUTH_BR:
            a, b = P(SOUTH_BR[name][0]), P(SOUTH_BR[name][1])
        add(g, new('floor'), 'floor-L1', 'rm-f-floor_built', d(a + b, 1))

'''
s=s[:a]+new+s[b:]
i=s.index("ids = {"); j=s.index("EAST_FIX, SOUTH"); s=s[:i]+s[j:].replace("EAST_FIX, SOUTH = {}, {","SOUTH = {",1)
s=s.replace("POCKET = 'pocket' in sys.argv\n","").replace("import re, sys","import re").replace("  usage: build.py [pocket]","").replace("w1':  \"927,843","w1':  \"927,843")
open('scratch/build.py','w').write(s)
