s=open('scratch/labels.py').read()
import re
a=s.index("X={"); b=s.index("for k,(a,t,c)")
s=s[:a]+"""X={'z1p0':((1648,878),(1736,878),(1822,878)),'z1p2':((1424,1021),(1424,1114),(1424,1144)),
'z1p4':((1134,1122),(985,1232),(925,1258)),'z1p6':((973,963),(878,1036),(785,1032)),
'z1p8':((799,1228),(799,1284),(799,1314)),'z1pa':((814,744),(814,708),(859,676)),
'z1pc':((560,762),(560,652),(560,620)),'z1pe':((633,1170),(652,1226),(674,1257)),
'z1pi':((530,934),(530,974),(538,1036)),'z1pm':((922,757),(966,757),(1120,752))}
"""+s[b:]
s=s.replace("'map':[555,1055]","'map':[305,912]").replace("moved left, off the coast line, and wrapped","moved to the west of the island and wrapped: the coast line, the volcano and the exit label Navukgo Execution Chamber take the rest")
s=s.replace("[1316,738]","[1326,738]").replace("[785,1468]","[747,1464]").replace("gives this place and the line breaks","gives the line breaks and (785, 1468); moved 38 px left, clear of the south islet")
s=s.replace("d['labels']=list","""L['exit.zone_line:z1pe']['arrows']=[L['exit.zone_line:z1pe']['arrow'],{'angle':0,'gap':0,'length':38}]
L['exit.zone_line:z1pi']['note']+='; on the island, where three lines fit between the coast and the canyon only with a grid line through the last'
d['labels']=list""")
open('scratch/labels.py','w').write(s)
t=open('scratch/build.py').read()
t=t.replace("'330,920 420,870 500,800","'385,885 440,848 500,800").replace("380,900 470,895 530,905 590,885 610,820","400,872 470,880 530,882 590,870 610,820")
open('scratch/build.py','w').write(t)
