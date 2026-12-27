import re
# a piece: list of (seg, x, y); seg 'L', ('Q',cx,cy), ('A',r,sweep); first entry's seg is None
def P(*a):
    out=[(None,*a[0])]
    for p in a[1:]:
        out.append(('L',*p) if len(p)==2 else (p[0],p[1],p[2]))
    return out
Q=lambda cx,cy,x,y:(('Q',cx,cy),x,y)
A=lambda r,s,x,y:(('A',r,s),x,y)
def rev(p):
    out=[(None,*p[-1][1:])]
    for i in range(len(p)-1,0,-1):
        s=p[i][0]
        if s[0]=='A': s=('A',s[1],1-s[2])
        out.append((s,*p[i-1][1:]))
    return out
def mir(p):
    out=[]
    for s,x,y in p:
        if s and s[0]=='Q': s=('Q',s[1],2048-s[2])
        elif s and s[0]=='A': s=('A',s[1],1-s[2])
        out.append((s,x,2048-y))
    return out
def cat(*ps):
    o=list(ps[0])
    for p in ps[1:]:
        assert o[-1][1:]==p[0][1:],(o[-1],p[0]); o+=p[1:]
    return o
def d(p,close=False):
    s=''
    for g,x,y in p:
        if g is None: s+=f'M{x},{y}'
        elif g=='L': s+=f' L{x},{y}'
        elif g[0]=='Q': s+=f' Q{g[1]},{g[2]} {x},{y}'
        else: s+=f' A{g[1]},{g[1]} 0 0 {g[2]} {x},{y}'
    return s+(' Z' if close else '')
S=lambda p:rev(mir(p))
ramp_o=P((812,1173),(790,1175),(771,1170),(747,1142),(745,1122),(748,1085),(746,1046),(750,1027),(780,1002),(816,1004),(836,1009),(866,1009))
ramp_i=P((866,1039),(836,1039),(816,1043),(795,1048),(788,1070),(788,1104),(793,1127),(812,1133))
cw=P((866,1009),(881,994),(881,964))
ov=P((881,964),(887,964),(887,957),(880,957),(874,947),Q(857,935,855,912),(849,904),(849,888),(855,880),Q(857,857,874,845),(878,836),(886,834),(888,829),(904,829),(906,834),(914,836),(918,845),Q(935,857,937,880),(937,887),(960,887),(960,881))
def room(dx): return P(*[(x+dx,y) for x,y in [(986,881),(986,875),(983,868),(974,868),(974,849),(983,849),(983,840),(1001,840),(1001,849),(1010,849),(1010,868),(1001,868),(998,875),(998,881)]])
c1=P((960,881),(986,881)); r1=room(0); c2=P((998,881),(1050,881)); r2=room(64)
c3=P((1062,881),(1168,881),(1186,888))
gh=P((1186,888),(1199,903),(1216,903),A(57,1,1273,960),(1273,980),(1281,980),A(51,1,1306,1024))
N=cat(cw,ov,c1,r1,c2,r2,c3,gh)
ce=P((911,1024),(911,964))
ove=P((911,964),(905,964),(905,957),(912,957),(918,947),Q(935,935,937,912),(937,905),(960,905),(960,911))
cs=P((960,911),(1166,911),(1178,920))
hw=P((1178,920),(1166,933),A(57,0,1159,960),(1159,980),(1148,980),A(52,0,1129,1009))
cc=P((1129,1009),(1088,1009))
cof=P((1088,1009),(1074,996),(1038,996),(1025,1011),(1019,1018),(1019,1024))
M=cat(ce,ove,cs,hw,cc,cof)
outer=cat(ramp_o,N,S(N),ramp_i); hole=rev(cat(M,S(M)))
B='rm-s-wall_built'
G={}
def w(a,i,p): G.setdefault(a,[]).append(f'<path id="{i}" data-layer="walls" class="{B}" d="{d(p)}"/>')
def split(p,*at):
    """cut p on its straight runs at the given points, so that no corner is a joint"""
    out=[]; cur=[p[0]]; at=list(at)
    for q in p[1:]:
        while at:
            (x0,y0),(x1,y1)=cur[-1][1:],q[1:]; x,y=at[0]
            if q[0]=='L' and (x1-x0)*(y-y0)==(y1-y0)*(x-x0) and min(x0,x1)<=x<=max(x0,x1) and min(y0,y1)<=y<=max(y0,y1):
                cur.append(('L',x,y)); out.append(cur); cur=[(None,x,y)]; at.pop(0)
            else: break
        cur.append(q)
    assert not at,at
    return out+[cur]
m=lambda *a:[(x,2048-y) for x,y in a]
o=split(outer,(850,1009),(881,980),(970,881),(1150,881),*m((1150,881),(970,881),(881,980),(850,1009)))
h=split(cat(M,S(M)),(911,980),(970,911),(1150,911),(1110,1009),*m((1110,1009),(1150,911),(970,911),(911,980)))
G['west-ramp']=['<path id="floor-2" data-covered="no" data-layer="context" class="rm-f-floor_built" d="M812,1133 L844,1133 L844,1170 L812,1173 Z"/>']
w('west-ramp','wall-t0d6af',o[0]); w('west-ramp','wall-tb143c',o[8])
G['west-corridor']=[f'<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_built" d="{d(outer,1)} {d(hole[:-1],1)}"/>']
w('west-corridor','wall-1',o[1]); w('west-corridor','wall-2',o[7]); w('west-corridor','wall-td178b',cat(h[8],h[0]))
w('north-hall','wall-3',o[2]); w('north-hall','wall-4',h[1])
w('south-hall','wall-5',o[6]); w('south-hall','wall-6',h[7])
w('north-corridor','wall-7',o[3]); w('north-corridor','wall-8',h[2])
w('south-corridor','wall-9',o[5]); w('south-corridor','wall-10',h[6])
w('great-hall','wall-t03d04',o[4]); w('great-hall','wall-ta0807',h[3]); w('great-hall','wall-ta9c7f',h[5])
w('coffer-chamber','wall-11',h[4]); w('coffer-chamber','wall-12',P((1088,1009),(1088,1015))); w('coffer-chamber','wall-13',P((1088,1039),(1088,1033)))
t=open('out/drawing.svg').read(); head=t[:t.index('</defs>')+7]
o=head+'\n'
for a,l in G.items():
    o+=f'<g id="{a}" data-name="{a.replace("-"," ").title()}">\n'+'\n'.join(l)+'\n</g>\n'
open('out/drawing.svg','w').write(o+'</svg>\n')
