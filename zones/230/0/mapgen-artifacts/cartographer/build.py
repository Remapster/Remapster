# Builds out/drawing.svg from shapes set by hand on the traced coordinates.
import re, sys
from collections import defaultdict
from shapely.geometry import LineString, Polygon, MultiLineString
from shapely.ops import linemerge
def P(s): return [tuple(int(v) for v in p.split(',')) for p in s.split()]
def mir(pts): return [(2304-x,y) for x,y in pts]
def bar(a,b,w=3): return LineString([a,b]).buffer(w,cap_style=2)
AREAS=[('manor',"Count Caffaule's Manor"),('west-street','West Street'),('pikemans-way',"Pikeman's Way"),('west-garden','West Garden'),
 ('watchdog-alley','Watchdog Alley'),('westgate','Westgate'),('victory-square','Victory Square'),
 ('stable-square','Stable Square'),('eastgate','Eastgate'),('squire-alley','Squire Alley'),('lion-square','Lion Square'),('residential-way','Way to the Residential Area')]
els=defaultdict(list)
# ---------- rooms: outline, openings (box between two points)
R={}
def room(n,pts,*gaps): R[n]=(P(pts),[(P(g)) for g in gaps])
room('326','554,1026 563,1017 588,1042 583,1047 583,1065 592,1074 557,1109 523,1075 526,1072 506,1052 540,1018 554,1030','548,1025 554,1030','554,1030 554,1026')
room('329','1395,714 1431,678 1440,687 1473,654 1490,672 1465,697 1475,707 1431,751','1455,727 1449,733','1467,715 1477,705')
room('330','672,1067 685,1067 685,1050 697,1050 697,1067 710,1067 710,1129 672,1129','687,1050 695,1050')
room('331','1356,872 1430,872 1430,886 1442,886 1442,912 1368,912 1368,899 1356,899','1442,902 1442,910')
room('332','1367,948 1429,948 1429,961 1441,961 1441,972 1429,972 1429,985 1367,985','1441,963 1441,970')
room('333','682,933 694,933 694,920 721,920 721,995 708,995 708,1007 682,1007','684,1007 692,1007')
room('335','172,749 262,749 262,769 270,769 270,780 262,780 262,800 172,800','270,770 270,779')
room('336','739,1067 747,1067 747,1055 763,1055 763,1067 771,1067 771,1121 739,1121','751,1055 759,1055')
room('337','551,725 593,767 577,783 567,773 545,796 539,790 531,798 520,787 528,779 523,774 545,751 535,741','523,790 529,796')
room('338','765,722 797,722 797,777 789,777 789,788 773,788 773,777 765,777','777,788 785,788')
room('339','1668,938 1722,938 1722,970 1668,970 1668,962 1656,962 1656,946 1668,946','1656,950 1656,958')
room('340','1668,843 1691,866 1653,904 1647,899 1639,907 1628,896 1635,888 1630,881','1631,899 1636,904')
room('341','441,854 495,854 495,862 507,862 507,878 495,878 495,886 441,886','507,866 507,874')
room('342','881,760 904,783 866,821 860,816 852,824 840,812 848,804 843,798','843,815 849,821')
room('343','887,861 942,861 942,893 887,893 887,885 876,885 876,869 887,869','876,873 876,881')
room('344','1646,1009 1668,1031 1678,1021 1694,1038 1652,1080 1636,1064 1646,1054 1624,1031 1629,1025 1621,1017 1632,1007 1640,1015','1624,1015 1630,1009')
roompoly={n:Polygon(p) for n,(p,g) in R.items()}
# ---------- floors
F=[]
def floor(area,pts,layer='floor-L0',cls='rm-f-floor_built',holes=()): 
    F.append((area,layer,cls,P(pts) if isinstance(pts,str) else pts,[P(h) if isinstance(h,str) else h for h in holes]))
MANOR='244,692 358,692 358,756 358,793 358,857 244,857 244,808 275,808 275,802 282,798 282,784 270,784 270,765 282,765 282,751 275,747 275,741 244,741'
floor('manor',MANOR)
floor('manor','248,696 353,696 353,751 332,751 320,764 291,764 291,765 282,765 282,751 278,747 278,726 248,726',cls='rm-f-floor_field')
floor('manor','248,853 353,853 353,798 332,798 320,785 291,785 291,784 282,784 282,798 278,802 278,823 248,823',cls='rm-f-floor_field')
SOUTHB='562,908 590,908 590,922 602,934 678,934 691,922 691,908 717,908 742,884 742,819 768,819 781,831 806,831 833,858 833,883 845,896 845,935 819,961 806,948 756,999 630,999 614,983 614,973 588,947 576,947 562,933'
WEST='358,756 499,756 562,819 562,897 590,897 590,870 602,858 678,858 691,870 691,884 704,884 717,870 717,819 698,819 692,812 692,788 698,781 819,781 883,845 883,947 844,986 972,1114 947,1190 819,1062 608,1062 500,954 500,845 487,832 487,819 474,806 461,806 448,793 358,793'
floor('west-street',WEST,holes=[SOUTHB])
floor('pikemans-way','448,793 474,793 500,819 500,845 487,832 487,819 474,806 461,806',cls='rm-f-floor_field')
floor('west-garden','602,858 678,858 691,870 691,922 678,934 602,934 602,884 590,884 590,870',cls='rm-f-floor_field')
floor('west-street','576,947 588,947 614,973 614,983',cls='rm-f-floor_field')
# passages through the houses, west
T1='562,821 577,821 586,830 586,848 599,861 593,867 576,851 576,832 562,832'
T2='692,795 671,795 660,806 660,858 671,858 671,844 717,844 717,833 671,833 671,805 692,805'
T3='742,833 750,833 757,840 757,889 737,909 730,909 724,903 733,893 736,896 747,885 747,844 742,844'
T4='653,953 678,953 678,999 653,999'
floor('west-garden',T1); floor('watchdog-alley',T2); floor('watchdog-alley',T3); floor('west-street',T4)
STAIR='535,989 502,1022 519,1039 540,1018 533,1010'  # Tanners' stair
floor('west-street','535,989 563,1017 554,1026 554,1030 541,1018 519,1039 502,1022')
SQ='819,1097 963,1242 880,1325 826,1270 835,1261 826,1252 817,1261 800,1244 809,1235 800,1226 791,1235 736,1180'
LAWN='819,1097 963,1242 914,1291 896,1273 896,1248 879,1231 835,1165 818,1165 784,1165 771,1146'
LAWN='819,1097 963,1242 912,1293 896,1277 896,1246 820,1165 783,1165 771,1146'
C1='795,1062 795,1074 799,1082 815,1082 859,1126 866,1119 818,1072 805,1072 805,1062'
C2='942,1196 948,1202 969,1202 969,1190 979,1190 979,1204 972,1212 944,1212 935,1203'
C1E='1572,1062 1572,1072 1485,1072 1438,1119 1445,1126 1489,1082 1574,1082 1583,1073 1583,1062'
WAY='800,1244 817,1261 798,1280 781,1263'
BEY='781,1263 798,1280 776,1299 748,1303 744,1271 766,1269'
BARW='871,1114 948,1190 930,1209 853,1131'
for area,f in (('westgate',lambda s:P(s)),('eastgate',lambda s:mir(P(s)))):
    floor(area,f(SQ)); floor(area,f(LAWN),cls='rm-f-floor_field'); floor(area,f(WAY)); floor(area,f(C2)); floor(area,f(BEY),layer='context')
    floor(area,f(BARW))
floor('westgate',C1); floor('eastgate',C1E)
# Victory Square and the market street, one floor
VS='1024,1088 1024,986 1050,960 1075,960 1101,934 1126,934 1126,928 1139,928 1139,912'
VSp=P(VS)+mir(P(VS))[::-1]
SOUTHLINE=[(1357,1190),(1305,1190),(1305,1203),(1292,1216),(1012,1216),(999,1203),(999,1190),(947,1190)]
floor('victory-square',VSp+[(1306,1114),(1332,1114)]+SOUTHLINE+[(972,1114),(998,1114)])
for f in (lambda s:P(s),lambda s:mir(P(s))):
    floor('victory-square',f('1062,1037 1126,1037 1126,1088 1101,1113 1037,1113 1018,1094 1024,1088 1036,1088 1062,1062'),cls='rm-f-floor_field')
    floor('stable-square',f('1015,1216 1015,1255 1020,1272 1029,1285 1056,1313 1070,1299 1042,1272 1037,1266 1033,1255 1033,1216'))
floor('victory-square',[(1139,866),(1165,866),(1165,912),(1139,912)],layer='context')
STAB=P('1076,1293 1228,1293 1253,1318 1253,1408 1241,1420 1063,1420 1051,1408 1051,1318')
floor('stable-square',STAB)
floor('stable-square','1178,1354 1253,1354 1253,1408 1241,1420 1190,1420 1190,1402 1167,1402 1167,1382 1161,1382 1161,1370',cls='rm-f-floor_field')
BLOCK='1497,896 1523,870 1549,870 1601,922 1601,986 1562,1025 1497,1025'
EAST='1409,755 1413,751 1424,759 1475,707 1466,698 1472,692 1523,743 1549,743 1562,730 1562,692 1594,660 1626,691 1640,677 1640,667 1651,656 1651,640 1613,602 1613,588 1655,549 1664,558 1681,576 1690,585 1675,602 1715,642 1715,664 1676,703 1664,704 1651,717 1683,749 1652,780 1613,780 1599,794 1599,819 1612,832 1612,871 1663,922 1663,985 1586,1062 1485,1062 1357,1190 1332,1114 1434,1012 1434,859 1474,819'
floor('lion-square',EAST,holes=[BLOCK])
floor('residential-way','1664,558 1681,576 1689,568 1672,550',layer='context')
# upper level
L1={}
def up(area,poly,edge,name): 
    floor(area,poly,layer='floor-L1'); L1[name]=Polygon(P(poly) if isinstance(poly,str) else poly)
    if edge: ledge.append((area,P(edge) if isinstance(edge,str) else edge))
ledge=[]
up('pikemans-way','508,765 500,774 501,791 528,818 545,819 551,826 551,871 562,871 562,819','508,765 500,774 501,791 528,818 545,819 551,826 551,871','nw')
up('pikemans-way','500,845 512,845 523,858 523,883 512,896 500,896','500,845 512,845 523,858 523,883 512,896 500,896','341')
up('west-garden','602,858 678,858 678,870 672,876 659,876 653,870 608,870 602,877 602,884 590,884 590,870','678,858 678,870 672,876 659,876 653,870 608,870 602,877 602,884 590,884','garden')
up('west-street','512,966 521,957 528,957 605,1034 605,1042 596,1050','512,966 521,957 528,957 605,1034 605,1042 596,1050','tanners')
up('west-street','535,989 563,1017 554,1030 524,1000',None,'landing')
up('west-street','666,999 666,1011 678,1022 717,1022 730,1011 760,1011 767,1004 784,1003 811,976 812,959 803,951 756,999','666,999 666,1011 678,1022 717,1022 730,1011 760,1011 767,1004 784,1003 811,976 812,959 803,951','333')
up('west-street','666,1062 666,1050 679,1038 704,1038 717,1050 730,1050 742,1038 768,1038 781,1050 781,1062','666,1062 666,1050 679,1038 704,1038 717,1050 730,1050 742,1038 768,1038 781,1050 781,1062','330')
up('watchdog-alley','755,781 755,794 768,805 794,805 806,794 814,794 824,804 825,821 843,839 860,840 870,851 859,864 859,890 870,902 883,902 883,845 819,781','755,781 755,794 768,805 794,805 806,794 814,794 824,804 825,821 843,839 860,840 870,851 859,864 859,890 870,902 883,902','ring')
up('watchdog-alley','717,833 742,833 742,844 717,844',None,'P35')
up('watchdog-alley','702,881 711,871 733,893 724,903',None,'P26')
up('westgate',BARW,None,'arcW'); up('eastgate',mir(P(BARW)),None,'arcE')
up('squire-alley','1434,864 1446,864 1458,877 1458,915 1446,928 1446,941 1458,954 1458,979 1446,992 1434,992','1434,864 1446,864 1458,877 1458,915 1446,928 1446,941 1458,954 1458,979 1446,992 1434,992','331')
up('squire-alley','1497,1011 1485,1011 1474,998 1474,973 1485,960 1485,954 1474,941 1474,915 1485,902 1497,902','1497,1011 1485,1011 1474,998 1474,973 1485,960 1485,954 1474,941 1474,915 1485,902 1497,902','block')
up('squire-alley','1600,845 1600,870 1611,887 1612,904 1630,922 1647,923 1651,928 1640,941 1640,966 1651,979 1646,986 1629,987 1601,1014 1600,1031 1609,1039 1663,985 1663,922 1612,871 1612,845','1600,845 1600,870 1611,887 1612,904 1630,922 1647,923 1651,928 1640,941 1640,966 1651,979 1646,986 1629,987 1601,1014 1600,1031 1609,1039','east')
up('lion-square','1424,758 1434,768 1449,753 1460,753 1470,743 1470,731 1484,717 1475,708','1424,758 1434,768 1449,753 1460,753 1470,743 1470,731 1484,717 1475,708','tavern')
# ---------- walls: (area, line, openings)
W=[];H=[]
def wall(area,pts,*gaps): W.append((area,P(pts) if isinstance(pts,str) else pts,[bar(*(P(g) if isinstance(g,str) else g)) for g in gaps]))
def hid(area,pts): H.append((area,P(pts) if isinstance(pts,str) else pts))
wall('manor','270,769 270,765 291,765'); wall('manor','270,780 270,784 291,784')
wall('manor','282,765 282,751 275,747 275,741 244,741 244,692 358,692 358,756 499,756 562,819 562,897 590,897 590,870 602,858 678,858 691,870 691,884 704,884 717,870 717,819 698,819 692,812 692,788 698,781 819,781 883,845 883,947 844,986 972,1114 998,1114 1024,1088 1024,986 1050,960 1075,960 1101,934 1126,934 1126,928 1139,928 1139,912',
 '562,821 562,832','599,861 593,867','660,858 671,858','714,874 705,883','717,833 717,844','692,795 692,805')
wall('manor','282,784 282,798 275,802 275,808 244,808 244,857 358,857 358,793 448,793 461,806 474,806 487,819 487,832 500,845 500,954 608,1062 819,1062 947,1190 999,1190 999,1203 1012,1216 1292,1216 1305,1203 1305,1190 1357,1190 1485,1062 1586,1062 1663,985 1663,922 1612,871 1612,832 1599,819 1599,794 1613,780 1652,780 1683,749 1651,717 1664,704 1676,703 1715,664 1715,642 1675,602 1690,585 1681,576',
 '871,1114 947,1190','1433,1114 1357,1190','547,1001 563,1017','795,1062 805,1062','969,1190 979,1190','1015,1216 1033,1216','1271,1216 1289,1216','1325,1190 1335,1190','1572,1062 1583,1062')
wall('lion-square','1664,558 1655,549 1613,588 1613,602 1651,640 1651,656 1640,667 1640,677 1626,691 1594,660 1562,692 1562,730 1549,743 1523,743 1472,692 1466,698 1475,707')
wall('lion-square','1424,759 1413,751 1409,755 1474,819 1434,859 1434,1012 1332,1114 1306,1114 1280,1088 1280,986 1254,960 1229,960 1203,934 1178,934 1178,928 1165,928 1165,912')
wall('west-street',P(SOUTHB)+[P(SOUTHB)[0]],'724,903 733,893','742,833 742,844','653,999 682,999')
wall('lion-square',P(BLOCK)+[P(BLOCK)[0]])
wall('west-garden','562,821 577,821 586,830 586,848 599,861'); wall('west-garden','562,832 576,832 576,851 593,867')
wall('watchdog-alley','692,795 671,795 660,806 660,858'); wall('watchdog-alley','692,805 671,805 671,833 717,833'); wall('watchdog-alley','717,844 671,844 671,858'); wall('watchdog-alley','742,833 750,833 757,840 757,889 737,909 730,909 724,903'); wall('watchdog-alley','733,893 736,896 747,885 747,844 742,844')
ledge+=[('watchdog-alley',P('717,833 742,833')),('watchdog-alley',P('717,844 742,844')),('watchdog-alley',P('724,903 702,881 711,871 733,893'))]
wall('west-street','653,999 653,953 678,953 678,999 682,999'); wall('west-street','666,965 666,999')
wall('west-street','535,989 502,1022 519,1039 540,1018'); wall('west-street','520,1022 533,1009 540,1018')
wall('westgate','795,1062 795,1074 799,1082 815,1082 859,1126 853,1131'); wall('westgate','805,1062 805,1072 818,1072 866,1119 871,1114')
wall('eastgate','1572,1062 1572,1072 1485,1072 1438,1119 1433,1114'); wall('eastgate','1583,1062 1583,1073 1574,1082 1489,1082 1445,1126 1451,1131')
C2a='948,1190 942,1196 948,1202 969,1202 969,1190'; C2b='979,1190 979,1204 972,1212 944,1212 935,1203 930,1209'
BUT2='930,1209 963,1242 880,1325 826,1270 835,1261 826,1252 817,1261 798,1280'
for area,f in (('westgate',lambda s:P(s)),('eastgate',lambda s:mir(P(s)))):
    wall(area,f(C2a)); wall(area,f(C2b)); wall(area,f(BUT2)); wall(area,f('853,1131 819,1097 736,1180 791,1235 800,1226 809,1235 800,1244 781,1263'))
    for a,b in (('874,1117','856,1135'),('886,1129','868,1147'),('899,1142','881,1160'),('911,1154','893,1172'),('925,1168','907,1186'),('937,1180','919,1198')): hid(area,f(a)+f(b))
for h in ('1015,1216 1015,1255 1020,1272 1029,1285 1056,1313 1051,1318 1051,1408 1063,1420','1033,1216 1033,1255 1037,1266 1042,1272 1070,1299 1076,1293'):
    wall('stable-square',P(h)+mir(P(h))[::-1])
hid('west-garden','562,821 562,832'); hid('west-garden','599,861 593,867'); hid('west-garden','660,858 671,858')
hid('watchdog-alley','714,874 705,883'); hid('watchdog-alley','724,903 733,893'); hid('watchdog-alley','717,833 717,844'); hid('watchdog-alley','742,833 742,844')
hid('west-street','666,999 678,999')
for ar,f in (('westgate',lambda s:P(s)),('eastgate',lambda s:mir(P(s)))): ledge.append((ar,f('871,1114 947,1190'))); ledge.append((ar,f('853,1131 930,1209')))
for f in (lambda s:P(s),lambda s:mir(P(s))): ledge.append(('victory-square',f('1075,960 1126,960 1126,990'))); ledge.append(('victory-square',f('1126,1026 1126,1060')))
ledge.append(('victory-square',P('1075,1196 1102,1196 1102,1187 1114,1187 1139,1174 1165,1174 1190,1187 1202,1187 1202,1196 1229,1196')))
exec(open('scratch/extra.py').read())
BAL='969,1190 969,1183 971,1181 977,1181 979,1183 979,1190'
LATE=[('westgate',P(BAL)),('eastgate',mir(P(BAL)))]
# ---------- write
traced=[]
for l in open('walls.svg'):
    m=re.search(r'id="wall-t(\w+)"',l); d=re.search(r' d="([^"]*)',l)
    if m:
        for i,s in enumerate(d[1].replace('Z','').split('M')[1:]): 
            p=P(s.replace('L',' ')); traced.append((m[1],LineString(p)))
used=set(); n=[0]
def ident(line,kind):
    best=None
    for t,g in traced:
        if t in used: continue
        o=g.intersection(line.buffer(3.5)).length
        if o>max(8,.4*g.length) and (best is None or o>best[0]): best=(o,t)
    if best: used.add(best[1]); return f'{kind}-t{best[1]}'
    n[0]+=1; return f'{kind}-{n[0]}'
def d(c,z=False):
    c=[(round(x),round(y)) for x,y in c]; o=[c[0]]
    for p in c[1:]:
        if p!=o[-1]: o.append(p)
    if z and o[0]==o[-1]: o=o[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in o)+(' Z' if z else '')
nf=0
for area,layer,cls,pts,holes in F:
    nf+=1; dd=' '.join([d(pts,True)]+[d(h,True) for h in holes])
    fr=' fill-rule="evenodd"' if holes else ''
    els[area].append(f'<path id="floor-{nf}" class="{cls}" data-layer="{layer}"{fr} d="{dd}"/>')
def parts(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': return [g]
    m=linemerge([x for x in g.geoms if x.geom_type=='LineString']); return [m] if m.geom_type=='LineString' else list(m.geoms)
A=[]
for area,pts,gaps in W:
    g=LineString(pts)
    for x in gaps: g=g.difference(x)
    if area!='manor' or len(pts)>4 or 1:
        for rn,rp in roompoly.items():
            if rn not in('335','326','329'): g=g.difference(rp.buffer(-.4))
    for q in parts(g):
        if q.length>1.5: A.append((area,q,'wall'))
for area,pts in ledge: A.append((area,LineString(pts),'ledge'))
from shapely.ops import unary_union
own=defaultdict(list)
for area,layer,cls,pts,holes in F:
    if layer=='floor-L0' and cls.endswith('built'): own[area].append(Polygon(pts,holes).buffer(0))
own={a:unary_union(v).boundary.buffer(1.5) for a,v in own.items()}
A=[((max(own,key=lambda k:own[k].intersection(q).length) if area=='manor' else area),q,k) for area,q,k in A]
A.sort(key=lambda a:-a[1].length)
for area,q,k in A:
    els[area].append(f'<path id="{ident(q,k)}" class="rm-s-wall_built" data-layer="walls" d="{d(q.coords,q.is_ring)}"/>')
for area,pts in H:
    n[0]+=1; els[area].append(f'<path id="wall-{n[0]}" class="rm-s-wall_built" data-layer="walls-hidden" d="{d(pts)}"/>')
for r,(pts,gaps) in R.items():
    g=LineString(pts+[pts[0]])
    for a in gaps: g=g.difference(bar(*a))
    dd=' '.join(d(q.coords) for q in parts(g)); nf+=1
    els['room-'+r].append(f'<path id="floor-{nf}" class="rm-s-room" data-layer="interiors" data-sub-area="{r}" d="{dd}"/>')
for a,p in LATE:
    nf+=1; els[a].append(f'<path id="floor-{nf}" class="rm-f-floor_built" data-layer="floor-L1" d="{d(p,True)}"/>')
    n[0]+=1; els[a].append(f'<path id="ledge-{n[0]}" class="rm-s-wall_built" data-layer="walls" d="{d(p)}"/>')
    n[0]+=1; els[a].append(f'<path id="wall-{n[0]}" class="rm-s-wall_built" data-layer="walls-hidden" d="{d([p[0],p[-1]])}"/>')
src=open('scratch/r0.svg').read(); head=src[:src.index('<g ')]
names={r:(f'Room {r}' if r!='326' else "Tanners' Guild") for r in R}
out=head
for a,nm in AREAS: out+=f'<g id="{a}" data-name="{nm}">\n'+'\n'.join(els[a])+'\n</g>\n'
for r in R: out+=f'<g id="room-{r}" data-name="{names[r]}">\n'+'\n'.join(els['room-'+r])+'\n</g>\n'
open('out/drawing.svg','w').write(out+'</svg>\n')
print(len(A),'walls',nf,'floors')
