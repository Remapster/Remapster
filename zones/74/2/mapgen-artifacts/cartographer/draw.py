s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'
def P(pts): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)
def F(d): return f'<path id="auto" class="rm-f-floor_built" data-layer="floor-L0" d="{d} Z"/>\n'
def W(d,i='auto'): return f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n'
def G(i,n,b): return f'<g id="{i}" data-name="{n}">\n{b}</g>\n'
def rot(p,k):
    for _ in range(k): p=[(2048-y,x) for x,y in p]
    return p
o=''
o+=G('northwest-hall','Northwest Hall',F(P([(835,835),(957,835),(957,957),(835,957)]))+W(P([(957,908),(957,957),(835,957),(835,835),(957,835),(957,884)]),'wall-t515ae'))
o+=G('northeast-hall','Northeast Hall',F(P([(1091,835),(1213,835),(1213,957),(1091,957)]))+W(P([(1140,957),(1091,957),(1091,835),(1213,835),(1213,957),(1164,957)]),'wall-t26c73'))
def south(dx,wid,west):
    q=lambda *a:' L'.join(f'{x+dx},{y}' for x,y in a)
    arcade=f'A87,87 0 0 1 {833+dx},1247'
    plat=f'L{q((877,1212),(877,1222))} A19,20 0 0 0 {915+dx},1222 L{q((915,1212))}'
    platr=f'L{q((915,1212),(915,1222))} A19,20 0 0 1 {877+dx},1222 L{q((877,1212))}'
    b=F(f'M{q((835,1091),(957,1091),(957,1212))} {platr} L{q((835,1212))}')
    b+=F(f'M{q((843,1212))} {plat} L{q((949,1212),(949,1237),(959,1247))} {arcade} L{q((843,1237))}')
    b+=W(f'M{q((843,1212))} {plat} L{q((949,1212))}','ledge-'+wid)
    low=f'L{q((957,1212),(949,1212),(949,1237),(959,1247))} {arcade} L{q((843,1237),(843,1212),(835,1212))}'
    if west: d=f'M{q((835,1140),(835,1091),(957,1091))} {low} L{q((835,1164))}'
    else: d=f'M{q((908,1091),(957,1091))} {low} L{q((835,1091),(884,1091))}'
    return b+W(d,'wall-'+wid)
o+=G('southwest-hall','Southwest Hall',south(0,'t01149',False))
o+=G('southeast-hall','Southeast Hall',south(256,'t50064',True))
c=F(P([(995,995),(1053,995),(1053,1053),(995,1053)]))
for k,i in enumerate(['tbe64c','t1efd7','t6a3b3','tea7b8']):
    c+=W(P(rot([(995,1020),(995,995),(1020,995)],k)),'wall-'+i)
o+=G('crossing','Crossing',c)
for k,(n,a,b) in enumerate([('Northwest','t4a5a6','t4087f'),('Northeast','tb261e','t78f1e'),('Southeast','tb3d8d','t304c3'),('Southwest','t9fd5e','t12383')]):
    r=lambda p:P(rot(p,k))
    O=[(957,884),(989,884),(989,892),(994,892),(994,884),(1036,884),(1036,926),(1028,926),(1028,931),(1036,931),(1036,990),(1028,990),(1028,995)]
    I=[(957,908),(989,908),(989,900),(994,900),(994,908),(1012,908),(1012,926),(1020,926),(1020,931),(1012,931),(1012,990),(1020,990),(1020,995)]
    b_=F(r(O+I[::-1]))+W(r(O),'wall-'+a)+W(r(I),'wall-'+b)
    o+=G(n.lower()+'-corridor',n+' Corridor',b_)
open('out/drawing.svg','w').write(s+o+'</svg>\n')
import re,json
t=open('out/drawing.svg').read(); g='';n={};out=[]
for l in t.split('\n'):
    m=re.match(r'<g id="([^"]+)"',l)
    if m: g=m[1]
    if 'id="auto"' in l:
        k='floor' if 'floor-L0' in l else 'wall'; n[k]=n.get(k,0)+1
        l=l.replace('id="auto"',f'id="{k}-{n[k]}"')
    out.append(l)
open('out/drawing.svg','w').write('\n'.join(out))
H=[]
def h(i,who,text,box=None,meant=False):
    e={"id":i,"for":who,"text":text}
    if box: e["applies_to"]={"box":box}
    if meant: e["meant"]=True
    H.append(e)
B=["decorator","reviewer"]
h("one-area",["reviewer"],"The halls, corridors and crossing are one connected area. The map has no exits in the data, so nothing opens outward.",[832,832,1216,1244],True)
h("terrace-west",B,"The terrace lies 4.5 yalms below the round-ended platform of the hall; the line between them is a drop that the game map leaves out. No stairs or ramp were found, so it is cut off on purpose. Players can drop down; whether they can get back up is not known.",[832,1210,960,1276],True)
h("terrace-east",B,"The same as terrace-west, at the southeast hall.",[1088,1210,1216,1276],True)
h("doorways",B,"Each of the twelve joints of the corridors is a short neck, 5 px long and 8 px wide, as in the data and on the other maps of the zone (F003). The game map draws the corridors at one width, without them.",[880,880,1168,1168])
h("corridor-stairs",["decorator"],"The four straight corridor pieces next to the crossing hold stairs, climbing toward the crossing. The flights are at about [1016,949,1032,971], [1077,1016,1099,1032], [1016,1077,1032,1099] and [949,1016,971,1032].",[932,932,1116,1116])
h("crossing-steps",["decorator"],"The middle platform of the crossing is about 1 yalm above its floor, with a round blue centre. It is plain floor here, with no ledge.",[1012,1012,1036,1036])
h("columns-left-out",B,"The columns on the two terraces and the pillars of the arcades are left out: they are small posts. The arc is the edge of the walkable floor at the arcade; the paving, roof edge, rocks and towers beyond it are backdrop.",[800,1210,1248,1480])
H=H[1:3]+H[:1]+H[3:]
json.dump(H,open('out/handoff.json','w'),indent=1)
