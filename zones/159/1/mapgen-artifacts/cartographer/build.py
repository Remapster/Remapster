import re
W='rm-s-wall_built'; out={}; n=[0,0]
names={'nw-exit':'Stairs to the north-west exit','nw-crossing':'Crossing G-7','octagon-hall':'Eight-sided hall','h-corridor':'H corridor',
'mid-hall-i9':'Wide hall H-9','mid-hall-j8':'Wide hall J-8','j-crossing':'Crossing J-7','jn-exit':'Stairs to the I-6 exit','north-hall':'Wide hall J-6',
'k-corridor':'K corridor','ne-exit':'Stairs to the north-east exit','square-hall':'Square hall','row11-corridor':'Row 11 corridor','west-passage':'West passage','garden':'Garden'}
for k in names: out[k]=[]
def w(a,id,d,c=W,x=''):
    if id=='auto': n[0]+=1; id='wall-%d'%n[0]
    out[a].append(f'<path id="{id}" class="{c}" data-layer="walls"{x} d="{d}"/>')
def f(a,d,layer='floor-L0'):
    n[1]+=1; out[a].append(f'<path id="floor-{n[1]}" class="rm-f-floor_built" data-layer="{layer}" d="{d} Z"/>')
def R(x0,y0,x1,y1): return f'M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1}'
# floors
f('nw-exit','M755,690 L781,690 L781,755 L894,755 L901,757 L907,763 L909,770 L909,861 L883,861 L883,781 L755,781')
f('nw-crossing','M883,861 L909,861 L909,877 L915,883 L960,883 L960,909 L915,909 L909,915 L909,945 L883,945 L883,914 L878,907 L876,896 L878,885 L883,878')
f('octagon-hall','M755,922 L781,922 L781,978 L793,966 L871,966 L883,978 L883,945 L909,945 L909,984 L897,999 L909,1010 L909,1048 L869,1088 L795,1088 L755,1048 L755,1010 L767,999 L755,984')
f('h-corridor','M960,883 L1037,883 L1037,1126 L1011,1126 L1011,1069 L1004,1069 L1004,1043 L1011,1043 L1011,1005 L1004,1005 L1004,979 L1011,979 L1011,909 L960,909')
f('h-corridor','M1011,1178 L1037,1178 L1037,1395 L1011,1395 L1011,1325 L1004,1325 L1004,1299 L1011,1299 L1011,1261 L1004,1261 L1004,1235 L1011,1235')
f('mid-hall-i9','M998,1126 L1139,1126 L1139,1088 L1165,1088 L1165,1126 L1178,1126 L1178,1178 L998,1178')
f('mid-hall-j8','M1126,998 L1267,998 L1267,960 L1293,960 L1293,998 L1306,998 L1306,1050 L1165,1050 L1165,1088 L1139,1088 L1139,1050 L1126,1050')
f('j-crossing','M1267,794 L1293,794 L1293,878 L1299,885 L1302,896 L1299,907 L1293,914 L1293,960 L1267,960 L1267,915 L1261,909 L1203,909 L1203,883 L1261,883 L1267,877')
f('jn-exit','M1139,817 L1165,817 L1165,883 L1203,883 L1203,909 L1154,909 L1147,907 L1141,901 L1139,894')
f('north-hall',R(1254,742,1434,794))
f('k-corridor','M1395,435 L1421,435 L1421,467 L1466,467 L1466,557 L1421,557 L1421,595 L1428,595 L1428,621 L1421,621 L1421,659 L1428,659 L1428,685 L1421,685 L1421,742 L1395,742 L1395,531 L1440,531 L1440,493 L1395,493')
f('ne-exit','M1331,371 L1407,371 L1414,373 L1419,378 L1421,386 L1421,435 L1395,435 L1395,397 L1331,397')
f('square-hall','M717,1357 L755,1357 L755,1344 L781,1344 L781,1357 L819,1357 L819,1459 L717,1459 L717,1357 Z M743,1383 L743,1433 L794,1433 L794,1383')
f('row11-corridor','M819,1395 L851,1395 L851,1388 L877,1388 L877,1395 L915,1395 L915,1388 L941,1388 L941,1395 L1037,1395 L1037,1421 L819,1421')
f('west-passage',R(576,1395,717,1421))
E="M723,1299 L736,1299 L742,1305 L742,1216 L762,1216 L762,1203 L743,1203 A36,36 0 1 1 793,1203 L774,1203 L774,1216 L794,1216 L794,1305 L800,1299 L813,1299"
f('garden',E+' L813,1344 L723,1344')
# ways past the exits
f('nw-exit',R(755,650,781,690),'context'); f('jn-exit',R(1139,777,1165,817),'context')
f('ne-exit',R(1299,371,1331,397),'context'); f('west-passage',R(536,1395,576,1421),'context')
# walls
w('nw-exit','wall-t3c67b','M755,690 L755,781 L883,781 L883,861'); w('nw-exit','wall-t19298','M781,690 L781,755 L894,755 L901,757 L907,763 L909,770 L909,861')
w('nw-crossing','wall-tcd188','M883,861 L883,878 L878,885 L876,896 L878,907 L883,914 L883,945')
w('nw-crossing','wall-t23549','M909,861 L909,877 L915,883 L960,883'); w('nw-crossing','auto','M960,909 L915,909 L909,915 L909,945')
w('octagon-hall','wall-t4c9cd','M909,945 L909,984 L897,999 L909,1010 L909,1048 L869,1088 L795,1088 L755,1048 L755,1010 L767,999 L755,984 L755,922')
w('octagon-hall','auto','M781,922 L781,978 L793,966 L871,966 L883,978 L883,945')
w('h-corridor','wall-t99069','M960,883 L1037,883 L1037,1126')
w('h-corridor','wall-t713a9','M960,909 L1011,909 L1011,979 L1004,979'); w('h-corridor','auto','M1004,1005 L1011,1005 L1011,1043 L1004,1043')
w('h-corridor','auto','M1004,1069 L1011,1069 L1011,1126'); w('h-corridor','auto','M1011,1178 L1011,1235 L1004,1235')
w('h-corridor','auto','M1004,1261 L1011,1261 L1011,1299 L1004,1299'); w('h-corridor','auto','M1004,1325 L1011,1325 L1011,1395')
w('h-corridor','wall-tdb4a7','M1037,1178 L1037,1421')
w('mid-hall-i9','auto','M1037,1126 L1139,1126 L1139,1088'); w('mid-hall-i9','auto','M1165,1088 L1165,1126 L1178,1126 L1178,1178 L1037,1178'); w('mid-hall-i9','auto','M1011,1126 L998,1126 L998,1178 L1011,1178')
w('mid-hall-j8','auto','M1139,1088 L1139,1050 L1126,1050 L1126,998 L1267,998 L1267,960'); w('mid-hall-j8','auto','M1293,960 L1293,998 L1306,998 L1306,1050 L1165,1050 L1165,1088')
w('j-crossing','wall-t0e92e','M1293,794 L1293,878 L1299,885 L1302,896 L1299,907 L1293,914 L1293,960')
w('j-crossing','wall-t397f9','M1267,794 L1267,877 L1261,883 L1203,883'); w('j-crossing','wall-t71430','M1203,909 L1261,909 L1267,915 L1267,960')
w('j-crossing','auto','M1267,861 L1274,861'); w('j-crossing','auto','M1286,861 L1293,861')
w('jn-exit','wall-t5b9d4','M1165,817 L1165,883 L1203,883'); w('jn-exit','wall-tdad6a','M1139,817 L1139,894 L1141,901 L1147,907 L1154,909 L1203,909')
w('north-hall','wall-tdac38','M1267,794 L1254,794 L1254,742 L1395,742'); w('north-hall','auto','M1293,794 L1434,794 L1434,742 L1421,742')
w('k-corridor','auto','M1395,742 L1395,531 L1440,531 L1440,493 L1395,493 L1395,435')
w('k-corridor','wall-tbacf7','M1421,742 L1421,685 L1428,685'); w('k-corridor','auto','M1428,659 L1421,659 L1421,621 L1428,621')
w('k-corridor','auto','M1428,595 L1421,595 L1421,557 L1466,557 L1466,467 L1421,467 L1421,435')
w('ne-exit','wall-ta51ac','M1331,371 L1407,371 L1414,373 L1419,378 L1421,386 L1421,435'); w('ne-exit','wall-t37fba','M1331,397 L1395,397 L1395,435')
w('row11-corridor','auto','M819,1395 L851,1395 L851,1388'); w('row11-corridor','auto','M877,1388 L877,1395 L915,1395 L915,1388'); w('row11-corridor','auto','M941,1388 L941,1395 L1011,1395'); w('row11-corridor','auto','M1037,1421 L819,1421')
w('square-hall','auto','M819,1421 L819,1459 L717,1459 L717,1421'); w('square-hall','auto','M717,1395 L717,1357 L755,1357 L755,1344'); w('square-hall','auto','M781,1344 L781,1357 L819,1357 L819,1395')
w('square-hall','auto','M755,1350 L762,1350'); w('square-hall','auto','M774,1350 L781,1350')
w('square-hall','wall-t6abfe','M762,1433 L743,1433 L743,1383 L794,1383 L794,1433 L774,1433')
w('west-passage','wall-t16e39','M576,1395 L717,1395'); w('west-passage','wall-t23566','M576,1421 L717,1421'); w('west-passage','ledge-1','M662,1395 L662,1421')
w('garden','wall-tce515','M781,1344 L813,1344 L813,1299'); w('garden','wall-t6019d','M755,1344 L723,1344 L723,1299')
w('garden','wall-te419b','M813,1299 L819,1299 L819,1203 L826,1190 L826,1152 L819,1139 L806,1126 L794,1118 L742,1118 L730,1126 L717,1139 L710,1152 L710,1190 L717,1203 L717,1299 L723,1299')
w('garden','auto',E,'rm-s-water_edge')
# rooms
def room(k,nm,d):
    n[1]+=1; names['room-'+k]=nm; out['room-'+k]=[f'<path id="floor-{n[1]}" class="rm-s-room" data-layer="interiors" data-sub-area="{k}" d="{d}"/>']
def rw(k,y,yd,nm): room(k,nm,f'M1004,{yd-6} L1004,{y} L976,{y} L976,{y+32} L1004,{y+32} L1004,{yd+6}')
def re_(k,y,yd,nm): room(k,nm,f'M1428,{yd-6} L1428,{y} L1456,{y} L1456,{y+32} L1428,{y+32} L1428,{yd+6}')
def rn(k,x,xd,nm): room(k,nm,f'M{xd-6},1388 L{x},1388 L{x},1360 L{x+32},1360 L{x+32},1388 L{xd+6},1388')
rw('4ff',976,992,'Chamber H-8 north');rw('4fg',1040,1056,'Chamber H-8 south');rw('4fh',1232,1248,'Chamber H-10 north');rw('4fi',1296,1312,'Chamber H-10 south')
re_('4fd',592,608,'Chamber K-5 north');re_('4fe',656,672,'Chamber K-5 south')
rn('4fk',848,864,'Chamber G-11 west');rn('4fj',912,928,'Chamber G-11 east')
room('4fz','Chamber F-7','M762,922 L742,922 L742,870 L794,870 L794,922 L774,922')
room('4f3','Inner chamber F-11','M762,1433 L762,1424 L752,1424 L752,1392 L784,1392 L784,1424 L774,1424 L774,1433')
s=open('drawing.svg').read(); body=''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in out.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
