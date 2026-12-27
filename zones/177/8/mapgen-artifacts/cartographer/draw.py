import re
P={}  # area -> list of open wall runs
def add(a,*pts): P.setdefault(a,[]).append(list(pts)); return list(pts)
mx=lambda r:[(2048-x,y) for x,y in r]
my=lambda r:[(x,2048-y) for x,y in r]
rv=lambda r:r[::-1]
# ramp
ro=add('ramp',(875,812),(872,787),(879,768),(906,747),(1018,747),(1042,772),(1048,796),(1043,820),(1039,836),(1039,866),(1053,881))
ri=add('ramp',(915,812),(921,793),(947,787),(976,787),(999,793),(1006,820),(1009,836),(1009,866),(995,881))
# NW hall: corridor N side -> round N, W, S -> west corridor W side
nw_out=[(964,881),(964,890),(956,890),(956,880),(949,875),(935,859),(914,855),(902,848),(890,848),(878,855),(857,859),(843,875),(834,880),(829,887),(829,905),(834,912),(843,917),(857,933),(878,937),(886,941),(886,960),(882,960)]
nw_in=[(910,960),(906,960),(906,941),(914,937),(935,933),(949,917),(956,912),(956,902),(964,902),(964,910)]
def cell_n(cx,y=910):  # on the south side of the north corridor, west to east
    return (lambda h:[(cx-a,b) for a,b in h]+[(cx,953)]+[(cx+a,b) for a,b in h[::-1]])([(6,y),(6,916),(9,924),(17,924),(19,934),(17,943),(9,943),(9,950)])
def cell_w(cy): # west corridor, north to south
    return (lambda h:[(a,cy-b) for a,b in h]+[(839,cy)]+[(a,cy+b) for a,b in h[::-1]])([(882,6),(875,6),(867,9),(867,17),(858,19),(849,17),(849,9),(842,9)])
sh=lambda r,d:[(x,y+d) for x,y in r]
sw_out=[(882,1088),(886,1088),(886,1107),(878,1111),(857,1115),(843,1131),(834,1136),(829,1143),(829,1161),(834,1168),(843,1173),(857,1189),(878,1193),(890,1200),(902,1200),(914,1193),(935,1189),(949,1173),(956,1168),(956,1158),(964,1158),(964,1166)]
sw_in=[(964,1137),(964,1146),(956,1146),(956,1136),(949,1131),(935,1115),(914,1111),(906,1107),(906,1088),(910,1088)]
for n,r in (('hall-north-west',nw_out),('hall-north-west',nw_in),('hall-south-west',sw_out),('hall-south-west',sw_in),
            ('hall-north-east',mx(nw_out)),('hall-north-east',mx(nw_in)),('hall-south-east',mx(sw_out)),('hall-south-east',mx(sw_in))): add(n,*r)
prison=add('prison',(995,1137),(1009,1123),(1011,1086),(1002,1076),(1002,1036),(1016,1021),(1032,1021),(1046,1036),(1046,1076),(1037,1086),(1039,1123),(1053,1137))
c1,c2=cell_n(992),cell_n(1056)
s1,s2=sh(c1,256),sh(c2,256)
w1,w2=cell_w(992),cell_w(1056)
# corridors: straight runs
add('corridor-north',(961,881),(995,881)); add('corridor-north',(1053,881),(1087,881))
add('corridor-south',(961,1137),(995,1137)); add('corridor-south',(1053,1137),(1087,1137))
for a,y in (('corridor-north',910),('corridor-south',1166)):
    for x0,x1 in ((961,986),(998,1050),(1062,1087)): add(a,(x0,y),(x1,y))
add('corridor-west',(910,960),(910,1088)); add('corridor-east',(1138,960),(1138,1088))
for y0,y1 in ((960,986),(998,1050),(1062,1088)):
    add('corridor-west',(882,y0),(882,y1)); add('corridor-east',(1166,y0),(1166,y1))
for a,r in (('cell-north-west',c1),('cell-north-east',c2),('cell-south-west',s1),('cell-south-east',s2),
            ('cell-west-north',w1),('cell-west-south',w2),('cell-east-north',mx(w1)),('cell-east-south',mx(w2))): add(a,*r)
outer=ro+mx(nw_out)+mx(w1)+mx(w2)+mx(sw_out)+rv(s2)+rv(s1)+rv(sw_out)+rv(w2)+rv(w1)+rv(nw_out)+rv(ri)
inner=nw_in+c1+c2+rv(mx(nw_in))+rv(mx(sw_in))+rv(prison)+sw_in
d=lambda r,z='':'M'+' L'.join(f'{x},{y}' for x,y in r)+z
n=0
o=['<g id="palace-floor" data-name="Palace floor">',
 f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d(outer,"Z")} {d(inner,"Z")}"/>','</g>',
 '<g id="passage-map-1" data-name="Passage to map 1">','<path id="floor-2" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M875,812 L915,812 L915,845 L878,845Z"/>','</g>']
# walls: the floor's own edge, cut at square corners, where a joint does not show
def split(ring,cuts,closed):
    out=ring+[ring[0]] if closed else ring[:]
    marks=[out.index(c) for c in cuts]
    assert marks==sorted(marks),marks
    parts=[out[a:b+1] for a,b in zip([0]+marks,marks+[len(out)-1])]
    return parts
W=split(outer,[(1084,881),(1166,1050),(998,1166),(882,998),(964,881)],False)
I=split(inner,[(998,910),(1138,1088),(1084,1137),(964,1137)],True)
names=['ramp-outer','east-north','east-south','west-south','west-north','ramp-inner']
names=[('ramp',W[0]),('hall-north-east',W[1]),('hall-south-east',W[2]),('hall-south-west',W[3]),('hall-north-west',W[4]),('ramp',W[5])]
names+=list(zip(['hall-north-west','hall-north-east','hall-south-east','prison','hall-south-west'],I))
Q={}
for a,r in names: Q.setdefault(a,[]).append(r)
for a,rs in Q.items():
    o.append(f'<g id="{a}" data-name="{a.replace("-"," ").capitalize()}">')
    for r in rs: o.append(f'<path id="wall-{(n:=n+1)}" class="rm-s-wall_built" data-layer="walls" d="{d(r)}"/>')
    o.append('</g>')
t=open('drawing.svg').read()
t=t[:t.index('</defs>')]+'</defs>\n</svg>\n'
open('out/drawing.svg','w').write(t.replace('</svg>','\n'.join(o)+'\n</svg>'))
