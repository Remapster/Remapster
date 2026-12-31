import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All three findings are fixed: the barricade in F-11 has its line, the wall between the decks in G-9 runs its full length, and the arrow in G-8 lies on free floor. Nothing new came up. The sides past every exit are still solid, as the ticket asks."
d['new']=[]; d['remarks']={}
d['changes']=[
dict(id="F007",status="fixed",why="wall-144 crosses the tunnel from (825,1401) to (838,1405), where the walkable floor ends, and joins both sides. wall-145 behind it is paler and still closed at x 800, as tunnel-end-f11 asks."),
dict(id="F008",status="fixed",why="wall-146 runs on from (944,1132) to (953,1132) along the gap; the way past it, x 953 to 966, is open."),
dict(id="F009",status="fixed",why="The head lies on free floor at about (896,1035), clear of the wall corner, and the arrow crosses ledge-3. Its tail starts just south of the ledge, on the deck.")]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i,j,k=r.index('## Routes'),r.index('## Unsure of'),r.index('Looked at and fine')
routes=r[i:j].replace("one way; raised that the arrow's head lies on a wall.","one way, clear; the arrow's head is on free floor now.").replace("one way, clear; raised the wall that stops short beside it.","one way, clear; the wall beside it now runs its full length.").replace("closed at its end; raised the barricade.","ends at the barricade, which has its line now; the part behind is paler and closed.")
uns=r[j:k].replace("I judged by E-01 and F-03: a line at the barricade, the tunnel behind it paler.","It is drawn by E-01 and F-03: a line at the barricade, the tunnel behind it paler.")
rest=r[k:].replace("The four loose ends are cavern outlines that end open on the game map too.","Four loose ends are cavern outlines that end open on the game map too; the fifth, wall-146, ends free at the way past it, as the handoff deck-wall-end says.")
open('out/report.md','w').write("# Review r1, Newton Movalpolos (12/0)\n\nF007, F008 and F009 are fixed. No new findings, none open. The ticket's reason is still met: past all eight exits the sides of the way are solid (E-02).\n\n"+routes+uns+rest)
