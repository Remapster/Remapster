import re
p='out/decor.svg';t=open(p).read()
# the tokens block of this file is older than style/tokens.css; only classes it has are used
t,n=re.subn(r'<path id="hut-deck"[^>]*/>','<path id="hut-deck" data-layer="landmarks" class="rm-s-slope" d="M1079,1059 L1079,1063 M1097,1059 L1097,1065"/>',t);assert n==1
for i,(x,y) in {1:(907,915),2:(1153,915),3:(1148,967),4:(1023,978),6:(955,1234)}.items():
    t,n=re.subn(rf'(id="tree-{i}"[^>]*?) x="[^"]*" y="[^"]*"',rf'\1 x="{x-14.4:.1f}" y="{y-48.6:.1f}"',t);assert n==1
open(p,'w').write(t)
