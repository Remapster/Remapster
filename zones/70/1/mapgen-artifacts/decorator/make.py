import re,json
S=open('decor.svg').read()
G={}
def add(g,s): G.setdefault(g,[]).append(s)
m=lambda x:2048-x
n=[0]
def stair(g,x0,y0,x1,y1,axis,cnt,mirror=None):
    """axis 'x': climb runs along x (treads vertical)"""
    for grp,f in ((g,lambda x:x),)+(((mirror,m),) if mirror else ()):
        n[0]+=1
        d=[]
        for i in range(cnt):
            st=(x1-x0 if axis=='x' else y1-y0)//(cnt-1)
            if axis=='x':
                x=x0+i*st; a=(f(x),y0,f(x),y1)
            else:
                y=y0+i*st; a=(f(x0),y,f(x1),y)
            add(grp,'<path id="stair-%d-%d" data-layer="stairs" class="rm-s-stair" d="M%d,%d L%d,%d"/>'%((n[0],i+1)+a))
NW,SW,NE,SE='stable-northwest','stable-southwest','stable-northeast','stable-southeast'
RW,RE='race-hall-west','race-hall-east'
stair(NW,746,1023,758,1043,'y',5,NE); stair(NW,759,1050,771,1062,'x',4,NE)
stair(NW,925,1050,938,1062,'x',4,NE); stair(NW,951,1062,963,1075,'x',4,NE)
stair(SW,720,1087,733,1107,'y',5,SE); stair(SW,739,1114,765,1126,'x',6,SE)
stair(SW,925,1114,938,1126,'x',4,SE); stair(SW,951,1101,963,1114,'x',4,SE)
stair(RW,771,1171,784,1197,'y',6,RE); stair(RW,790,1203,816,1216,'x',6,RE)
stair(RW,925,1235,938,1248,'x',4,RE); stair(RW,951,1222,963,1235,'x',4,RE)
N='stable-north'
stair(N,986,765,998,790,'y',6); stair(N,986,803,998,828,'y',6)
stair(N,986,988,998,1001,'y',4); stair(N,998,1017,1011,1029,'y',4)
# short flights beside the carpets, 4 treads
for g,mg,y0,y1 in ((NW,NE,1037,1047),(NW,NE,1065,1075),(SW,SE,1101,1111),(SW,SE,1129,1139)):
    stair(g,813,y0,825,y1,'x',4,mg)
stair(N,973,877,983,889,'y',4); stair(N,1001,877,1011,889,'y',4)
def poly(g,i,layer,pts,cls,close=True):
    add(g,'<path id="%s" data-layer="%s" class="%s" d="M%s%s"/>'%(i,layer,cls,' L'.join('%d,%d'%p for p in pts),' Z' if close else ''))
F='rm-f-paper rm-s-decoration'
def counter(g,i,fill,line):
    poly(g,i+'-top','decorations',fill,'rm-f-paper'); poly(g,i,'decorations',line,'rm-s-decoration',False)
for g,i,ys in ((NW,'northwest',((1037,1045,1),(1075,1067,-1))),(SW,'southwest',((1101,1109,1),(1139,1131,-1)))):
    for k,(w,e,d) in enumerate(ys,1):
        c=e-4*d; q=w+2*d
        fill=[(783,q),(783,e),(802,e),(806,c),(806,q)]; line=[(783,e),(802,e),(806,c),(806,q)]
        counter(g,'counter-%s-%d'%(i,k),fill,line)
        counter(g.replace('west','east'),'counter-%s-%d'%(i.replace('west','east'),k),[(m(x),y) for x,y in fill],[(m(x),y) for x,y in line])
counter(N,'counter-north-1',[(975,847),(981,847),(981,866),(977,870),(975,870)],[(981,847),(981,866),(977,870),(975,870)])
counter(N,'counter-north-2',[(1009,847),(1003,847),(1003,866),(1007,870),(1009,870)],[(1003,847),(1003,866),(1007,870),(1009,870)])
counter('desk-hall','counter-desk',[(999,1240),(999,1230),(1003,1226),(1045,1226),(1049,1230),(1049,1240),(1039,1240),(1039,1233),(1009,1233),(1009,1240)],[(999,1240),(999,1230),(1003,1226),(1045,1226),(1049,1230),(1049,1240)])
poly('hub','hub-counter','landmarks',[(1015,1091),(1033,1091),(1037,1095),(1037,1113),(1033,1117),(1015,1117),(1011,1113),(1011,1095)],'rm-f-paper rm-s-building')
poly('hub','hub-stove','landmarks',[(1019,1099),(1029,1099),(1029,1109),(1019,1109)],'rm-s-decoration')
poly(RW,'stall-west','decorations',[(849,1262),(861,1262),(861,1268),(849,1268)],F)
poly(RE,'stall-east','decorations',[(1188,1262),(1200,1262),(1200,1268),(1188,1268)],F)
for g,l in G.items():
    S,c=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda k:k.group(1)+'\n'.join(l)+'\n',S); assert c==1,g
open('out/decor.svg','w').write(S)
def lab(i,t,a,c,pts,attach,px):
    return {"id":i,"type":"place","anchor":{"map":a},"label":{"text":t,"offset":[c[0]-a[0],c[1]-a[1]],"align":"center"},
     "leader":{"points":[[p[0]-a[0],p[1]-a[1]] for p in pts],"shape":"straight","start":"dot","attach":attach},"note":"gamemap: printed at (%d, %d)"%px}
L=[lab('stable.jeuno','Jeuno',[1038,902],(1189,660),[(1189,751)],'bottom',(1189,660)),
 lab('stable.sandoria',"San d'Oria",[838,1010],(553,864),[(692,864)],'right',(553,860)),
 lab('stable.alzahbi','Al Zahbi',[1210,1010],(1470,864),[(1356,864)],'left',(1470,860)),
 lab('stable.bastok','Bastok',[838,1166],(551,1312),[(692,1312)],'right',(551,1312)),
 lab('stable.windurst','Windurst',[1210,1166],(1516,1312),[(1356,1312)],'left',(1516,1312))]
json.dump({"units":"px","labels":L},open('out/labels.json','w'),indent=1,ensure_ascii=False)
