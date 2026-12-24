import json
s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("wall([(964,1468),(982,1468)],None,B)","""wall([(964,1468),(982,1468)],None,B)
for w in [((839,1062),(846,1077)),((982,825),(995,814)),((969,1228),(979,1239)),((1002,1478),(1011,1493)),((1042,1552),(1056,1561)),((858,1351),(869,1363))]: wall(list(w),None,B)""")
r("    u,v=m\n","    u,v=m\n    if k=='t57462': u,v=(998,1548),(1009,1533)\n    if k=='tabbe9': u,v=(1016,1535),(1031,1545)\n")
r("L('t4e061',(944,1120),","L('t4e061',(944,1084),(942,1096),(945,1111),")
r("(945,1540),(963,1552))","(945,1540),(963,1552),(971,1556),(976,1571))")
r("L('t92a6a',(1140,1108),","L('t92a6a',(1156,1104),(1147,1104),(1141,1108),")
i=s.index("R('tf4a20'"); s=s[:i]+"L('tf4a20',(1418,946),(1425,952),(1431,961),(1435,971))"+s[s.index("\n",i):]
i=s.index("R('tebb09'"); s=s[:i]+"R('tebb09',(1384,1291),(1379,1296),(1374,1306),(1363,1315),(1357,1328),(1346,1343),(1346,1351),(1350,1350),(1357,1342),(1366,1330),(1371,1318),(1383,1305),(1388,1293))"+s[s.index("\n",i):]
open('scratch/build.py','w').write(s)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='pale-ridges': x['text']="The white ridges, up to 20 yalms high. Wide parts are closed outlines, which count as islands because nobody walks through them. Where a ridge is too narrow for two sides, at (1361, 838) and (1427, 957), it is one line. The game map draws them much the same."
    if x['id']=='field-walls': x['text']="The short straight strokes along the road are low fieldstone walls people cannot walk over. The game map does not have them. Seven of them are not in the traced lines; I took them from the texture map, the drops and the list of unreached floor."
json.dump(h,open('out/handoff.json','w'),indent=1)
