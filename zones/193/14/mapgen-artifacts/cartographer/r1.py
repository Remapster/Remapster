import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='way-to-193-15':
        e['text']="Past x = 704 all floor belongs to 193/15. It is drawn as far as the game map draws the tunnels: to the fork, whose east side is closed at x 745, with an arm north and east to x 802 and an arm south and east to x 806. The large cave beyond the north arm is left out. The south arm is a dead end in the zone, but compose fades it like an open end; a wall drawn round the end faded as well, so none is kept."
        e['applies_to']={"box":[704,1430,808,1584]}
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"partly","text":"floor-4 now goes on to the fork: closed on the east at x 745, the north arm turning east between y 1432 and 1449 and open at x 802, the south arm bending east at y 1545 to 1560 and ending at x 806. The large cave is left out. Open point: the south arm does not look closed. compose fades everything in context with distance, so its blind end fades out like the open one. I tried a wall round that end: it faded too and left a break in the line at (731, 1550), so I took it out. Closing it visibly needs a change in compose.","changed":["floor-4"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Report, map 193/14, round r0','# Report, map 193/14, round r1').replace('There were no findings and no feedback.','''## Round r1
- F001, partly: the floor past the passage (floor-4) now goes on to the fork and along both arms, as on the game map. Checked against views of the zone from above, except the last piece of the south arm, east of about x 785, which follows the game map and the finding.
- The south arm is a dead end, but it fades out like an open way: compose fades all floor past a passage. A wall round the end did not help and was taken out.''')
r=r.replace('as a short piece, x 704 to 740.','to the fork and along its two arms, without the large cave.')
i=r.index('- How far the way'); j=r.index('- Whether the chamber')
r=r[:i]+'- Whether the faded blind end of the south arm is good enough, or compose should close it.\n'+r[j:]
open('out/report.md','w').write(r)
