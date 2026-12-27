s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("arc(1094,960,16,130,180)+[(1078,949)]","arc(1094,960,14,130,180)+[(1080,951)]")
r("ctx('1169,1103 1169,1130',w=4.5)","ctx('1169,1107 1169,1118 1172,1130',w=4.5)")
r("ctx('592,780 592,758'","ctx('592,780 592,768 589,757'")
r("ctx('783,1206 783,1231','west-islet',4)","ctx('783,1206 783,1216 787,1231','west-islet',4)")
r("'1445,672 1468,672','1164,1109 1180,1109'","'1445,672 1468,672','1160,1108 1180,1108'")
# the covered tunnel ends square at the exit line
r("    if k=='B': g=","    if k=='I': g=g.difference(box(1160,1098,1185,1120)).union(box(1164.5,1097,1173.5,1108)).buffer(0)\n    if k=='B': g=")
open('scratch/build.py','w').write(s)
