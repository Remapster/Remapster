import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='ledge-north-plateau':
        e.pop('meant',None)
        e['text']="High terrace at about 20 yalms that nobody can climb. It is bare paper on purpose, with no floor (remark north-east-terrace-no-floor); keep it free of floor colour. All lines round it stay: wall-26 at full strength, the others paler."
    if e['id']=='ledge-south-west-2':
        e['for']=["decorator","reviewer","editor"]
        e['text']="Ledge at 40 yalms that nobody reaches, between two cliffs. It is now the only unreached high ground on this map that still has floor (floor-5). The remark north-east-terrace-no-floor names only floor-6, so it was left. By F-05 it should be bare paper too: should floor-5 go?"
    if e['id']=='holes':
        e['text']="Three shafts in the snow at (907, 1157), (1061, 939) and (979, 1231) are drawn as holes people can drop through; each comes out in the cliff face below (F006). They are 2 px wide in the data. The first two are drawn 6 px wide, so that the fill shows; the third is 5 px wide and stands 2 to 3 px south-east of its true place, so that a thin strip of floor, a little over 1 px, stays free on both sides (F007). No arrow."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F007","reply":"fixed","text":"The ring is 5 px wide instead of 6, and its middle is half a px farther south-east. In the preview about 1.5 px of floor is free to the cliff line north of it and about 1.3 px to the one south of it; before it was 0.2 and 1.3. The hole in floor-1 follows the ring. The fill still shows, but is smaller than in the other two holes. Cliff lines unchanged.","changed":["wall-87","floor-1"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
i=r.index('## Done')
r="""# Beaucedine Glacier [S], map 136/0, round r0 of the regeneration run

One remark and one finding, both done. Nothing else in the drawing changed.
- north-east-terrace-no-floor: floor-6 is gone; the high terrace in J-7 is bare paper. Every line round it is as it was, and so is the low floor round the pit and to the west and south.
- F007: the third hole (wall-87) is 5 px wide instead of 6 and half a px farther south-east. A strip of floor of a little over 1 px is now free on both sides.

"""+r[i:]
a="- The hole at (979, 1231) stands 1 to 2 px off its true place, just clear of the cliff line."
assert a in r
r=r.replace(a,"- The hole at (979, 1231) stands 2 to 3 px off its true place and is smaller than the other two, to stay clear of both cliff lines.")
r=r.replace("## Unsure\n","## Unsure\n- floor-5, the narrow ledge at (886, 1252) to (951, 1276), is now the only high ground nobody reaches that still has floor. By F-05 it should be bare paper too. The remark names only floor-6, so I left it: an editor or the reviewer decides.\n")
open('out/report.md','w').write(r)
