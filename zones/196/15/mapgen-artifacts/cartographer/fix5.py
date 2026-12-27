p='scratch/draw.py'; s=open(p).read()
a="rings = [d(ground, True),"
assert s.count(a)==1
s=s.replace(a,"turned = ground[40:] + ground[:40]  # so that no passage lies on the closing stretch\nrings = [d(turned, True),")
s=s.replace("L{a},1131 L{a},1160","L{a},1138 L{a},1160").replace("L{b},1131 L{b - 3}","L{b},1138 L{b - 3}")
open(p,'w').write(s)
