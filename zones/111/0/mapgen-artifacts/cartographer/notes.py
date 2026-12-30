import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='three-pits-holes':
        e['text']="The three closed outlines near (1232,847), (1040,1103) and (944,1327) are dry pits about 15 yalms deep that nobody can walk in. Each has data-pit=\"1\", as the remark dry-hollows-pits asks, and compose fills it brown up to its line; the floor has a hole along each. The game map tints them grey-green like its water, but they hold none: draw no water, pond edge or arrow there."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## This round'); b=r.index('The rest of this report')
r=r[:a]+"""## This round

- dry-hollows-pits, done: the three hollows at J-7, H-9 and G-10 are marked as pits, and the preview fills them brown up to their lines. Their lines and the holes in the floor are as they were.
- Regeneration ticket: I looked at the map as compose now draws it, beside the game map. Nothing else in the drawing needed a change for it.
- Unseen walls and drops: a script measured each line of that data against the drawing. All but four lie within 5 px of a drawn line. Those four are unseen walls under 3 px long, too small to draw.

"""+r[b:]
r=r.replace("- The three pits, as closed lines round holes in the floor.","- The three pits, as closed lines round holes in the floor, marked as pits.")
r=r.replace("Their true shape would have to come from the surveyor.","Their true shape would have to come from the surveyor. W-06 now says that far cliffs nobody gets to are drawn pale, so this is worth a decision.")
open('out/report.md','w').write(r)
