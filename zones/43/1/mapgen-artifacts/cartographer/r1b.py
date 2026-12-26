src=open('scratch/r1.py').read().split('# F001')[0]
exec(src)
for i in ('wall-t70c1e.1','wall-t4f154.1','ledge-t4f154.3'): s=s.replace(el(i)+'\n','')
rep('wall-16',('M1122,875','M1121,873'));rep('floor-26',('L1122,875','L1121,873'))
rep('wall-9',('M1132,871 L1128,881','M1126,879 L1128,881'))
rep('floor-4',('L1121,873 L1129,866 L1135,864 L1137,867 L1132,870 L1128,881','L1121,873 L1126,879 L1128,881'))
rep('floor-1',('L1128,881 L1132,870 L1137,867 L1135,864 L1129,866 L1121,873','L1128,881 L1126,879 L1121,873'))
rep('wall-t674ad.1',('M724,982','M723,979'))
open(p,'w').write(s)
import json
h=json.load(open('out/handoff.json'))
B=['decorator','reviewer']
h=[x for x in h if x['id'] not in('rock-faces',)]
h.append({'id':'rock-faces','for':B,'text':'Bare paper between two lines east and west of the plateau is the rock face, as on the game map: the inner line is the plateau, about 32 yalms, the outer one the foot of the rock in the valley. Nobody walks there. The dashed cave mouth at (930,934) opens at the foot and runs under the rock.','applies_to':{'box':[926,876,1140,1012]}})
for x in h:
    if x['id']=='river-banks': x['text']='Low banks between the river and the cliffs, west of the earth bridge and beside it. Nobody reaches the part west of (724,980), so its outer lines are at half opacity.'
json.dump(h,open('out/handoff.json','w'),indent=1)
r=lambda i,t,c:{'id':i,'reply':'fixed','text':t,'changed':c}
json.dump([
r('F001','The rim is open between the two bridge edges and ends on them, at (1161,826) and (1168,826). The east edge is 3 px longer so that it reaches the rim. At the plateau end I also took out three short lines that ran along or under the bridge, so that end is clear too.',['wall-t6f03d.1','wall-t6f03d.2','wall-16','wall-t4f154.5','floor-5','floor-26','wall-9','wall-t70c1e.1','wall-t4f154.1','ledge-t4f154.3']),
r('F002','wall-tcb75e.4, wall-tcb75e.3 and wall-14 share the point (1177,728), and the pillar rim starts on wall-15 at (1184,776). The whole width is open.',['wall-tcb75e.4','wall-tcb75e.3','wall-t6f03d.2','floor-1']),
r('F005','East: the foot of the rock is a line of its own, wall-t3478a.1, from (1128,881) to (1111,1009), with paper between it and wall-9. West: the valley edge is wall-t396db.4 and wall-t78109.1, the plateau edge is wall-8 and wall-t20e72.1, near x = 950. The valley floor and the plateau floor end on their own lines. The cave mouth is open at the valley edge, y 928 to 939, and its dashed sides run on under the rock.',['wall-9','wall-t3478a.1','wall-8','wall-t20e72.1','wall-t396db.2','wall-t396db.4','wall-t78109.1','floor-1','floor-4','floor-6','wall-1','wall-18','wall-19','wall-tdb603.1']),
r('F003','Both outer lines are split where they meet the earth bridge, at (723,979) and (725,1010). The river parts, wall-t004e8.2 and wall-t90857.3, have data-unreached="1".',['wall-t004e8.1','wall-t004e8.2','wall-t90857.1','wall-t90857.3','wall-t674ad.1']),
r('F006','One even line follows the water from (990,1050) to (1002,1106), at x = 994 to 995. Both hooks are gone.',['wall-t490b6.1']),
r('F007','The rim, now wall-t490b6.5, meets the river line at (1157,1120). West of there only the river line runs on.',['wall-t490b6.1','wall-t490b6.5','floor-1']),
],open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace('round r0','rounds r0 and r1').replace('There were no remarks and no findings.','''There were no remarks. Round r0 had no findings; round r1 had six, all fixed.

**Changed in r1**
- F001, F002: both rope bridges are open over their whole width at each end.
- F005: the rock faces east and west of the plateau stand between two lines, with paper between.
- F003: the outer lines of the river's west arm are at half opacity.
- F006, F007: the river's west line is even, and one line runs where two lay side by side.''').replace('- Where a cliff\'s top and foot lie close together, one line stands for both.','- Where a cliff\'s top and foot lie close together, one line stands for both, as round the rock pillar.')
open('out/report.md','w').write(t)
