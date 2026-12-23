import re
R={'north':lambda x,y:(x,y),'west':lambda x,y:(y,2048-x),'south':lambda x,y:(2048-x,2048-y),'east':lambda x,y:(2048-y,x)}
P=lambda pts:' '.join(('M' if i==0 else 'L')+f'{x},{y}' for i,(x,y) in enumerate(pts))
# measured north wing
left=[(984,982),(979,966),(979,890),(966,890),(966,838),(1017,838),(1017,851),(1030,851),(1030,838),(1082,838),(1082,851)]
loop=[(1197,851),(1197,941)]
right=[(1082,941),(1082,954),(1030,954),(1030,877),(1017,877),(1017,890),(1005,890),(1005,969)]
inner=[(1082,877),(1171,877),(1171,915),(1082,915)]
ids={'north':('wall-t3ec67','wall-tbc29f'),'west':('wall-t2dd5a','auto'),'east':('wall-t09497','auto')}
G={}
n=[0,0]
def nid(k):
    i=0 if k=='wall' else 1; n[i]+=1; return f'{k}-{n[i]}'
def el(d,layer,cls,i=None):
    return f'<path id="{i or nid("floor" if "floor" in cls else "wall")}" data-layer="{layer}" class="{cls}" d="{d}"/>'
F,W='rm-f-floor_built','rm-s-wall_built'
# round hall: four arcs between the passage mouths
fl=[el('M1024,966 A58,58 0 0 1 1024,1082 A58,58 0 0 1 1024,966 Z','floor-L0',F)]
arcs=[]
for k in ('north','east','south','west'):
    a=R[k](1005,969); b=R[k](1066,984)
    arcs.append(el(f'M{a[0]},{a[1]} A58,58 0 0 1 {b[0]},{b[1]}','walls',W))
G['round-hall']=('Round Hall',fl+arcs)
for k in ('north','west','east'):
    f=lambda ps:[R[k](*p) for p in ps]
    a,b=ids[k]; b=None if b=='auto' else b
    wall=f(left+loop+right)
    # the floor runs a little under the hall's floor so no seam shows
    floor=P(wall+f([(1003,984)]))+' Z '+P(f(inner))+' Z'
    G[k+'-wing']=(k.title()+' Wing',[el(floor,'floor-L0',F).replace('<path ','<path fill-rule="evenodd" '),
        el(P(wall),'walls',W,a),el(P(f(inner))+' Z','walls',W,b)])
# south wing: the game's map has a passage to the exit in place of the loop
f=lambda ps:[R['south'](*p) for p in ps]
outer=f(left)+[(883,1197)]; E1,E2=1340,1374
L,Rr=f(left),f(right)                # L ends (966,1197), Rr starts (966,1107)
w1=L[:-1]+[(966,1133),(909,1133),(909,E1)]
w2=[(883,E1),(883,1107)]+Rr
G['south-wing']=('South Wing',[el(P(w1+w2+f([(1003,984)]))+' Z','floor-L0',F),
   el(P(w1),'walls',W),el(P(w2),'walls',W,'wall-t88a00')])
G['glacier-passage']=('Passage to Beaucedine Glacier',[el(P([(883,E1),(909,E1),(909,E2),(883,E2)])+' Z','context',F)])
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'
for g,(nm,els) in G.items(): s+=f'<g id="{g}" data-name="{nm}">\n'+'\n'.join(els)+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
