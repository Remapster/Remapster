import json
p='scratch/draw.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("def split(p, a, b, id, built):","def split(p, a, b, id, built, second=None):")
r("d(p[j:]), id + '.1')","d(p[j:]), second or id + '.1')")
r("'wall-ta4af5', 'wall-18')","'wall-ta4af5', 'wall-18', 'wall-22')")
open(p,'w').write(s)

p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in ('terrace-ledges','south-doorways')]
for e in h:
    if e['id']=='north-deck-ways': e['text']=e['text'].replace("the dashed pairs on the deck are the ways under it","the three strips in the land's colour with dashed sides are the ways under it")
    if e['id']=='west-passage':
        e['text']="The way to 196/17 goes down under the north-west cavern and stops short of the cavern's wall. The map's own floor ends at x 695, 9 px before the passage at x 704: compose adds and fades walls only for a way past of about 28 px or more, and only 23 px fit between x 704 and the cavern."
        e['applies_to']={"box":[690,726,730,746]}
h+=[{"id":"terrace-ledges","for":["decorator","reviewer"],"text":"Eleven short ledges stand at the wide bays of the rock terrace along the cavern walls (a step of about 2 yalms). Each starts on the wall and ends open on purpose, where the terrace narrows. The narrow strips between the bays have no line.","applies_to":{"box":[726,660,1262,1130]}},
{"id":"south-doorways","for":["decorator","reviewer"],"text":"The three tunnels narrow to 6 px at y 1128: doors _5g2, _5g1 and _5g0. The way past them widens again.","applies_to":{"box":[946,1120,1038,1140]}}]
json.dump(h,open(p,'w'),indent=1)

L=[f'ledge-{k}' for k in range(5,16)]
json.dump([
{"id":"F003","reply":"fixed","text":"Natural ledges now stand at the wide bays, each from the wall and open at the other end. They follow the height map where the ground rises from 41.9 to 43.5 yalms, so some lie a few px beside the stretches you list: the one on the north-east cavern's south side is at x 1181-1203, not 1186-1227. All nine bays you name are drawn, and two more with the same step and width: the north-west cavern's west side (731-738, 715-739) and east side (862-869, 733-757). The narrow strips are left out. svgq lint lists the eleven open ends; they are meant. I cannot see the drawing of 196/17 from here, so please compare the two.","changed":L},
{"id":"F004","reply":"fixed","text":"Built and straight now: the north wall from (933,788) by (944,775) and (1040,775) to (1051,788), the two pieces at y 928 between the tunnels, and the corner from (1039,908) by (1039,917) to (1030,928). The traced lines are cut there; the walls beside the low ground stay natural. The shape comes from the game map and the data, as I cannot see the drawing of 196/1.","changed":["wall-20","wall-18","wall-19","wall-21","wall-t1b763","wall-t1b763.1","wall-ta4af5","wall-22","wall-t4d350","wall-t4d350.1","wall-t3cf90","floor-1","floor-2","floor-7"]},
{"id":"F005","reply":"fixed","text":"Each of the three ways has its own floor in the land's colour (rm-f-paper) between its two dashed lines. The dashed lines are as they were.","changed":["floor-16","floor-17","floor-18"]},
{"id":"F006","reply":"fixed","text":"Each pair of walls comes in to 6 px at y 1128 and the way past widens again: x 951-957, 989-995 and 1027-1033.","changed":["wall-tfa2c7","wall-ta4af5","wall-22","wall-t4d350","wall-t4d350.1","wall-16","floor-1","floor-13","floor-14","floor-15"]},
{"id":"F007","reply":"fixed","text":"The passage fades out now. Ending the walls at x 704 was not enough: compose adds walls only to a way past of about 28 px or more (the north-east passage loses its walls too when cut to 26 px), and only 23 px fit before the cavern's wall. So the map's floor and both walls end at x 695, and the way past runs from there to x 724.","changed":["floor-11","floor-1","wall-tfa2c7","wall-t1b763.1"]}],open('out/replies.json','w'),indent=1)

p='out/report.md'; s=open(p).read()
i=s.index("## This round"); j=s.index("## Drawn")
s=s[:i]+"""## This round
- F003, fixed: eleven ledges at the wide bays of the rock terrace. Nine were asked for; two more in the north-west cavern are the same.
- F004, fixed: the hall's walls beside planks are built and straight.
- F005, fixed: the three ways under the north deck have a floor in the land's colour.
- F006, fixed: the three south doorways are 6 px wide.
- F007, fixed: the passage to 196/17 fades out. The map's own floor ends 9 px earlier there, because compose fades only ways of about 28 px or more.
- Earlier: F001 (the open shaft) and F002 (the west deck's ledge) stay as they were.

"""+s[j:]
s=s.replace("round r1","round r2").replace("- Low rock steps along the cavern edges (1 to 2 yalms) and small rocks in the hall have no line. The game map has none.","- The narrow strips of the rock terrace between its wide bays, and small rocks in the hall, have no line.")
s=s.replace("## Unsure\n","## Unsure\n- The drawings of 196/1, 196/16 and 196/17 cannot be seen from this folder. Whether the ledges, hall and doorways match them is for the reviewer to compare.\n")
open(p,'w').write(s)
