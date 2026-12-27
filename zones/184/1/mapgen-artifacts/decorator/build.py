import math,re
p='out/decor.svg'; s=open(p).read()
G={k:[] for k in ['ground-floor','west-corridor','spiral-north-west','spiral-south-west','grated-pits','ways-out']}
R=round
# water: the four pits, on their own outlines
D=open('drawing.svg').read()
for n,w in (('north-west','wall-tbf419'),('north-east','wall-t9e959'),('south-west','wall-tc8914'),('south-east','wall-t7deb7')):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%w,D).group(1)
    G['grated-pits'].append(f'<path id="water.pit-{n}" class="rm-f-water" data-layer="water" d="{d}"/>')
def tread(g,name,i,a,b):
    G[g].append(f'<line id="stairs.{name}-{i}" class="rm-s-stair" data-layer="stairs" x1="{R(a[0])}" y1="{R(a[1])}" x2="{R(b[0])}" y2="{R(b[1])}"/>')
for g,n,cy,sg in (('spiral-north-west','nw',832,-1),('spiral-south-west','sw',1216,1)):
    for i in range(30):
        t=math.radians(9*i)*sg
        tread(g,n,i+1,(704+19*math.cos(t),cy+19*math.sin(t)),(704+57*math.cos(t),cy+57*math.sin(t)))
i=0
for x in range(706,736,5):
    i+=1; tread('west-corridor','basement',i,(x,1010),(x,1038))
for k in range(11):
    t=math.radians(9*k); i+=1
    tread('west-corridor','basement',i,(736+51*math.sin(t),1061-51*math.cos(t)),(738+12*math.sin(t),1050-12*math.cos(t)))
for k in range(1,6):
    i+=1; tread('west-corridor','basement',i,(787,1061+22*k/5),(750,1050+33*k/5))
for k,y in enumerate(range(1432,1456,5)):
    tread('ways-out','exit',k+1,(1009,y),(1039,y))
# the outside of the tower, traced from the game map; one eighth mirrored
q=[(-534,0),(-511,-130),(-437,-238),(-380,-314),(-339,-339),(-314,-380),(-238,-437),(-130,-511),(0,-534)]
rot=lambda v,k:[v,(-v[1],v[0]),(-v[0],-v[1]),(v[1],-v[0])][k]
P=lambda v,k:'%d,%d'%tuple(1020+c for c in rot(v,k))
d='M'+P(q[0],0)
for k in range(4):
    d+=f' A380,380 0 0 1 {P(q[1],k)} C{P((-500,-170),k)} {P((-471,-208),k)} {P(q[2],k)} A57,57 0 0 1 {P(q[3],k)} A60,60 0 0 1 {P(q[4],k)} A60,60 0 0 1 {P(q[5],k)} A57,57 0 0 1 {P(q[6],k)} C{P((-208,-471),k)} {P((-170,-500),k)} {P(q[7],k)} A380,380 0 0 1 {P(q[8],k)}'
G['ground-floor'].append(f'<path id="tower-outside" class="rm-s-decoration" data-layer="decorations" data-unreached="1" d="{d} Z"/>')
for g,e in G.items():
    s=re.sub(r'(<g id="%s"[^>]*>\n).*?(</g>)'%g,lambda m:m[1]+''.join(x+'\n' for x in e)+m[2],s,flags=re.S)
open(p,'w').write(s)
