import re
W=[]  # (area, id, pts)
def add(a,i,p): W.append((a,i,p))
R=[(50,27),(37,37),(20,42)]          # ring of a chamber, one quarter, side to top
def chamber(name,cx,cy,sx,sy):
    """sx, sy: the side the inner gates lie on (+1 east / south)."""
    def q(ax,ay,side,top):
        s=[(60,16),(60,6),(68,6),(68,14)][::-1] if side else [(66,0),(66,6),(62,14)]
        t=[(10,44),(6,44),(6,66),(14,66)] if top else [(6,47),(0,47)]
        return [(cx+ax*x,cy+ay*y) for x,y in s+R+t]
    A=q(sx,-sy,True,False)+q(-sx,-sy,False,False)[::-1][1:]+q(-sx,sy,False,True)[1:]
    A=[p for k,p in enumerate(A) if p not in((cx,cy-sy*47),(cx-sx*66,cy))]
    add(name,name+'-outer',A)
    add(name,name+'-inner',q(sx,sy,True,True))
for n,x,y,sx,sy in(('chamber-nw',896,896,1,1),('chamber-ne',1152,896,-1,1),('chamber-sw',896,1152,1,-1),('chamber-se',1152,1152,-1,-1)): chamber(n,x,y,sx,sy)
C=[(-6,0),(-6,6),(-9,9),(-9,15),(-18,15),(-18,33),(-9,33),(-9,42),(9,42),(9,33),(18,33),(18,15),(9,15),(9,9),(6,6),(6,0)]
def cell(n,x,y,d):
    f={'S':lambda a,b:(x+a,y+b),'W':lambda a,b:(x-b,y+a),'E':lambda a,b:(x+b,y+a)}[d]
    add('cells',n,[f(*p) for p in C])
cell('cell-n1',992,910,'S');cell('cell-n2',1056,910,'S');cell('cell-s1',992,1166,'S');cell('cell-s2',1056,1166,'S')
cell('cell-w1',882,992,'W');cell('cell-w2',882,1056,'W');cell('cell-e1',1166,992,'E');cell('cell-e2',1166,1056,'E')
for y,n in((910,'north-corridor'),(1166,'south-corridor')):
    for k,(a,b) in enumerate(((964,986),(998,1050),(1062,1084))): add(n,f'{n}-s{k+1}',[(a,y),(b,y)])
add('south-corridor','south-corridor-n',[(964,1138),(1084,1138)])
add('east-corridor','east-corridor-w',[(1138,962),(1138,1086)])
for x,n,s in((882,'west-corridor','w'),(1166,'east-corridor','e')):
    for k,(a,b) in enumerate(((962,986),(998,1050),(1062,1086))): add(n,f'{n}-{s}{k+1}',[(x,a),(x,b)])
add('ramp','ramp-outer',[(964,882),(996,882),(1010,866),(1010,840),(1005,818),(1003,794),(1004,780),(1014,767),(1028,753),(1038,749),(1134,749),(1145,754),(1169,773),(1174,790),(1172,812)])
add('ramp','ramp-inner',[(1084,882),(1052,882),(1038,866),(1038,840),(1043,818),(1049,793),(1073,787),(1101,787),(1127,793),(1132,812)])
h=[(910,962),(910,994),(924,1010),(957,1010),(957,1015),(964,1015),(964,1010),(977,998),(1010,998),(1020,1008),(1029,1019)]
add('middle-chamber','middle-chamber-wall',h+[(x,2048-y) for x,y in h[::-1]])
# rings: chain the walls by shared ends; the cut of the ramp and nothing else is closed by hand
segs=[p for _,_,p in W]+[[(1172,812),(1132,812)]]
rings=[]
while segs:
    r=list(segs.pop())
    while r[0]!=r[-1]:
        for k,s in enumerate(segs):
            if s[0]==r[-1]: r+=s[1:];break
            if s[-1]==r[-1]: r+=s[::-1][1:];break
        else: raise SystemExit(f'open at {r[-1]} from {r[0]}')
        segs.pop(k)
    rings.append(r[:-1])
P=lambda p,z='':'M'+' L'.join(f'{x},{y}' for x,y in p)+z
print(len(rings),[len(r) for r in rings])
G={}
for a,i,p in W: G.setdefault(a,[]).append(f'<path id="wall-{i}" class="rm-s-wall_built" data-layer="walls" d="{P(p)}"/>')
G.setdefault('palace-floor',[]).append(f'<path id="floor-ring" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join(P(r,"Z") for r in rings)}"/>')
G['ramp'].insert(0,'<path id="floor-way-to-1" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M1132,812 L1172,812 L1171,818 L1171,844 L1133,844 L1133,818Z"/>')
order=['palace-floor','ramp','north-corridor','west-corridor','east-corridor','south-corridor','chamber-nw','chamber-ne','chamber-sw','chamber-se','middle-chamber','cells']
head=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
names={'chamber-nw':'North-west chamber','chamber-ne':'North-east chamber','chamber-sw':'South-west chamber','chamber-se':'South-east chamber'}
open('out/drawing.svg','w').write(head+''.join(f'<g id="{a}" data-name="{names.get(a,a.replace("-"," ").capitalize())}">\n'+'\n'.join(G[a])+'\n</g>\n' for a in order)+'</svg>\n')
t=open('out/drawing.svg').read()
n=[0]
def num(m): n[0]+=1; return f'id="wall-{n[0]}"'
t=re.sub(r'id="wall-[^"]+"',num,t).replace('floor-ring','floor-1').replace('floor-way-to-1','floor-2')
open('out/drawing.svg','w').write(t)
