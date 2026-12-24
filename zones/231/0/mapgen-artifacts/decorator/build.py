import re,json
G={}
def add(a,s): G.setdefault(a,[]).append(s)
def poly(a,id,layer,cls,pts,tag='polygon'): add(a,f'<{tag} id="{id}" data-layer="{layer}" class="{cls}" points="{pts}"/>')
def water(a,id,p,c='rm-f-water'): poly(a,id,'water',c,p)
water('moat','water.moat-west','1024,960 1024,825 1081,825 1137,769 1148,769 1148,793 1157,801 1175,801 1184,793 1190,793 1190,896 1165,896 1101,960')
water('moat','water.moat-east','1242,793 1248,793 1257,801 1275,801 1284,793 1284,769 1299,769 1364,818 1421,772 1421,649 1478,592 1609,592 1792,775 1792,1025 1729,1088 1609,1088 1510,1187 1480,1156 1510,1126 1485,1101 1485,1024 1523,986 1523,960 1582,901 1552,880 1498,934 1472,934 1434,973 1344,973 1267,896 1242,896')
water('moat','water.channel-east','857,396 877,416 858,435 858,448 845,461 845,486 858,499 858,538 890,570 890,595 858,627 858,782 890,812 819,883 774,838 832,781 832,614 864,582 832,550 832,499 819,486 806,486 806,461 819,461 832,448 832,421')
water('moat','water.pool','819,934 914,839 960,883 960,973 909,973 896,986 870,986')
L='labormans-way'
water(L,'water.channel-west','710,403 768,461 781,461 781,486 755,486 730,512 730,525 691,525 691,487 678,474 678,435')
water(L,'water.channel-mid','691,563 730,563 730,602 704,602 691,589')
water(L,'water.yard-north','692,627 717,627 717,672 704,685 693,685 693,638 681,638')
water(L,'water.yard-south','693,710 704,710 717,723 717,768 692,768 681,757 693,757')
# gold
B='landmarks','rm-f-building rm-s-building'
def gold(a,id,p): poly(a,id,B[0],B[1],p)
gold(L,'plinth.guild-north-east','745,323 764,342 745,361 726,342')
gold(L,'plinth.guild-north-west','685,384 703,402 678,427 678,416 672,397')
gold(L,'plinth.guild-south-north','664,655 681,638 693,638 693,666 664,666')
gold(L,'plinth.guild-south-south','664,727 693,727 693,757 681,757 664,740')
gold('cathedral','cathedral.west','1528,745 1599,816 1536,880 1464,809')
gold('cathedral','cathedral.east','1643,855 1716,929 1648,996 1577,923 1586,914')
for i,q in (('west','1536,880 1549,867 1557,875 1544,888'),('east','1582,901 1591,909 1577,923 1569,914')): poly('cathedral','cathedral.pier-'+i,'landmarks','rm-f-paper rm-s-building',q)
gold('cathedral','cathedral.nave','1693,717 1739,763 1592,910 1546,864')
# stairs
n={}
def st(a,name,x1,y1,x2,y2):
    k=n[name]=n.get(name,0)+1
    f=lambda v:f'{v:g}'
    add(a,f'<line id="stair.{name}-{k}" data-layer="stairs" class="rm-s-stair" x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"/>')
def V(a,nm,xs,y1,y2): [st(a,nm,x,y1,x,y2) for x in xs]
def H(a,nm,ys,x1,x2): [st(a,nm,x1,y,x2,y) for y in ys]
def D(a,nm,ds,s1,s2): [st(a,nm,(s1+d)/2,(s1-d)/2,(s2+d)/2,(s2-d)/2) for d in ds] # treads "\"
def S(a,nm,ss): [st(a,nm,(s+d1)/2,(s-d1)/2,(s+d2)/2,(s-d2)/2) for s,d1,d2 in ss] # treads "/"
W='watchtower-road'
V(W,'road',range(576,602,5),858,896);H(W,'lane',range(912,934,5),627,666);V(W,'ranperre',range(577,600,5),947,998)
V('ranperre-gate','gate',[427,432],1062,1088)
H(L,'walk-n',range(499,522,5),666,691);H(L,'walk-s',range(563,589,5),666,691);V(L,'plaza',range(693,740,5),525,563)
H(L,'smith-n',range(653,681,5),640,664);H(L,'smith-s',range(718,744,5),640,664);V(L,'armoury',[650,655],529,554)
D(L,'wood-ne',[370,377,384,391,398],1034,1067);D(L,'wood-sw',[309,302,295,288,281],1034,1069)
S(L,'landing-n',[(s,246,281) for s in range(1362,1406,7)]);D(L,'landing-s',range(196,240,7),1411,1445)
S(L,'yard-n',[(s,131,min(167,s-1254)) for s in range(1395,1438,7)]);D(L,'yard-s',range(-6,37,7),1524,1566)
D('market-street','inn',[-184,-190,-196,-202],1785,1816);H('market-street','furniture',[1046,1050,1054],868,893)
P='parade-ground'
V(P,'windurst',[1089,1094,1099],1093,1108);D(P,'jeuno',[-53,-60,-67],2309,2335)
for i,d in enumerate([-53,-60,-67]):
    st(P,'bastok',2432-(2309+d)/2,(2309-d)/2,2432-(2335+d)/2,(2335-d)/2)
D(P,'cathedral-approach',range(464,486,5),2419,2495);D(P,'cathedral-door',[644,650,656,662],2432,2483)
# kerbs
def k(a,id,p): poly(a,'kerb.'+id,'decorations','rm-s-detail',p,'polyline')
k(P,'north-west','994,1012 1126,1012 1149,1034 1166,1018 1191,1005')
k(P,'bridge-west','1191,960 1191,896')
k(P,'north-east','1241,1005 1270,1018 1286,1037 1298,1062 1357,1062 1440,979')
k(P,'bridge-east','1241,960 1241,896')
k(P,'east','1485,1024 1478,1018 1421,1074 1421,1100 1478,1156')
k(P,'west','994,1036 1129,1036 1141,1049 1134,1060 1130,1089 1074,1090')
k(P,'south-west','1074,1112 1126,1112 1140,1138 1152,1148 1152,1153 1110,1197')
k(P,'south-east','1322,1197 1280,1153 1280,1148 1292,1139 1306,1112 1382,1112 1452,1184')
k(P,'gate-west','1123,1214 1178,1165 1191,1171 1191,1300')
k(P,'gate-east','1309,1214 1254,1165 1241,1171 1241,1300')
M='market-street'
k(M,'north','756,861 756,871 780,871 780,908 794,935 794,948 858,1012 905,1012 918,1000 935,1000 950,1012 968,1012')
k(M,'market-west','692,933 756,933 803,981 786,999')
k(M,'south','806,1010 819,998 858,1037 868,1037 868,1062')
k(M,'market-south-east','893,1050 893,1037 905,1037 918,1024 935,1024 950,1036 994,1036')
k(M,'inn-west','744,1019 766,994 766,986 772,980 779,986')
k(M,'inn-south','787,1063 811,1039 817,1040 825,1032 818,1026')
BED='rm-f-vegetation rm-s-detail'
def bed(a,id,p): poly(a,'bed.'+id,'decorations',BED,p)
bed(M,'inn-north','779,986 787,985 793,991 786,998 776,991');bed(M,'inn-south','811,1009 818,1016 814,1027 805,1018')
bed(M,'a','815,962 819,959 830,970 826,974');bed(M,'b','831,977 834,974 845,985 842,989')
bed(M,'c','864,1002 880,1002 880,1007 864,1007');bed(M,'d','887,1002 903,1002 903,1007 887,1007')
bed('residential-way','way','1629,1206 1633,1203 1643,1214 1640,1218')
# fountain
poly(P,'fountain.terrace','decorations','rm-s-detail','1191,1036 1241,1036 1254,1049 1254,1127 1241,1140 1191,1140 1178,1127 1178,1049')
for i,(x,y) in enumerate([(1180,1062),(1180,1097),(1246,1062),(1246,1097)]): bed(P,f'fountain-{i+1}',f'{x},{y} {x+6},{y} {x+6},{y+17} {x},{y+17}')
poly(P,'fountain','landmarks','rm-f-paper rm-s-building','1209,1059 1223,1059 1232,1068 1232,1108 1223,1117 1209,1117 1200,1108 1200,1068')
water(P,'fountain.water','1211,1064 1221,1064 1227,1070 1227,1106 1221,1112 1211,1112 1205,1106 1205,1070','rm-f-pond')
G[P][-1]=G[P][-1].replace('data-layer="water"','data-layer="landmarks"')
import subprocess
t=subprocess.check_output(['git','show','fd5a7d0:out/decor.svg'],text=True)
for a,l in G.items():
    t,c=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',t); assert c==1,a
open('out/decor.svg','w').write(t)

import subprocess
d=json.loads(subprocess.check_output(['git','show','fd5a7d0:out/labels.json'])) 
E={l['id'].split(':')[1]:l for l in d['labels']}
def ex(i,gap,ln,off,al,va,wrap=320,text=None,ang=None):
    l=E[i];l['arrow'].update(gap=gap,length=ln);l['label'].update(offset=off,align=al,valign=va,wrap=wrap)
    if text:l['label']['text']=text
l=E['z6fa'];del l['arrow'];l['anchor']['map']=[807,597]
l['label'].update(offset=[128,30],align='left',valign='middle',wrap=240)
l['leader']={'points':[[90,0]],'shape':'straight','start':'dot','attach':'left'}
ex('z6f2',77,84,[-12,-65],'right','middle')
ex('z6f8',42,84,[-140,0],'right','middle',text='Watchtower')
E['z6f8']['note']="gamemap: printed at (226, 869), in red; the zone line leads to West Ronfaure (exits.json rid:z6f8>z2sb)"
ex('z6f0',68,70,[0,150],'center','top',260)
ex('z6f6',52,84,[106,-104],'left','bottom',420)
ex('zmr2',28,50,[66,6],'left','top',240)
new=[dict(id='exit.chateau',type='exit',style='label.exit.city',anchor={'map':[1216,724]},arrow={'angle':270.0,'gap':34,'length':84},label={'text':"Chateau d'Oraguille",'offset':[0,-154],'align':'center','valign':'bottom','wrap':260},note="gamemap: printed at (1185, 510)")]
def b(id,text,a,off,al,lead,pt,room=None,typ='building',**kw):
    l=dict(id=id,type=typ,anchor={'map':a},label={'text':text,'offset':off,'align':al,'valign':'middle',**kw},note=f'gamemap: printed at {pt}')
    if room:l['room']=room
    if lead is not None:l['leader']={'points':lead,'shape':'straight','start':'dot'}
    new.append(l)
b('shop.carpenters',"Carpenters' Guild",[662,325],[-179,-111],'right',[[-111,-111]],'(318, 185)',350)
b('shop.armoury','Royal Armoury',[615,545],[-168,-127],'right',[[-40,0],[-150,-127]],'(303, 418)',355)
b('shop.blacksmiths',"Blacksmiths' Guild",[612,698],[-172,-85],'right',[[-62,0],[-147,-85]],'(277, 553)',351)
b('shop.inn','Phoenix Perch Inn',[739,1050],[-69,192],'right',[[0,192]],'(493, 1242)',353)
b('shop.furniture',"Justi's Furniture",[901,1076],[-79,246],'right',[[0,246]],'(672, 1322)',354)
b('shop.windurst','Consulate of Windurst',[1000,1106],[-68,300],'right',[[0,300]],'(705, 1406)',356)
b('shop.jeuno','Consulate of Jeuno',[1066,1246],[-69,250],'right',[[0,250]],'(813, 1496)',358)
b('shop.bastok','Consulate of Bastok',[1366,1246],[76,160],'left',[[0,160]],'(1631, 1406)',357)
b('building.cathedral','Cathedral',[1712,760],[43,-243],'center',[[43,0]],'(1748, 517)')
new[-1]['leader']['attach']='bottom'
b('water.moat','Moat',[1534,645],[0,0],'center',None,'(1534, 645)',typ='water_name')
b('place.drawbridge','Drawbridge',[1216,760],[116,-28],'center',None,'(1215, 853); moved to the paper beside the bridge head, off the water',typ='place')
b('place.laborman',"Laborman's Way",[781,540],[94,-35],'left',None,'(885, 685); moved out, as walls and channels cross it there',typ='place',wrap=190)
b('place.parade','Parade Ground',[1216,1008],[0,-28],'center',None,'(1222, 1008); a little higher, clear of the road round the fountain',typ='place')
b('place.ranperre','Ranperre Gate',[475,1000],[12,-5],'center',None,'(553, 1078); moved inside the square, wrapped, one type smaller to clear the wall',typ='region',wrap=130)
d['labels']+=new
json.dump(d,open('out/labels.json','w'),indent=1)
