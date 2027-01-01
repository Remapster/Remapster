import re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<path id="bones-rim".*?/>\n','',s)
d='M833 541 Q859 551 886 540 M842 544 Q843 549 840 553 M851 545 Q853 553 849 559 M860 546 Q863 555 860 562 M869 545 Q874 553 872 560 M878 543 Q884 548 885 553'
s=s.replace('<path id="bones-west"',f'<path id="bones-rim" data-layer="landmarks" class="rm-s-decoration" d="{d}"/>\n<path id="bones-west"',1)
# palm: 48x52, anchor 24,50; X,Y is the foot
for i,x,y,k in [(1,789,1138,1),(2,833,1227,1),(3,879,1187,.95),(4,1260,1058,1),(5,1267,1142,.95)]:
    r=lambda v:round(v,1)
    u=f'<use id="plant-{i}" data-layer="landmarks" href="#rm-palm" x="{r(x-24*k)}" y="{r(y-50*k)}" width="{r(48*k)}" height="{r(52*k)}"/>'
    s,n=re.subn(rf'<use id="plant-{i}".*?/>',u,s); assert n==1
open(p,'w').write(s)
