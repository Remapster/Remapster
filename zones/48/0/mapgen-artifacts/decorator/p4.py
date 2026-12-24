p='scratch/build.py'; s=open(p).read()
for n in ('north','west'):
    a=f"'drawbridge-{n}','decorations','rm-f-paper rm-s-decoration'"; assert a in s
    s=s.replace(a,a.replace('rm-f-paper ',''))
a="rect(B,'gold-bastion-tower'"
s=s.replace(a,"""for g,n,x0,y0,x1,y1 in((W,'north-gate-w',838,720,851,749),(W,'north-gate-e',890,720,902,749),(W,'west-gate-n',720,838,749,851),(W,'west-gate-s',720,890,749,902),(U,'victory-gate-n',1434,922,1473,934),(U,'victory-gate-s',1434,986,1473,998)): rect(g,'tower-'+n,'landmarks',PA,x0,y0,x1,y1)
"""+a)
assert "[1532,1110]" in s
s=s.replace("[1532,1110]","[1566,1088]").replace("1510,955,'; moved down,","1510,955,'; moved down and east,")
open(p,'w').write(s)
