import re,math
C=1024
traced={}
for i,d in re.findall(r'<path id="([^"]+)".*? d="([^"]+)"',open('walls.svg').read()):
    traced[i]=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
# plinth: inner a,b ; rim a,b ; outer a,b ; slab a,b   (a = side nearer north), arm of paving
A=dict(inn=[(-86,-577),(-142,-566)],rim=[(-90,-603),(-148,-591)],out=[(-96,-640),(-157,-628)],slab=[(-105,-703),(-172,-690)],
       arm=[(-75,-502),(-68,-456),(-111,-448),(-124,-492)])
B=dict(inn=[(-301,-501),(-348,-469)],rim=[(-314,-522),(-363,-490)],out=[(-332,-552),(-384,-518)],slab=[(-366,-610),(-423,-572)],
       arm=[(-261,-436),(-238,-396),(-275,-371),(-303,-408)])
sw=lambda P:{k:[(y,x) for x,y in reversed(v)] for k,v in P.items()}
q=[A,B,sw(B),sw(A)]; Ps=[]
for r in range(4):
    for P in q:
        R={}
        for k,v in P.items():
            for _ in range(r): v=[(y,-x) for x,y in v]   # quarter turn, counterclockwise on the map
            R[k]=[(x+C,y+C) for x,y in v]
        Ps.append(R)
def match(pts,cand,tol):
    best=min(cand,key=lambda i:max(min(math.dist(p,t) for t in traced[i]) for p in pts))
    e=max(min(math.dist(p,t) for t in traced[best]) for p in pts)
    if e>tol: return None
    cand.discard(best); return best
left=set(traced); out=[]
s=lambda pts:' '.join('%d,%d'%p for p in pts)
W='<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'
rims=[];pl=[];n=0
for k,P in enumerate(Ps):
    N=Ps[(k+1)%16]
    seg=[P['rim'][1],N['rim'][0]]
    i=match(seg,{x for x in left if len(traced[x])==2},4); left.discard(i); rims.append(W%(i,'M'+s(seg)))
    a,b=0,1
    block=[P['inn'][0],P['inn'][1],P['rim'][1],P['out'][1],P['out'][0],P['rim'][0]]
    i=match(block,{x for x in left if len(traced[x])==6},7); left.discard(i)
    if not i: n+=1;i='wall-%d'%(100+n)
    pl.append(W%(i,'M'+s(block)+' Z'))
    sl=[P['out'][0],P['slab'][0],P['slab'][1],P['out'][1]]
    i=match([P['slab'][0],P['slab'][1]],{x for x in left if len(traced[x])==4},4); left.discard(i)
    pl.append(W%(i,'M'+s(sl)))
print('unmatched traced',left,'own',n)
outer=[p for P in Ps for p in (P['rim'][0],*P['inn'],P['rim'][1])]
inner=[p for P in Ps for p in P['arm']]
F='<path id="%s" class="%s" data-layer="floor-L0"%s d="%s"/>'
fl=[F%('floor-1','rm-f-floor_field','','M'+s(inner)+' Z'),
    F%('floor-2','rm-f-floor_built',' fill-rule="evenodd"','M'+s(outer)+' Z M'+s(inner)+' Z')]
sf=[F%('floor-%d'%(k+11),'rm-f-floor_built','','M'+s([P['out'][0],P['slab'][0],P['slab'][1],P['out'][1]])+' Z') for k,P in enumerate(Ps)]
g='<g id="arena" data-name="Arena">\n'+'\n'.join(fl+rims)+'\n</g>\n<g id="plinths" data-name="Plinths">\n'+'\n'.join(sf+pl)+'\n</g>\n'
t=open('drawing.svg').read().replace('</svg>',g+'</svg>')
open('out/drawing.svg','w').write(t)
