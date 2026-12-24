import re
p='out/decor.svg'; s=open(p).read()
G={}
def el(area,x): G.setdefault(area,[]).append(x)
def path(area,id,layer,cls,d): el(area,f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"/>')
def gold(area,id,d,line=None):
    if line: 
        path(area,id,'landmarks','rm-f-building',d); path(area,id+'-line','landmarks','rm-s-building',line)
    else: path(area,id,'landmarks','rm-f-building rm-s-building',d)
def stair(area,id,d): path(area,id,'stairs','rm-s-stair',d)
# Ore Street
nl="M1504,705 L1238,705 L1230,697 L1194,697 L1151,651 L976,651 L976,700 L1102,700 L1108,712 L1118,724 L1126,742 L1127,778 L1131,788 L1140,794 L1386,794 L1391,782 L1403,775 L1504,775"
gold('ore-street','row-north',nl+' Z',nl)
gold('ore-street','block-armour',"M976,769 L1041,769 L1052,777 L1060,788 L1062,800 L1062,893 L976,893 Z")
gold('ore-street','block-cellar',"M1126,858 L1155,858 L1162,862 L1165,870 L1165,882 L1190,882 L1196,874 L1196,893 L1126,893 Z")
sl="M1504,990 L1355,990 L1355,1031 L1252,1031 L1240,1024 L1235,1012 L1235,980 L1265,980 L1273,972 L1273,918 L1280,918 L1280,947 L1370,947 L1370,921 L1338,921 L1331,912 L1331,866 L1338,858 L1386,858 L1386,896 L1391,905 L1400,912 L1504,912"
gold('ore-street','row-south',sl+' Z',sl)
gold('ore-street','block-square',"M1196,873 L1198,871 L1229,871 L1229,864 L1236,858 L1236,878 L1243,884 L1268,884 L1273,890 L1273,972 L1265,980 L1235,980 L1228,979 L1222,970 L1222,953 L1201,953 L1196,947 Z")
gl="M1504,775 L1403,775 L1391,782 L1386,794 L1386,896 L1391,905 L1400,912 L1504,912"
gold('ore-street','guild',gl+' Z',gl)
for i,y in (('north',719),('south',752)):
    el('ore-street',f'<circle id="ramp-tower-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="971" cy="{y}" r="7"/>')
# auction house
gold('auction-house','auction-roof',"M1018,924 L1046,927 L1130,927 L1158,924 L1166,931 L1172,944 L1177,960 L1177,985 L1174,1002 L1166,1010 L1150,1010 L1132,1019 L1112,1024 L1088,1026 L1064,1024 L1044,1019 L1026,1010 L1010,1010 L1002,1002 L999,985 L999,960 L1004,944 L1010,931 Z")
path('auction-house','auction-ridge-w','landmarks','rm-s-building',"M1046,927 L1026,1010")
path('auction-house','auction-ridge-e','landmarks','rm-s-building',"M1130,927 L1150,1010")
for k in range(4):
    t=k/3; r=round
    stair('auction-house',f'stair-auction-w{k+1}',f"M{r(1019-5*t)},{r(1038+15*t)} L{r(1046-4*t)},{r(1050+11*t)}")
    stair('auction-house',f'stair-auction-m{k+1}',f"M1074,{1050+[0,5,9,14][k]} L1102,{1050+[0,5,9,14][k]}")
    stair('auction-house',f'stair-auction-e{k+1}',f"M{r(1130+4*t)},{r(1050+11*t)} L{r(1157+5*t)},{r(1038+15*t)}")
# south gate
for k in range(4):
    y=1155+4*k; x=1110-4*k; q=18-4*k+ (0)
    q=max(q,6)
    stair('south-gate',f'stair-gate-{k+1}',f"M973,{y} L{x-q},{y} Q{x},{y} {x},{y+q} L{x},{1248 if x<1101 else 1229}")
for i,x in (('w',1004),('e',1070)):
    gold('south-gate',f'gate-tower-{i}',f"M{x-5},1238 L{x+5},1238 L{x+12},1245 L{x+12},1255 L{x+5},1262 L{x-5},1262 L{x-12},1255 L{x-12},1245 Z")
# mog court
for i,y in enumerate((1035,1039,1043,1081,1085,1089)): stair('mog-court',f'stair-mog-{i+1}',f"M1362,{y} L1390,{y}")
for i,x in enumerate((1357,1361)): stair('mog-court',f'stair-mog-door-{i+1}',f"M{x},1043 L{x},1081")
# depot
dn="M755,1011 L755,908 L758,898 L764,890 L774,885 L781,883 L842,883 L842,904 L862,905 L874,910 L881,919 L883,932 L883,1011"
ds="M883,1037 L883,1062 L897,1062 L897,1102 L860,1102 L854,1108 L854,1130 L782,1130 L782,1093 L755,1093 L755,1037"
path('depot','depot-roof','landmarks','rm-f-building',dn+' '+'L'+ds[1:]+' Z')
path('depot','depot-line-n','landmarks','rm-s-building',dn); path('depot','depot-line-s','landmarks','rm-s-building',ds)
path('depot','depot-line-w','landmarks','rm-s-building',"M782,1130 L782,1140")
for i,y in (('n',1011),('s',1037)): path('depot',f'depot-way-{i}','landmarks','rm-s-trail',f"M755,{y} L883,{y}")
gold('depot','depot-annex-e',"M860,1102 L883,1102 L883,1126 L862,1128 L854,1122 L854,1108 Z")
gold('depot','depot-annex-s',"M795,1130 L858,1130 L865,1136 L865,1144 L859,1150 L795,1150 L788,1144 L788,1136 Z")
gold('depot','block-north',"M808,666 L846,666 L854,672 L858,682 L858,750 L853,760 L844,766 L808,766 L799,760 L794,750 L794,690 L796,682 L800,672 Z")
# timber decks
for i,x in enumerate((937,942,947)): stair('town',f'stair-deck-e{i+1}',f"M{x},790 L{x},802")
for i,x in enumerate((569,573,577)): stair('zeruhn-yard',f'stair-deck-w{i+1}',f"M{x},820 L{x},832")
for i,y in enumerate((1050,1054,1058)): stair('zeruhn-yard',f'stair-deck-s{i+1}',f"M687,{y} L699,{y}")
# yard
gold('zeruhn-yard','shed',"M694,795 L738,794 L738,817 L722,834 L694,834 Z")
gold('zeruhn-yard','mound-north',"M566,974 L614,974 L614,933 L634,914 L648,914 L650,928 L666,946 L666,1012 L645,1037 L595,1039 L586,1031 L577,1018 L579,1002 L572,988 Z")
gold('zeruhn-yard','mound-south',"M595,1039 L645,1037 L645,1086 L636,1085 L622,1080 L604,1077 L595,1060 Z")
gold('stables','stable-roof',"M1158,1192 L1169,1175 L1178,1162 L1192,1153 L1216,1149 L1240,1153 L1259,1163 L1259,1170 L1266,1178 L1274,1178 L1274,1229 L1157,1229 Z")
gold('stables','stable-tower',"M1266,1150 L1279,1150 L1287,1158 L1287,1170 L1279,1178 L1266,1178 L1259,1170 L1259,1158 Z")
for a in re.findall(r'<g id="([^"]+)"',s):
    body='\n'.join(G.get(a,[])); 
    s=re.sub(r'(<g id="%s"[^>]*>\n).*?(</g>)'%a,lambda m:m[1]+(body+'\n' if body else '')+m[2],s,flags=re.S)
open(p,'w').write(s)
