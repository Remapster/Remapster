import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='crevasses':
        e['text']="The long brown shapes between x 548 and x 703 are deep cracks, drawn as pits (W-12); the game map leaves them out. Most are only 2 to 8 px wide in the data and are drawn about 12 px wide, so the snow beside them is a few px narrower than it is. People walk between them; the way to the castle passes at (560, 944), 10 px between the two pits' lines. The pits at the field's edge end where the rock begins. No arrow belongs at any of them."
        e['applies_to']={"box":[545,845,706,1075]}
    if e['id']=='outer-cliffs':
        e['text']+=" They are pale on purpose (data-unreached, W-06), except the inner lines of the mesas and the height at (745, 1045) beside the field, which stay dark."
    if e['id']=='cliffs-over-tunnels':
        e['text']="Cliff lines on the land above cross or run along a covered way at (1138, 694), (1320, 785), (1135, 1257) and from (1332, 946) to (1329, 978). The cliff lies over the tunnel and does not block it. The reach check reports the parts behind them as islands for this reason."
for i,(b,t) in enumerate([([1318,717,1335,789],'wall-31'),([1130,652,1143,697],'wall-23'),([1320,940,1334,981],'wall-33'),([1129,1255,1140,1268],'wall-35')]):
    h.append({"id":f"tunnel-end-{i+1}","for":["reviewer"],"meant":True,"text":f"The covered way goes on under the cliff {t}, which lies on the land above it.","applies_to":{"box":b}})
json.dump(h,open('out/handoff.json','w'),indent=2)
pits=["wall-43","wall-44","wall-45","wall-46","wall-47","wall-48","wall-49","wall-50"]
old=["wall-t1f216","wall-ta51dd","wall-tbc40b","wall-t1282b","wall-tefd66","wall-tb2e1a","wall-t9b6af"]
edge=["wall-t7ee2f","wall-t647e0","wall-t88482","wall-t30145","wall-td00fe","wall-t8bbeb","wall-tb30b7","wall-t7e1b3","wall-t1d323","wall-t8da94","wall-51","wall-52","floor-1"]
far=[f"wall-{n}" for n in [*range(22,29),31,32,33,*range(35,43)]]+["wall-t5adc2"]
r=[
{"id":"F009","reply":"fixed","text":"All the lines you name are pale now (data-unreached=\"1\"), their shapes unchanged but for the join of F008; wall-34 is now part of wall-33. The field's edge keeps its full strength where wall-26, wall-27, wall-31 and wall-t5adc2 meet it, and so do the mesas with their inner lines.","changed":far},
{"id":"F010","reply":"fixed","text":"The seven closed cracks are pits, and the seven at the field's edge are closed as pits of their own (wall-43 to wall-49). They end where the rock begins. The narrow ones are widened to about 12 px, with pointed ends where ways pass. The way at (560, 944) has 10 px between the two lines. I also made the crack at (693, 1058) a pit, wall-50: you did not name it, but mg view shows the same dark chasm there. The field's edge now ends on the pits, and small hooks in it that followed gaps in the data are gone.","changed":pits+old+edge},
{"id":"F007","reply":"fixed","text":"The line and the floor's edge go from (674, 871) round the tip at (681, 883) to the pit at (688, 878). The crack at (695, 890), widened for F010, begins there, so the line ends on it and not at (689, 873).","changed":["wall-t7e1b3","floor-1"]},
{"id":"F008","reply":"fixed","text":"The cliff is one line now: from wall-33's west end by (1328, 950), (1325, 962) and (1327, 970) to (1329, 978), and on along the old wall-34 to (1344, 983), so F004 stays fixed. I joined the pieces into wall-33 because two pale lines get darker where they overlap. It is pale, as W-06 wants.","changed":["wall-33","wall-34"]}]
json.dump(r,open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer's report, Xarcabard (112/0), round r0

A run for a regeneration ticket. There were no remarks for the cartographer. Four findings were open; all four are fixed.

## Findings

- F009: the far cliffs are pale. The field's edge and the mesas keep their full strength.
- F010: the cracks in the west are closed pits. Those at the field's edge end where the rock begins. Most are widened to about 12 px, and the ways between them stay open.
- F007: the line goes round the rock's tip at (681, 883), and the floor with it.
- F008: the cliff over the east tunnel is one line, from (1367, 959) round to (1344, 983). wall-34 is now part of wall-33.

## Beyond the findings

- The crack at (693, 1058), south of the field's edge, is a pit too. It is the same kind of chasm as the others.
- Small hooks in the field's edge beside the cracks, which followed gaps in the data, are gone.

## Kept

- F001, F003 and F004.
- Everything else in the drawing, and the changes made on master.

## Left out on purpose

- Traced lines on the four far mountain rings, the castle's towers, trees and stones.
- The oblong structures on the field, as on the game map.
- The cliffs north of (620, 820) and round (550, 1068), which the game map leaves out too.

## What the checks still list

- Loose ends: far cliffs that end in the open, and ledges that fade out into a slope.
- Islands: ends of tunnels under a cliff on the land above (marked as meant in the handoff), and a sliver near (1152, 855) where two cliff lines nearly meet.
- Drops with no line: not looked at again one by one in this round.

## Unsure

- The widened pits make the ways between them narrower than they are. The tightest gap is given in the last check below.
- Whether the height at (745, 1045), beside the field, should be pale. It was not named, and it stands next to walked floor, so it stays dark.
- Whether the structures on the field should show, since people walk round them.
- The Uleguerand mouth is very small on the map and hard to read there.
""")
