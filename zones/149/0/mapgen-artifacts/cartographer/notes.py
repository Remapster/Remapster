import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
e=next(x for x in h if x['id']=='hilltop')
e['for']=['decorator','reviewer']
e['text']="The hilltop is walled all round on purpose: 5 to 6 yalm above the terrace, and reached by the lift. The trench round it is three pits (ledge-972 north and east, ledge-t65edc.1 west, ledge-971 south), as the remark abbey-trench-pit asks: closed lines with data-pit, no floor in them, brown from compose. Between them the hill has one ledge only (ledge-t65edc.2, ledge-969, ledge-966). The pits are about 2 px wider than the trench is, so that their two sides stay apart; the west one is only about 8 px wide. No red arrow belongs there."
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; t=open(p,encoding='utf-8').read()
a=t.index('# Report'); b=t.index('## How it was drawn')
t=t[:a]+"""# Report, map 149/0 (Davoi), regeneration run, round r0

## This round
- abbey-trench-pit: done as written. The three pieces of floor in the trench round the abbey hilltop (floor-29, floor-30, floor-31) are gone. Each is now one closed wall line with data-pit="1" and the same points: ledge-972 (north and east), ledge-t65edc.1 (west), ledge-971 (south). Their inner lines ledge-979, ledge-980 and ledge-981 are taken out, as the closed lines run there now. The single ledge between the pits, the lift and the cave mouth are unchanged.
- The preview shows all three filled brown up to their lines. Nothing else in the drawing changed.

## Before this run
- F001: drew the palisade across the way west of the crossing, from cliff to cliff.
- F003: drew the 25 tents of the camps as straight outlines, and one more at (1428,1230) that the walkable floor runs through.

"""+t[b:]
t=t.replace("- The trench round the hilltop is about 2 px wider than in the data.","- The trench round the hilltop, now three pits, is about 2 px wider than in the data.")
t=t.replace("## Unsure\n","## Unsure\n- The west pit is only about 8 px wide at most, so little brown shows between its lines. I kept the points the remark names; W-12 widens narrow cracks to 12 px, which would take floor from the terrace or the hilltop.\n")
t=t.replace("I read the tallest 40, not the rest: those are mostly the abbey, bridge posts and steep banks.","It names 9 in this run, the tallest 2.6 yalm and all 5 yalm long or less. I left them as they were.")
open(p,'w',encoding='utf-8').write(t)
