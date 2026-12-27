import re
p='out/decor.svg';s=open(p).read()
def add(g,x):
    global s
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m.group(1)+x,s,count=1)
add('east-caves','<path id="water.east-pool" data-layer="water" class="rm-f-pond" d="M1451,805 L1471,803 L1480,800 L1490,800 L1499,805 L1510,807 L1516,811 L1521,817 L1524,825 L1526,832 L1524,839 L1521,847 L1516,853 L1510,857 L1499,858 L1490,864 L1480,864 L1471,861 L1451,858 L1452,840 L1452,816 Z"/>\n')
def vine(i,x,y):
    f=lambda pts:' '.join(c+' '.join(f'{x+a},{y+b}' for a,b in q) for c,q in pts)
    stem=f([('M',[(1,6)]),('C',[(-3,0),(4,-6),(0,-12)]),('C',[(-3,-17),(3,-20),(0,-26)])])
    lv=f([('M',[(0,-5)]),('L',[(7,-9)]),('M',[(0,-11)]),('L',[(-7,-14)]),('M',[(0,-18)]),('L',[(6,-22)])])
    return f'<path id="{i}" data-layer="decorations" class="rm-s-decoration" d="{stem} {lv}"/>\n'
add('south-caves',vine('ivy.south',1020,1312))
add('southeast-cave',vine('ivy.southeast',1212,1184))
open(p,'w').write(s)
