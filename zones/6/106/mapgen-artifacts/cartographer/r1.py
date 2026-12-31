import re,json
s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("('auto-w0','ice-chamber',P('1067,602 1064,612 1066,626 1067,656","('wall-951','ice-chamber',P('1067,602 1064,612 1066,626')),\n('auto-w0','ice-chamber',P('1066,626 1067,656")
r("878,1512 878,1531 873,1550 868,1570 869,1600 873,1624 873,1640'))]","878,1512 878,1531')),\n('wall-td6fc9','cave',P('878,1531 878,1553 887,1571 894,1588 889,1604 882,1612 873,1620 873,1640'))]")
r("1286,848 1293,868 1293,895 1295,918","1286,848 1277,866 1272,883 1278,901 1295,918")
r("1295,1042 1316,1060 1316,1077 1309,1094","1295,1042 1295,1059 1297,1077 1309,1094")
r("('auto-e1','cave',P('1313,1200 1311,1218 1299,1236 1296,1252 1295,1270')),\n","")
r("P('1295,1270 1295,1306","P('1313,1200 1295,1218 1278,1235 1278,1253 1295,1270 1295,1306")
r("1171,1499 1150,1504 1102,1499","1171,1499 1153,1485 1136,1478 1120,1483 1102,1499")
s=s.replace("L=[('ledge-td6fc9','cave',P('873,1550 887,1571 894,1588 886,1608')),\n","L=[")
s=re.sub(r"\('auto-l[2345]'.*\n","",s)
r('data-layer="walls" d="{D(q)}"/>',"data-layer=\"walls\"{U1 if i=='wall-951' else ''} d=\"{D(q)}\"/>")
s="U1=' data-unreached=\"1\"'\n"+s
open('scratch/build1.py','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='shelf-ledges':
        e['text']="Two lines inside the floor are ledges: ledge-931, a rock shelf about 1.5 yalm high at (965,1515), and ledge-936, an ice step about 2 yalm high at (1155,600). Each runs out where its shelf slopes down to the floor, so one end is open on purpose. No stairs, and no red arrow needed."
        e['applies_to']={"box":[950,560,1165,1550]}
    if e['id']=='ice-shelves-left-out': e['id']='shelves-left-out'; e['text']="Left out, as nobody gets onto them: the pale ice shelves north and south of the crevasse, and the rock blocks along the cave wall at (1240,710), (1210,785), (1285,883), (1305,1065), (1245,1135), (1290,1245), (1136,1492) and (880,1585). The cave wall runs along their foot. The floor data has ground on them and joins some to the floor, across faces too steep to climb."; e['applies_to']={"box":[865,430,1320,1625]}
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"The cave wall now runs along the foot of all five blocks. The ground behind them is out of floor-1 and the wall pieces behind them are gone. I measured each again. At the east end of the block of ledge-932 the ground falls gently along the wall, from about -1.9 to -3.8 yalm between x 1159 and 1195 at y 1499, but the bank up to it from the floor is about 55 degrees, over the 45 people can climb, so it is closed too. The lines are now part of the wall pieces named here; ledge-931 and ledge-936 are unchanged.","changed":["floor-1","wall-t5253f","wall-t0aa1c","wall-tb4b85","wall-td6fc9","wall-913","wall-921","ledge-932","ledge-933","ledge-934","ledge-935","ledge-td6fc9"]},
{"id":"F002","reply":"fixed","text":"The line runs on along the foot of the block through (882,1612) to (873,1620). With F001 it is the cave wall itself there, wall-td6fc9, and goes on to the south mouth without a gap.","changed":["ledge-td6fc9","wall-td6fc9","wall-913"]},
{"id":"F003","reply":"fixed","text":"wall-910 is split at (1066,626). The northern piece is wall-951, with data-unreached=\"1\"; the southern piece keeps the id and full strength. The rim of the crevasse is unchanged.","changed":["wall-910","wall-951"]}],open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace("(6/106), round r0\n\nNo remarks and no findings to answer. There","(6/106), round r1\n\n## This round\n- F001, fixed: the cave wall runs along the foot of the five rock blocks, and the ground behind them is no longer floor.\n- F002, fixed: the line at the block near the south mouth reaches the wall.\n- F003, fixed: the wall beside the ice nobody reaches is pale, split at (1066,626).\n- No remarks from the editors.\n\nThere")
t=t.replace("- Ledges at six rock shelves and one ice step (1.3 to 2.5 yalm).","- Ledges at one rock shelf, (965,1515), and one ice step, (1155,600).")
t=t.replace("and two high rock shelves at (1240,710) and (1210,785).","and eight rock blocks along the cave wall that nobody gets onto.")
t=t.replace("- Where a ledge now stands in front of a shelf, the wall runs behind it.\n","")
t=t.replace("still names two gaps and a loose end: ledge ends left open on purpose, where the shelf or step runs out.","CHECKLINE")
open('out/report.md','w').write(t)
