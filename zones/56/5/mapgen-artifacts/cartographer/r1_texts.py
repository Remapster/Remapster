import json
p='out/handoff.json'; h=json.load(open(p))
ids={e['id'] for e in h}
new=[
 {"id":"slope-ledges","for":["decorator","reviewer"],"applies_to":{"box":[978,915,1070,1132]},"text":"Six short ledges stand on the slopes of the arena: about (1050, 986), (997, 1062), (1046, 929), (993, 938), (1001, 1118) and (1055, 1110). Each is a sharp step of 1 to 3 yalm in the height map. Both ends of each are open on purpose, as the ground slopes round them, so they need no arrow. The game map does not draw them."},
 {"id":"small-arena-rocks","for":["reviewer","editor"],"applies_to":{"box":[984,918,1066,1128]},"text":"Four small rocks on the same slopes have no outline: about (990, 928), (1057, 926), (991, 1121) and (1057, 1121). Three rise about 2 yalm above the ground and measure 7 to 10 px across; the one at (1057, 926) has no height in the picture and is about 11 by 7 px. The dungeon page asks for an outline from about 10 px across, so they are on the border. Should they be drawn?"}]
assert not ids&{e['id'] for e in new}
h+=new
for e in h:
    if e['id']=='rock-doors':
        e['text']+=" The sides of all four are dashed alike; the one to 56/3 is marked as covered by hand, since its door _1ke is missing in the brief's list of doors."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
L=["ledge-%d"%i for i in range(31,37)]
json.dump([
 {"id":"F007","reply":"fixed","text":"The height map shows all six steps, and each has its line now: ledge-31 and ledge-32 (the bowed ones, east and west), ledge-33 and ledge-34 (north), ledge-35 and ledge-36 (south). The lines run along the middle of the step, so some points lie 1 to 3 px from yours. Some ends run on a little to where the drop is about half a yalm. ledge-33 and ledge-35 stop sooner at the rim, where the step is still about 1 yalm: closer than 6 px compose would join them to the wall and shut the way round. Four small rocks beside them are on the border of needing an outline; see the handoff small-arena-rocks.","changed":L},
 {"id":"F008","reply":"fixed","text":"The 3D view of the zone shows rock across the way there. floor-6 has data-covered=\"yes\", and its sides are dashed in the preview like those of the other three.","changed":["floor-6"]}
],open('out/replies.json','w'),indent=2,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
t=t.replace('round r0 of the run','round r1 of the run').replace('## This round\n','''## This round
- F007, fixed: six short ledges on the slopes of the arena have their lines (`ledge-31` to `ledge-36`), drawn along the steps of the height map. Both ends of each are open. Two stop a little early at the rim, so that the way round them stays open.
- F008, fixed: the passage to 56/3 has dashed sides like the other three.
- `brief.md` only took over the handoffs of the last round.

## Round r0
''',1).replace("- Nothing else in the drawing changed.\n","",1)
def r(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
r("- The arena's two high banks,","- Six short ledges on the slopes of the arena.\n- The arena's two high banks,")
r("## Unsure\n","## Unsure\n- Four small rocks on the arena's slopes, 7 to 11 px across, have no outline. The guide asks for one from about 10 px, so I ask in the handoff small-arena-rocks.\n")
r("- `lint` lists 4 loose ends, all at the open sides of deck steps, all meant.","- `lint` lists 16 loose ends, all meant: 4 at the open sides of deck steps, 12 at the ends of the six new ledges.")
r("- `drops` lists 63, the tallest 3.5 yalm. None was looked at again this round, as no finding or remark is about them.","- `drops` lists 64, the tallest 3.5 yalm. Those in the arena were looked at again in the list: small rocks, wreckage and the rim of the pits for the most part. Those elsewhere were not.")
open(p,'w').write(t)
