"""r1, F003: a neck 5 px long and 8 px wide at every doorway. The map is the same turned by 180 degrees round (960, 1088)."""
import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
R=lambda ps:[(1920-x,2176-y) for x,y in ps]
S=lambda ps:[(x+128,y) for x,y in ps]
def ext(ps):
    "both ends 2 px further, into the chamber: no seam in the doorway"
    def e(a,b): s=lambda v:(v>0)-(v<0); return (a[0]+2*s(a[0]-b[0]),a[1]+2*s(a[1]-b[1]))
    return [e(ps[0],ps[1])]+ps[1:-1]+[e(ps[-1],ps[-2])]
W={}; Fl={}
W['t39e61']=P("1028,994 1028,989 1036,989 1036,957 1085,957 1085,899 835,899 835,957 884,957 884,989 892,989 892,994")
W['tb0523']=P("1020,994 1020,989 1012,989 1012,957 908,957 908,989 900,989 900,994")
W['t7bf29']=P("892,994 884,994 884,1036 926,1036 926,1028 931,1028")
W['t8ccd7']=P("900,994 908,994 908,1012 926,1012 926,1020 931,1020")
W['t8cc1d']=S(W['t7bf29']); W['t6b6ea']=S(W['t8ccd7'])
nw=P("884,955 908,955 908,989 900,989 900,994 908,994 908,1012 926,1012 926,1020 933,1020 933,1028 926,1028 926,1036 884,1036 884,994 892,994 892,989 884,989")
Fl['north-west-corridor']=nw; Fl['north-east-corridor']=S(nw)
Fl['south-east-corridor']=R(nw); Fl['south-west-corridor']=R(S(nw))
W['tb3117']=P("764,1059 764,1054 756,1054 756,1012 798,1012 798,1020 803,1020")
W['t762de']=P("803,1028 798,1028 798,1036 780,1036 780,1054 772,1054 772,1059")
W['t27ddd']=P("803,1156 798,1156 798,1164 756,1164 756,1122 764,1122 764,1117")
W['tdc5d3']=P("772,1117 772,1122 780,1122 780,1140 798,1140 798,1148 803,1148")
Fl['west-upper-corridor']=ext(W['tb3117'])+ext(W['t762de'])
Fl['west-lower-corridor']=ext(W['t27ddd'])+ext(W['tdc5d3'])
Fl['east-lower-corridor']=R(Fl['west-upper-corridor']); Fl['east-upper-corridor']=R(Fl['west-lower-corridor'])
W['tdcb11']=P("828,1053 828,1058 820,1058 820,1100 861,1100 861,1092 866,1092")
W['t1b4d7']=P("836,1053 836,1058 844,1058 844,1076 861,1076 861,1084 866,1084")
W['t081e5']=P("866,1084 866,1076 926,1076 926,1084 931,1084")
W['tdbb16']=P("931,1092 926,1092 926,1100 866,1100 866,1092")
Fl['west-stair-corridor']=P("828,1051")+W['tdcb11'][1:]+W['tdbb16'][::-1][1:-1]+P("933,1092 933,1084")+W['t081e5'][::-1][1:]+W['t1b4d7'][::-1][1:-1]+P("836,1051")
Fl['east-stair-corridor']=R(Fl['west-stair-corridor'])
for a,b in dict(t39e61='t095ae',tb0523='t67daf',t7bf29='taeb1a',t8ccd7='t19a8d',t8cc1d='t659e3',t6b6ea='tc3827',tb3117='t3c785',
  t762de='t39074',t27ddd='t03827',tdc5d3='ted009',tdcb11='t1e0b5',t1b4d7='t7ac1e',t081e5='t02ecd',tdbb16='tdf5dc').items(): W[b]=R(W[a])
D=lambda ps:"M"+" L".join(f"{x},{y}" for x,y in ps)
s=open('scratch/r0.svg').read()
s=re.sub(r'<path id="wall-(1|2|3|4|t2cc18|t59778)" .*\n','',s)          # now part of the lines beside them
near={1019:1020,1029:1028,827:828,837:836,763:764,773:772,1147:1148,1157:1156,1083:1084,1093:1092}
out=[];area=''
for l in s.split('\n'):
    m=re.match(r'<g id="([^"]+)"',l); area=m[1] if m else area
    m=re.match(r'<path id="(floor|wall)-(\w+)"',l)
    if m:
        d=None
        if m[1]=='wall' and m[2] in W: d=D(W[m[2]])
        elif m[1]=='wall': d=re.sub(r'\d+',lambda n:str(near.get(int(n[0]),n[0])),re.search(r' d="([^"]+)"',l)[1])
        elif area in Fl: d=D(Fl[area])+' Z'
        if d: l=re.sub(r' d="[^"]+"',f' d="{d}"',l)
    out.append(l)
open('out/drawing.svg','w').write('\n'.join(out))
