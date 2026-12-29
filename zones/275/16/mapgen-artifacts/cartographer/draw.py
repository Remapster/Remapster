import re
p='out/drawing.svg'; s=open(p).read()
s=s[:s.index('</defs>')+7]+'\n'
auto=[0]
def pts(P): return 'M'+' L'.join(f'{x},{y}' for x,y in P)
def wall(P,id=None,close=False):
    if not id: id='auto'
    return f'<path id="{id}" class="rm-s-wall_built" data-layer="walls" d="{pts(P)}{" Z" if close else ""}"/>'
def floor(P,layer='floor-L0'):
    return f'<path id="auto" class="rm-f-floor_built" data-layer="{layer}" d="{pts(P)} Z"/>'
def box(a,b,c,d): return [(a,b),(c,b),(c,d),(a,d)]
def group(i,n,items):
    global s
    s+=f'<g id="{i}" data-name="{n}">\n'+'\n'.join(items)+'\n</g>\n'
O=[(-14,-22),(14,-22),(22,-14),(22,14),(14,22),(-14,22),(-22,14),(-22,-14)]
def chamber(i,n,cx,cy,op,ids):
    at=lambda P:[(cx+x,cy+y) for x,y in P]
    # clockwise walk from the north side; an opening breaks the line at its jambs
    jam={'N':(0,[(-6,-22),(6,-22)]),'E':(2,[(22,-6),(22,6)]),'S':(4,[(6,22),(-6,22)]),'W':(6,[(-22,6),(-22,-6)])}
    br={jam[o][0]:jam[o][1] for o in op}
    seq=[]
    for k in range(8):
        seq.append(O[k])
        if k in br: seq+= [br[k][0],None,br[k][1]]
    c=seq.index(None); seq=seq[c+1:]+seq[:c]+[None]
    runs=[];r=[]
    for q in seq:
        if q is None: runs.append(r); r=[]
        else: r.append(q)
    return i,n,[floor(at(O))]+[wall(at(r),t) for r,t in zip(runs,ids+[None]*9)]
g=chamber('chamber-nw','North-west chamber',956,864,'WES',[])
g[2].insert(1,floor(box(928,858,934,870)))
g[2].insert(2,floor(box(894,858,928,870),'context'))
g[2].extend([wall([(934,858),(928,858)]),wall([(934,870),(928,870)])])
group(*g)
g=chamber('chamber-ne','North-east chamber',1084,864,'NWS',[])
g[2].insert(1,floor(box(1078,836,1090,842)))
g[2].insert(2,floor(box(1078,802,1090,836),'context'))
g[2].extend([wall([(1078,842),(1078,836)]),wall([(1090,842),(1090,836)])])
group(*g)
group(*chamber('chamber-sw','South-west chamber',956,992,'NE',[]))
group(*chamber('chamber-se','South-east chamber',1084,992,'NWS',[]))
def corr(i,n,a,b,c,d,t1,t2):
    v=(d-b)>(c-a)
    w=[[(a,b),(a,d)],[(c,b),(c,d)]] if v else [[(a,b),(c,b)],[(a,d),(c,d)]]
    group(i,n,[floor(box(a,b,c,d)),wall(w[0],t1),wall(w[1],t2)])
corr('corridor-north','North corridor',978,858,1062,870,'wall-t716d9','wall-t86194')
corr('corridor-south','South corridor',978,986,1062,998,'wall-t6bf92','wall-t478c4')
corr('corridor-west','West corridor',950,886,962,970,'wall-t73ce7','wall-t13dec')
corr('corridor-east','East corridor',1078,886,1090,970,'wall-t8e362','wall-t63f44')
corr('corridor-hall','Corridor to the square hall',1078,1014,1090,1101,'wall-t0d346','wall-t7f81c')
group('square-hall','Square hall',[floor(box(1001,1101,1103,1203)),
 wall([(1078,1101),(1001,1101),(1001,1203),(1103,1203),(1103,1101),(1090,1101)],'wall-t5929c')])
n=[0]
def num(m): n[0]+=1; return f'id="own-{n[0]}"'
s=re.sub('id="auto"',num,s)+'</svg>\n'
s=re.sub(r'(<path id=")own-(\d+)(" class="rm-s)',r'\1wall-\2\3',s)
s=re.sub(r'(<path id=")own-(\d+)(" class="rm-f)',r'\1floor-\2\3',s)
open(p,'w').write(s)
