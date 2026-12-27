p='scratch/build.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("'rm-f-pond'","'rm-f-water'")
r("'rm-f-vegetation rm-s-decoration','M1280,917 L1318,917 L1331,921 L1340,930 L1342,941 L1342,960 L1280,960 Z')","'rm-f-vegetation','M1280,915 L1318,915 L1331,919 L1341,928 L1344,941 L1344,960 L1280,960 Z')+el('garden.rhinostery-edge','decorations','rm-s-decoration','M1280,915 L1280,960 L1344,960')")
r("'rm-f-vegetation rm-s-decoration','M1076,994 L1114,994 L1125,997 L1134,1006 L1137,1018 L1137,1036 L1076,1036 Z')","'rm-f-vegetation','M1076,992 L1114,992 L1126,995 L1136,1005 L1139,1018 L1139,1036 L1076,1036 Z')+el('garden.lakeside-edge','decorations','rm-s-decoration','M1076,992 L1076,1036 L1139,1036')")
r('[[36,-257]]','[[0,-257]]')
r("def tufts(","""def tower(n,x,y): return el(n,'landmarks','rm-f-paper rm-s-building',' L'.join(f'{x+a},{y+b}' for a,b in((-4,-9),(4,-9),(9,-4),(9,4),(4,9),(-4,9),(-9,4),(-9,-4))).join(('M',' Z')))
G['lakeside-street']+=tower('west-gate-north',819,987)+tower('west-gate-south',852,1032)+tower('south-gate-west',1003,1090)+tower('south-gate-east',1059,1090)
def tufts(""")
open(p,'w').write(s)
