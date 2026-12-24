p='scratch/build.py'; s=open(p).read()
for a,b in [("1034,800 1036,784'","1034,800 1037,768 1038,736'"),("pts('1132,784 1128,800","pts('1133,736 1133,768 1132,784 1128,800")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
p='out/handoff.json'; s=open(p).read()
a="They end at y 784, where the drawn road fades."; assert a in s
s=s.replace(a,"They end at y 736, level with the end of the drawn road.").replace("[797,780,1262,1096]","[797,730,1262,1096]")
open(p,'w').write(s)
