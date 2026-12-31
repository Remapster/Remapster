import math,re
a=math.radians(305.9);d=(math.cos(a),math.sin(a));p=(-d[1],d[0]);o=(860,1270)
P=lambda t,s:(round(o[0]+t*d[0]+s*p[0]),round(o[1]+t*d[1]+s*p[1]))
T=[(-9,23),(200,231),(407,439),(616,646),(823,855),(989,1021)]
E=1058
def side(wall,face,jamb):
    r=[]
    for a0,b0 in T: r+=[P(a0,wall),P(a0,face),P(b0,face),P(b0,wall)]
    return r+[P(E,wall),P(E,jamb)]
nw=[(791,1264)]+side(-59,-35.5,-31); se=[(888,1335)]+side(61.5,37.5,35)
k=1+3*4   # the fourth pier starts here: the stairs
top=[(791,1264),(696,1254),(679,1275)]
pnw=[(679,1275),(688,1319),(688,1341),(681,1349),(670,1349),(653,1335),(628,1297)]
west=[(628,1297),(600,1297),(539,1380),(528,1484),(570,1580),(600,1585)]
psw=[(600,1585),(631,1553),(650,1543),(660,1546),(666,1555),(662,1576),(641,1617)]
south=[(641,1617),(655,1642),(759,1653),(854,1610),(916,1526),(908,1501)]
pe=[(908,1501),(863,1487),(844,1475),(842,1465),(846,1456),(867,1448),(913,1446)]
east=[(913,1446),(927,1422),(888,1335)]
D=lambda q,z='':'M'+' L'.join('%d,%d'%x for x in q)+z
W=lambda i,q:f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{D(q)}"/>'
F=lambda i,l,q,x='':f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}"{x} d="{D(q," Z")}"/>'
rim=[]
for q in (top,pnw,west,psw,south,pe,east): rim+=q if not rim else q[1:]
floor=rim+se[1:]+nw[:0:-1]
arena=[W('wall-t0cbcd',top),W('wall-t084b3',pnw),W('wall-1',west),W('wall-t9ed31',psw),W('wall-tbc340',south),W('wall-t75275',pe),W('wall-t8efce',east)]
corr=[W('wall-t20787',nw[:k+1]),W('wall-tdfe55',nw[k:]),W('wall-t049e9',se[:k+1]),W('wall-t90e59',se[k:])]
ctx=[P(E,-31),P(E+46,-31),P(E+46,35),P(E,35)]
g=lambda i,n,b:f'<g id="{i}" data-name="{n}">\n'+'\n'.join(b)+'\n</g>\n'
s=open('out/drawing.svg').read(); s=s[:s.index('</defs>')+8]
s+=g('arena','Arena',[F('floor-1','floor-L0',floor)]+arena)+g('corridor','Corridor',[F('floor-2','context',ctx,' data-covered="yes"')]+corr)+'</svg>\n'
open('out/drawing.svg','w').write(s)
