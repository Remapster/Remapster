import math,os
R=77
def arc(cx,cy,a,b,r=R,step=15):
    n=round(abs(b-a)/step); return [(round(cx+r*math.cos(math.radians(a+(b-a)*i/n))),round(cy+r*math.sin(math.radians(a+(b-a)*i/n)))) for i in range(n+1)]
# angles: 0 east, 90 south
north=[(1203,573)]+arc(1280,496,180,450)+[(1229,573)]
stairN_w=[(1203,573),(1203,931)]; stairN_e=[(1229,573),(1229,931)]
stubs=[(1203,931),(1126,931),(1126,893),(1113,893),(1113,918),(1101,918),(1101,837),(1088,838),(1075,842),(1075,918),(1063,918),(1063,893),(1050,893),(1050,931)]
nw=[(1050,931),(842,931),(842,943),(850,957),(947,957),(947,1020),(909,1059),(871,1059),(871,1021),(794,1021),(794,1059)]
west=[(794,1059)]+arc(768,1136,270,180)+[(691,1213)]
south=[(717,1213)]+arc(780,1252,270,360,39,30)+[(819,1290)]
broken=[(819,1290),(822,1301),(829,1306),(833,1315),(851,1321),(873,1341)]
se=[(873,1341),(1078,1341),(1077,1328),(1070,1315),(973,1315),(973,1239),(1011,1239),(1011,1226),(986,1226),(986,1213),(1067,1213),(1066,1200),(1064,1187),(986,1187),(986,1174),(1011,1174),(1011,1161),(973,1161),(973,1125),(1011,1085),(1050,1085)]
brokeN=[(1050,1085),(1062,1081),(1075,1078),(1090,1079),(1114,1083)]
eastb=[(1114,1083),(1128,1085)]+arc(1152,1008,90,0)+[(1229,931)]
stairS_w=[(691,1213),(691,1571)]; stairS_e=[(717,1213),(717,1571)]
last=[(717,1571),(717,1699),(785,1699),(789,1710),(797,1714),(797,1725)]+arc(640,1648,90,270)+[(691,1571)]
basin=[(806,1099),(858,1099),(869,1110),(869,1162),(858,1173),(806,1173),(795,1162),(795,1110)]
p1=[(1019,1003),(1029,1003),(1029,1013),(1019,1013)]; p2=[(x+128,y) for x,y in p1]
earth=broken+[(884,1325),(888,1305),(886,1280),(872,1273),(852,1271),(836,1279)]
def d(pts,z=False):
    o=[]
    for p in pts:
        if not o or o[-1]!=p:o.append(p)
    if z and o[0]==o[-1]:o.pop()
    return 'M'+' L'.join('%d,%d'%p for p in o)+(' Z' if z else '')
def P(i,c,l,pts,z=False): return f'<path id="{i}" class="{c}" data-layer="{l}" d="{pts if isinstance(pts,str) else d(pts,z)}"/>'
F='rm-f-floor_built';W='rm-s-wall_built';N='rm-s-wall'
court=stubs+nw+west+south+broken+se+brokeN+eastb
courtd=d(court,True)+' '+' '.join(d(h,True) for h in (basin,p1,p2))
G=[('first-platform','First Platform',[P('floor-1',F,'floor-L0',north,1),P('wall-tf45c7',W,'walls',[(1160,931),(1203,931)]+north+eastb[::-1])]),
('north-stairs','North Stairs',[P('floor-2',F,'floor-L0',stairN_w+stairN_e[::-1],1)]),
('court','Court',[P('floor-3',F,'floor-L0',courtd),P('floor-4','rm-f-floor_field','floor-L0',earth,1),
 P('wall-t1dc36',W,'walls',[(1160,931)]+stubs[1:]+nw[1:-2]+[(832,1021)]),P('wall-tf347b',W,'walls',se),
 P('wall-tfbb60',N,'walls',broken),P('wall-t978c8',N,'walls',brokeN),
 P('wall-1',W,'walls',basin,1),P('wall-t47c3c',W,'walls',p1,1),P('wall-teffbd',W,'walls',p2,1)]),
('south-stairs','South Stairs',[P('floor-5',F,'floor-L0',stairS_w+stairS_e[::-1],1)]),
('last-platform','Last Platform',[P('floor-6',F,'floor-L0',last,1),P('wall-t3cb91',W,'walls',[(832,1021),(794,1021)]+west+[(691,1571)]+last[::-1][1:]+south)])]
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=open(root+'/drawing.svg').read().split('</defs>')[0]+'</defs>\n'
for i,n,k in G: s+=f'<g id="{i}" data-name="{n}">\n'+'\n'.join(k)+'\n</g>\n'
open(root+'/out/drawing.svg','w').write(s+'</svg>\n')
