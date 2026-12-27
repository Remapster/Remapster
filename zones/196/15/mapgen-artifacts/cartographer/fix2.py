p='scratch/draw.py'; s=open(p).read()
i=s.index("for k, (a, b) in enumerate([(948, 960), (986, 998), (1024, 1036)], 16)"); j=s.index("src = open(")
s=s[:i]+"""# the three ways through the doors under the north deck: their sides only, the deck is the floor there
for k, x in enumerate([948, 960, 986, 998, 1024, 1036], 93):
    add(H, 'walls-hidden', N, f'M{x},810 L{x},782', f'wall-{k}')

"""+s[j:]
s=s.replace("L724,730 Z', 'floor-11'","L724,730 Z', 'floor-11', covered='no'")
open(p,'w').write(s)
