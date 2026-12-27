import re
P='out/decor.svg'; s=open(P).read()
A={}
def put(a,x): A.setdefault(a,[]).append(x)
cl='data-layer="decorations" class="rm-f-paper rm-s-decoration"'
def big(a,i,x,y,w,h):
    put(a,f'<rect id="{i}" {cl} x="{x}" y="{y}" width="{w}" height="{h}"/>')
    put(a,f'<circle id="{i}-top" {cl} cx="{x+w/2:g}" cy="{y+h/2:g}" r="4"/>')
def rnd(a,i,x,y,r=4.5): put(a,f'<circle id="{i}" {cl} cx="{x}" cy="{y}" r="{r}"/>')
def sq(a,i,x,y,w=8,h=8): put(a,f'<rect id="{i}" {cl} x="{x-w//2}" y="{y-h//2}" width="{w}" height="{h}"/>')
n='north-hall';h='south-hall'
rnd(n,'stone-n1',909,926);rnd(n,'stone-n2',935,943);big(n,'stone-n3',940,939,16,15)
rnd(n,'stone-n4',970,946);sq(n,'stone-n5',969,956);sq(n,'stone-n6',927,977)
sq(n,'stone-w1',826,963);rnd(n,'stone-w2',827,973);sq(n,'stone-w3',855,973)
rnd(h,'stone-m1',965,1328);sq(h,'stone-m2',933,1342);rnd(h,'stone-m3',941,1357);big(h,'stone-m4',946,1345,14,15);sq(h,'stone-m5',965,1348)
rnd(h,'stone-s1',956,1462);big(h,'stone-s2',961,1450,14,15);sq(h,'stone-s3',980,1454)
rnd(h,'stone-e1',1132,1419);big(h,'stone-e2',1129,1435,15,15);rnd(h,'stone-e3',1120,1454);sq(h,'stone-e4',1098,1452)
rnd(h,'stone-se1',1205,1596);sq(h,'stone-se2',1215,1595)
for k,(x,y) in enumerate([(630,618),(650,618),(624,637),(656,637)],1): rnd('gate-hall',f'lantern-{k}',x,y,3)
t='data-layer="landmarks" class="rm-f-paper rm-s-building"'
put('southeast-chamber',f'<circle id="lantern-tower" {t} cx="1475" cy="1598" r="7"/>')
for a,i,x,y,d in [('high-tunnel-north','one-way-north',1132,1299,120),('high-tunnel-west','one-way-west',789,1391,-60),('high-tunnel-south','one-way-south',916,1519,-69)]:
    put(a,f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({d} {x} {y})"/>')
for a,L in A.items():
    s,k=re.subn(rf'(<g id="{a}"[^>]*>).*?(</g>)',lambda m:m[1]+'\n'+'\n'.join(L)+'\n'+m[2],s,flags=re.S); assert k==1
open(P,'w').write(s)
