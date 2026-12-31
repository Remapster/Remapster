s=open('scratch/draw.py').read()
def r(o,n):
    global s; assert o in s,o; s=s.replace(o,n)
r(" M944,596 L955,591","")
i=s.index("lines('bones-east-ribs'");e=s.index("\n",i)
s=s[:i]+"""body('bones-east-ribs',[(1247,1138,2),(1254,1134,4),(1264,1136,6)],[(1244,1153,2),(1252,1149,4),(1262,1152,6)],[(1243,1166,2),(1250,1162,4),(1260,1165,6)],ticks=False)
body('bones-spine-loose',[(940,598,2),(947,593,4),(956,592,6)],ticks=False)"""+s[e:]
i=s.index("(1273,1060,.9,0)");e=s.index("],1)",i)
s=s[:i]+"(1278,1049,.9,0),(1248,1051,.9,1),None,(1272,1129,1.05,1)"+s[e:]
r("for i,(x,y,k,m) in enumerate(","for i,q in enumerate(")
r("    w,h=round(48*k","    if not q: continue\n    x,y,k,m=q\n    w,h=round(48*k")
open('scratch/draw.py','w').write(s)
