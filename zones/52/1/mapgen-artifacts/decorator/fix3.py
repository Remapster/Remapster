def ed(p,rs):
    s=open(p).read()
    for a,b in rs:
        assert a in s,a
        s=s.replace(a,b)
    open(p,'w').write(s)
ed('scratch/labels.py',[("ex('z1g2',leader","ex('z1g2',anchor=[1168,924],leader"),("offset=[142,-16]","offset=[126,-26]"),("gap=30,length=108","gap=37,length=100")])
ed('scratch/build.py',[("|1052 1250 1092 1292","|1052 1250 1092 1292|1152 1062 1192 1094")])
