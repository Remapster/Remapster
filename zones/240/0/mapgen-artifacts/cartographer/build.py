# round 1 only: out/drawing.svg was edited in place since, do not run again
import re,html
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
T={m[0]:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m[1])] for m in re.findall(r'id="(wall-t\w+)"[^>]* d="([^"]*)"',open('walls.svg').read())}
def t(n,a=None,b=None,rev=False):
    p=T['wall-t'+n][:]
    if rev:p=p[::-1]
    i=p.index(a) if a else 0; j=p.index(b) if b else len(p)-1
    return p[i:j+1]
def P(s): return [tuple(map(int,q.split(','))) for q in s.split()]
def drop(l,s): d=set(P(s)); return [p for p in l if p not in d]
G={}; names={}
def area(i,n): G[i]=[]; names[i]=n
for i,n in [('west-gate',"Shiva's Gate"),('fishmonger-landing','Fishmonger Landing'),('north-road','Road to Windurst Waters'),('consulate','Consulate of Bastok'),('warehouse-3','Third warehouse'),('orastery','Orastery'),('fishermens-guild',"Fishermen's Guild pier"),('rock-passage-west','West rock passage'),('warehouses','Warehouses 1 and 2'),('mid-harbour','Middle harbour'),('ship-pier','Pier of the three ships'),('rock-passage-east','East rock passage'),('east-harbour','East harbour'),('mog-plaza','Residential gate'),('woods-road','Road to Windurst Woods'),('air-travel-agency','Air Travel Agency'),('blacktea-river','Blacktea River'),('shores','Shores and capes'),('islets','Islets'),('outer-docks','Rafts and jetties'),('lighthouse','Lighthouse')]: area(i,n)
for r in (408,409,410,411,412,413,416): area(f'room-{r}',f'Room {r}')
n=[0,0]
def d(subs): return ' '.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in (s[:-1] if len(s)>2 and s[0]==s[-1] else s))+(' Z' if len(s)>2 and s[0]==s[-1] else '') for s in subs)
def add(a,layer,cls,subs,id=None,extra=''):
    if not id:
        k=0 if 'floor' not in cls and layer!='interiors' else 1
        n[k]+=1; id=('wall-','floor-')[k]+str(n[k])
    ev=' fill-rule="evenodd"' if 'floor' in cls and len(subs)>1 else ''
    G[a].append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra}{ev} d="{d(subs)}"/>')
def nat(a,s,id=None,layer='walls'): add(a,layer,'rm-s-wall',[s],id and 'wall-t'+id)
def built(a,s,id=None,layer='walls'): add(a,layer,'rm-s-wall_built',s if isinstance(s[0],list) else [s],id and 'wall-t'+id)
def thin(a,s,id=None): add(a,'walls','rm-s-water_edge',[s],id and 'wall-t'+id)
def room(r,subs): add(f'room-{r}','interiors','rm-s-detail',subs,None,f' data-sub-area="{r}"')
# ---- west
gN=P('192,512 218,516'); 
nroadL=drop(t('07722',(228,506)),'366,581 366,590'); nroadL.insert(nroadL.index((371,599)),(364,587))
iL=nroadL.index((573,525)); L_in=nroadL[:iL+1]+[(576,518)]; L_out=[(576,518)]+nroadL[iL+2:]+P('634,405 640,385')+t('c8642')[1:]
R=t('2a616',rev=True); iR=R.index((608,532)); 
R_out=R[:iR+1]; R_in=R[iR:R.index((784,767))+1]
postN=P('218,516 219,534 227,538 230,546 227,555 218,558 192,558 190,565 163,565')
postS=P('163,587 190,587 192,594 218,594 227,597 230,606 227,614 219,618 215,633')
south=[(215,633)]+t('c39a0',(227,645))  # to 470,753
behind=P('470,753 459,747 436,742 422,736 407,742 397,757 395,780 398,815 402,838')
cliffSW=t('8cf2f',(334,886),(404,837),True)[1:]; cliffSW=t('8cf2f')[:7]; cliffSW=P('333,886 358,886 371,882 380,880 388,876 398,858')
nat('west-gate',gN); nat('west-gate',L_in[:0] or [(218,516)]+L_in,'07722')
built('west-gate',postN); built('west-gate',postS)
built('west-gate',P('192,535 219,535')); built('west-gate',P('192,618 219,618')); nat('west-gate',P('215,633 192,652'))
nat('fishmonger-landing',south+behind[1:]+cliffSW[::-1],'c39a0')
nat('fishmonger-landing',R_in,'2a616')
sR=P('784,794 780,797 779,806 770,809 760,809 754,819 755,832 751,845 751,858 754,872')
nat('fishmonger-landing',sR)
quayW=P('475,872 448,872 448,903 445,909 441,914 435,918 429,921 422,922 360,922 360,934 355,934 355,986')
built('fishermens-guild',quayW,'a008a')
built('fishermens-guild',P('333,886 333,934 336,934 336,1039 355,1039 355,998'),'6e2f0')
built('fishermens-guild',[P('355,986 371,986'),P('355,998 371,998')])
built('fishermens-guild',[P('371,986 371,978 372,965 377,958 384,958 389,965 390,981'),P('390,1000 388,1035 384,1042 379,1047 372,1035 371,998')],'a5e9b')
hullG=P('396,981 396,965 400,958 405,954 415,951 427,954 432,958 436,965 436,1042 432,1055 428,1062 416,1072 404,1062 398,1048 396,1035 396,1000')
built('fishermens-guild',hullG,'eecb2')
built('fishermens-guild',[P('390,981 396,981'),P('390,1000 396,1000')])
room(412,[P('397,982 417,982 417,999 397,999')])
# warehouse 3
built('warehouse-3',P('407,753 455,753 455,837 407,837 407,753'),'aea34')
# orastery
ringO=P('730,872 730,909 728,929 723,948 716,963 704,983 691,998 683,1005 668,1016 659,1021 641,1029 621,1034 602,1035 582,1034 563,1029 544,1021 535,1016 521,1005 512,998 499,983 488,963 481,948 477,929 475,909 475,872')
poolL=P('494,909 525,909 532,922 539,941 545,950 552,959 560,966 570,972 580,976 592,978 592,1017 568,1011 548,1002 530,989 518,975 508,960 502,945 497,928 494,909')
poolR=[(1203-x,y) for x,y in poolL]
built('orastery',ringO,'09e54'); built('orastery',[poolL],'f1273'); built('orastery',[poolR])
built('orastery',P('475,872 548,872')); built('orastery',P('656,872 754,872'),'30260')
apse=P('559,818 574,817 578,805 588,795 602,792 615,795 625,805 629,817 644,818')
built('orastery',[P('559,831')+apse+P('644,831'),P('559,838 559,888'),P('644,838 644,888')],'f2d1f')
arc=P('548,858 548,903 551,922 556,935 564,946 575,955 588,960 602,962 615,960 628,955 639,946 647,935 653,922 656,903 656,858')
built('orastery',arc,'1d7fe')
built('orastery',[t('aa1b6')[:]+P('602,891 595,890')],'aa1b6')
built('orastery',[P('558,905 558,920 563,931 570,940 579,948 590,952 598,952'),P('605,952 613,952 624,948 633,940 640,931 645,920 645,905')],'3dbee','walls-hidden')
room(411,[P('562,831 562,821 641,821 641,831'),P('641,838 641,904 627,906 627,914 620,927 608,934 608,949 605,949'),P('598,949 596,949 596,934 584,927 577,914 576,906 562,904 562,838')])
terr=P('559,848')[:0]+P('548,849 559,849')+apse+P('644,849 656,849')+arc[::-1][1:-1]
terr=[(548,849),(559,849)]+apse+[(644,849),(656,849)]+[p for p in arc[::-1] if p[1]>858]
add('orastery','floor-L1','rm-f-floor_built',[terr+[terr[0]]])
add('fishermens-guild','floor-L1','rm-f-floor_built',[P('390,981 396,981 396,1000 390,1000 390,981')])
# consulate
house=P('671,703 681,713 680,732 695,746 705,739 712,731 722,721 734,708 734,690 680,635 662,635 657,640 651,641 650,647 638,657 632,660 624,675 638,690 654,686 665,697')
built('consulate',house,'383f3')
room(410,[P('671,703 681,713 681,729 695,742 731,706 731,691 719,679 690,651 656,686 665,697'),P('681,713 683,712'),P('689,706 717,679')])
# passages
pN=P('784,767 795,767 806,763 820,763 836,770 848,781 859,795 869,805 882,810 904,815'); pS=P('784,794 805,788 816,788 828,790 843,812 854,822 867,827 881,836')
thin('rock-passage-west',pN); thin('rock-passage-west',pS,'45181')
qN=P('1255,715 1255,704 1260,686 1275,670 1294,666 1310,664 1325,666 1336,663'); qS=P('1278,712 1282,696 1290,691 1318,690 1326,692')
thin('rock-passage-east',qN); thin('rock-passage-east',qS)
# middle
cN=P('1114,758 1114,730')+t('0a018')[:-2]; cN=cN[:cN.index((838,614))+1]+[(838,627)]
nat('mid-harbour',cN,'0a018')
rock=[(838,715)]+t('2a616')[:t('2a616').index((904,815))+1]; nat('mid-harbour',rock)
built('warehouses',P('838,627 889,627 889,715 838,715 838,627'),'5e019'); built('warehouses',P('896,627 946,627 946,715 896,715 896,627'),'a4152')
east1=P('881,836 882,840 879,845 879,858 883,870'); nat('mid-harbour',east1)
built('mid-harbour',[P('883,870 928,870 928,883 938,883 938,1165 957,1165 957,1161 1011,1161'),P('1024,1161 1030,1161 1030,1143 1024,1143')],'66030')
q1=t('11e99',(957,883),(1114,832)); q2=t('11e99',(1190,832),(1255,781))
built('mid-harbour',[(957,1015)]+q1+P('1114,778 1190,778')+q2,'11e99')
built('mid-harbour',P('1114,758 1190,758'),'b2575')
sc=t('0bdab')[:4]+P('1276,731 1278,712'); sc=[(1255,781)]+sc
nat('mid-harbour',sc,'0bdab')
nc=P('1190,758 1190,730')+t('66525')[:t('66525').index((1255,715))+1]; nat('mid-harbour',nc)
# ships
hull=P('1025,973 1060,973 1074,972 1087,965 1098,955 1083,943 1070,937 1050,935 1000,936 985,938 980,944 978,954 980,963 984,970 990,973 1008,973')
b1=P('1025,979 1061,979 1073,990 1061,998 1024,999'); b2=P('1011,999 1003,999 990,998 983,990 990,980 1008,979')
side=[P('1008,973 1008,979'),P('1025,973 1025,979')]
r413=P('1008,972 1008,952 1025,952 1025,972')
sh=lambda s,y:[(a,b+y) for a,b in s]; ro=lambda s:[(2035-a,2176-b) for a,b in s]
fl=[]
def ship(f,ids):
    built('ship-pier',f(hull),ids[0]); built('ship-pier',[f(b1),f(b2)],ids[1]); built('ship-pier',[f(x) for x in side])
    fl.extend([Polygon(f(hull)),Polygon(f(b1+b2)),Polygon(f(P('1008,970 1025,970 1025,982 1008,982')))])
ship(lambda s:s,('8f550','048ca')); ship(lambda s:sh(s,128),('f1cfb','227d7')); ship(ro,('b2084','5a0ee'))
room(413,[r413,sh(r413,128),ro(r413)])
built('ship-pier',[P('1011,999 1011,1015 957,1015'),P('1024,999 1024,1015 1030,1015 1030,1034 957,1034 957,1143 1011,1143 1011,1127'),P('1024,1127 1024,1143')],'546ea')
built('ship-pier',[P('1011,1161 1011,1177'),P('1024,1161 1024,1177')])
fl+=[box(950,1015,1030,1034),box(950,1143,1030,1161),box(1011,995,1024,1020),box(1011,1123,1024,1147),box(1011,1157,1024,1181)]
# ---- east
e=t('66525'); e1=e[e.index((1336,663)):e.index((1518,475))]+[(1518,477)]
nat('east-harbour',e1,'66525')
s2=P('1326,692 1337,699 1370,703')+t('88874')[:-3]+P('1428,798 1430,814 1434,811'); nat('east-harbour',s2,'88874')
f0=t('11e99',(1434,811),(1651,960))+[(1658,954)]; nat('east-harbour',f0)
wR=t('fcb3c'); k=wR.index((1699,624)); wr1=wR[wR.index((1680,477)):k]+[(1698,624)]; wr2=[(1698,624)]+wR[k+1:]
nat('woods-road',wr1,'fcb3c')
bR=t('ba298',rev=True); 
bk=bR.index((1678,670)); ck=bR.index((1703,649))
nat('woods-road',(bR[:bk]+P('1678,670 1698,653')),'ba298')
foot=P('1584,733 1598,731 1602,742 1604,754')+t('0bb7e',(1625,756),(1733,916),True)+P('1722,930 1709,933 1690,934 1680,939 1672,942')
nat('air-travel-agency',foot,'0bb7e')
built('air-travel-agency',[P('1672,942 1706,974'),P('1693,988 1658,954')],'6e4c0')
# mog plaza
built('mog-plaza',P('1518,477 1504,477 1504,446 1584,446 1584,434 1582,434 1582,372'),'7c176')
built('mog-plaza',P('1605,372 1605,434 1603,434 1603,446 1683,446 1683,477 1680,477'))
nat('mog-plaza',P('1525,446 1522,461 1518,477')); nat('mog-plaza',P('1670,446 1673,461 1680,477'))
built('mog-plaza',P('1518,477 1562,477 1568,466'),'7a5b6'); built('mog-plaza',P('1680,477 1625,477 1619,466'),'1c98a')
sem=P('1527,446 1527,454 1531,461 1536,465 1542,467 1549,465 1554,461 1558,454 1558,446')
built('mog-plaza',sem,'94405'); built('mog-plaza',[(x+102,y) for x,y in sem])
# agency
bld=[P('1587,842 1608,821 1611,812 1612,811'),P('1619,804 1628,802 1638,794 1684,840 1669,855'),P('1662,865 1640,886 1640,891 1637,898 1636,899'),P('1631,904 1621,907 1611,915 1565,872 1565,864 1579,850')]
built('air-travel-agency',bld,'2dd74')
built('air-travel-agency',P('1656,795 1691,830 1684,840'),'65f36')
room(408,[P('1613,814 1610,824 1605,832 1646,872 1662,861'),P('1667,856 1680,839 1638,800 1631,805 1619,808')])
room(409,[P('1581,852 1569,868 1611,909 1621,903 1629,901'),P('1634,896 1637,890 1636,883 1642,876 1601,836 1586,847')])
cab=P('1777,950 1804,976 1772,1007 1764,997 1758,1002 1750,995 1755,989 1746,980 1777,950'); room(416,[cab])
# ---- river
nat('blacktea-river',t('ea925',rev=True)+P('1124,636 1122,704 1114,730'),'ea925') ; nat('blacktea-river',t('67679',rev=True)+P('1182,636 1182,704 1190,730'),'67679')
nat('blacktea-river',P('1124,636 1139,633 1165,633 1182,636'),'761ca')
# ---- shores
c1=t('77cd5',(754,872))[0:]+P('914,1061 908,1039 895,1030 883,1010 880,985 879,966 866,955 866,934 858,909 867,891 883,870'); nat('shores',c1,'77cd5')
nat('shores',t('11e99',(1255,781),(1430,814)))
nat('shores',[(333,883)]+t('4c18b',rev=True)+drop(t('3ed30')[1:]+t('22568')[1:]+t('5ccaf')[1:],'282,927 154,1055 148,1051 159,1254')+P('330,1568 341,1576 341,1602 330,1613')+t('ad1dc')[:-3],'3ed30')
ne=[(1716,778) if p==(1728,781) else p for p in drop(t('9c429',rev=True),'1889,794 1893,788')]+t('1a15f')[1:]; ne=[p for p in ne if p[0]<1984]+[(1984,882)]
nat('shores',[(1598,731)]+ne,'9c429')
se=[(1984,1549)]+t('ad0cc',rev=True)[t('ad0cc',rev=True).index((1984,1549))+1:]+t('f0bc6',rev=True)[1:]+P('1707,1831 1706,1856')+t('78746',rev=True)
nat('shores',drop(se,'1900,1637 1894,1633'),'ad0cc')
for i in ('8fd25','d1238','38f47','89e15','9d735'): l=[(x+8*(i=='38f47'),y+3*(i=='38f47')) for x,y in t(i)]; nat('islets',l+l[:1],i)
for i in ('cc115','101b3','7145c','2b44e','00067','d5b58'): built('outer-docks',[t(i)+t(i)[:1]],i)
thin('outer-docks',P('370,1223 442,1295')); thin('outer-docks',P('370,1319 442,1391'))
nat('lighthouse',t('1f6b6')+t('1f6b6')[:1],'1f6b6')
la=drop(t('a02e9'),'1554,1864 1554,1882 1550,1905 1548,1857')
built('lighthouse',[(1552,1858),(1552,1905)]+la+[(1552,1858)],'a02e9'); built('lighthouse',[t('5f26b')+t('5f26b')[:1]],'5f26b')
# ---- floors
F1=[(163,565),(190,565),(192,558)]+gN+L_in+R_in+sR+ringO+quayW[1:-1]+P('355,1039 336,1039 336,934 333,934')+cliffSW+behind[::-1]+south[::-1]+P('192,652 192,594 190,587 163,587')
f1=Polygon(F1); print(f1.is_valid)
f1=f1.difference(Polygon(poolL)).difference(Polygon(poolR))
f1=unary_union([f1,box(350,986,375,998),Polygon(P('371,986 371,978 372,965 377,958 384,958 389,965 390,981 390,1000 388,1035 384,1042 379,1047 372,1035 371,998')),Polygon(hullG),box(386,981,398,1000)])
F2=east1+P('928,870 928,883 938,883 938,1165 957,1165')+q1+P('1114,778 1190,778')+q2+sc[1:]+nc[::-1]+cN+rock
f2=Polygon(F2); print(f2.is_valid); f2=unary_union([f2]+fl)
F3=e1+P('1504,477 1504,446 1584,446 1584,434 1582,434 1582,372 1605,372 1605,434 1603,434 1603,446 1683,446 1683,477')+wr1+(bR[:bk]+P('1678,670 1698,653'))[::1][::-1][::-1][-1:]+[]
F3=e1+P('1504,477 1504,446 1584,446 1584,434 1582,434 1582,372 1605,372 1605,434 1603,434 1603,446 1683,446 1683,477')+wr1+P('1698,653 1678,670')+t('ba298')[t('ba298').index((1678,670))+1:]+foot+P('1706,974 1693,988')+f0[::-1]+s2[::-1]
f3=Polygon(F3); print(f3.is_valid)
def fpoly(a,g,layer='floor-L0'):
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        add(a,layer,'rm-f-floor_built',[list(p.exterior.coords)]+[list(r.coords) for r in p.interiors])
fpoly('fishmonger-landing',f1); fpoly('mid-harbour',f2); fpoly('east-harbour',f3); fpoly('air-travel-agency',Polygon(cab))
nroad=L_out+R_out
fpoly('north-road',Polygon(nroad),'context')
fpoly('west-gate',Polygon(P('163,565 101,565 70,596 40,596 40,619 79,619 111,587 163,587')),'context')
fpoly('woods-road',Polygon(wr2+t('ba298')[:t('ba298').index((1703,649))]+[(1703,649),(1698,653)]),'context')
s=open('drawing.svg').read(); head=s[:s.index('<g id=')]
out=head+''.join(f'<g id="{i}" data-name="{html.escape(names[i])}">\n'+''.join(x+'\n' for x in sorted(G[i],key=lambda x:'floor_built' not in x))+'</g>\n' for i in G)+'</svg>\n'
open('out/drawing.svg','w').write(out)
