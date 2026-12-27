import re
s=open('scratch/draw.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("988,1205 984,1212 978,1209","988,1205 994,1207 986,1210 978,1209")
r("984,1212 992,1215 1002,1215","978,1209 985,1213 992,1215 1002,1215")
s=re.sub(r"w\('great-hall'.*\n",'',s)
new='''w('great-hall','ledge-431',"1040,982 1046,982 1054,988 1062,988 1067,991 1069,1006 1062,1014 1053,1018 1046,1015 1043,1010 1032,1010 1030,1002 1034,997 1035,988",True)
w('great-hall','ledge-432',"1040,1030 1047,1031 1058,1033 1065,1040 1065,1053 1059,1058 1059,1066 1050,1069 1040,1068 1034,1061 1030,1053 1037,1045 1036,1036",True)
w('great-hall','ledge-433',"990,1047 997,1043 1008,1043 1014,1050 1018,1059 1016,1065 1010,1068 1011,1077 1005,1083 998,1079 989,1077 983,1071 982,1063 990,1056",True)
w('great-hall','ledge-t39db3',"999,1092 1008,1092 1014,1098 1013,1106 1006,1110 998,1109 992,1104 993,1096",True)
w('great-hall','ledge-t4f631',"1127,1028 1136,1028 1142,1034 1141,1042 1134,1046 1126,1045 1120,1040 1121,1032",True)
'''
r("ctx={",new+"ctx={")
r('data-layer="context" d','data-layer="context" data-covered="yes" d')
r("# --- the three big pools","# --- the five pools with a drop")
open('scratch/draw.py','w').write(s)
import json
H=[
("gorge-pits",["decorator","reviewer"],"The two gorges are brown pits: lava lies 27 yalm under the ways and no floor is walked there on any map. The game map draws them as plain floor and leaves out the bridges and the drop. Lava stays ochre, so add no other colour.",[704,784,1216,1216]),
("gorge-ways",["decorator","reviewer"],"The rock bridges at x 864 and 1056 and the ledges along the gorge walls are 3 to 4 yalm wide in the data and drawn up to about 2 px wider on purpose, so that floor shows between the two lines. Unreachable rock shelves in the walls are left out.",[813,783,1112,832]),
("gorge-ramp",["decorator","reviewer"],"The slanting way through the south gorge is a ramp, from about 6 yalm at 880,1176 to about 25 yalm at 1000,1204. It has no steps: draw no stairs.",[873,1167,1043,1216]),
("lava-pools",["decorator","reviewer"],"The five closed ledges in the great hall are the shores of lava pools, 1.1 to 2.5 yalm down to the ground the data has over the lava. They are no pits, because the data lets people stand there. The rocks standing in them are not drawn: in the two round ones a small rock in the middle, in the three big ones a two-lobed rock. The decorator may add them.",[982,982,1142,1110]),
("small-pools",["decorator"],"Six smaller lava pools have no line from me, as the ground over them lies under 1 yalm lower than the floor: px 806,993; 1003,982; 1000,1003; 1109,1000; 1129,1003; 987,1374. Draw their edges if you show lava.",[780,970,1140,1385]),
("gates",["decorator","reviewer"],"A rock gate stands across each of the four passages in the zone's geometry, so all four ways on are marked as covered and look alike. The game map closes and rounds these ends.",[855,983,1408,1385])]
out=[dict(id=i,**{"for":f},text=t,applies_to={"box":b}) for i,f,t,b in H]
for n,b in enumerate([[1029,981,1070,1019],[1029,1029,1067,1070],[981,1042,1019,1084],[991,1091,1015,1111],[1119,1027,1143,1047]],1):
    out.append({"id":f"pool-{n}","for":["reviewer"],"text":"Lava pool: a drop on all sides, an island on purpose.","applies_to":{"box":b},"meant":True})
json.dump(out,open('out/handoff.json','w'),indent=1)
