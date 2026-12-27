import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='way-to-193-15':
        e['text']="Past x = 704 all floor belongs to 193/15. It is drawn as far as the game map draws the tunnels: to the fork, whose east side is closed at x 745, with an arm north and east to x 802 and an arm south and east to x 806. The large cave beyond the north arm is left out. The south arm is a dead end: wall-4 closes it in the drawing, but compose fades that wall away with the floor (F002, F003), so on the finished map it still looks open. The two loose ends lint names on wall-4 are meant: compose draws the walls that join it."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F003","reply":"partly","text":"You are right that the south arm is a dead end, and the drawing now closes it: wall-4 stands across the end of floor-4 at x 805. On the finished map it still does not show. compose lays its fade over every wall along the floor in context, and at the end of the way that fade is complete. I tried four things: a wall from (745, 1545) all round the arm, in r1; the wall you give, from (796, 1560) to (782, 1579); the arm as a floor of its own; and that with a wall all round it. Each faded the same, and the longer walls also left a break where they meet the walls compose draws. The mend is F002, for compose: a mark for a closed end in context. One way round it is untried: the arm on floor-L0. I left it alone because it would call floor of 193/15 floor of this map (Z-02). If you want it all the same, say so. The north arm is unchanged, open and fading.","changed":["wall-4"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r1\n','round r2\n',1).replace('## Round r1','''## Round r2
- F003, partly: the dead end of the south arm is closed in the drawing by a short wall (wall-4), but it does not show on the finished map, because compose fades it out. Longer walls and a separate floor for the arm faded too. It needs F002 in compose. Putting the arm on floor-L0 was not tried: it is floor of 193/15.

## Round r1''',1)
r=r.replace('- Whether the faded blind end of the south arm is good enough, or compose should close it.','- Whether the south arm may stay faded until compose can show a closed end (F002).')
open('out/report.md','w').write(r)
