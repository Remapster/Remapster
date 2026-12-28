import json
six=["wall-%d"%i for i in range(2,8)]
walls=["wall-ta001b","wall-t8c48c","wall-tdadaf","wall-t70a1e","wall-t6f365","wall-t6f365.1","wall-t1b0a9","wall-te75e5","wall-t696de","wall-t59d54","wall-1"]
fl=["floor-1","floor-2","floor-3"]
json.dump([
{"id":"F004","reply":"partly","text":"Six of the eight are drawn as pits, wall-2 to wall-7: closed natural lines with data-pit, in the shape of the opening, cut out of the floor. The two in the tunnels, at 729,931 and 1305,995, are not drawn. I tried them at the size of their openings in a preview: the outline touches or merges with the walls on both sides and each tunnel reads as closed, which this finding asks to avoid. The openings end at the south wall, and the rim on the north is only 2 to 3 px wide, less than the two lines need. A smaller pit would show a way round that the data does not prove. F002 puts this choice to the editors; I will draw what they decide.","changed":six+fl},
{"id":"F003","reply":"fixed","text":"All six have a pit now. The sides are too steep to climb: at 1012,564 the ground falls 3 to 4.4 yalms within 2 px, about 1.25 yalms, on one side, and the others have the same shape and depth.","changed":six+fl},
{"id":"F005","reply":"fixed","text":"All walls of the map, not only those in F-7, are drawn again from the measured floor edge without the rounding of r0. No bend of 1.9 px (1.2 yalms) or more is smoothed away, except where the edge follows no rock wall: at the two tunnel clefts, a bone at 785,1015, and slivers near 1142,1236, 1322,1135 and 786,1061. The den keeps its shape. I cannot see map 198/15 here, so the comparison with it is yours.","changed":walls+fl}
],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
o=[]
for e in h:
    if e['id']=='tunnel-clefts': e['text']="A cleft about 7 by 13 px and 6 to 8 yalms deep lies in this tunnel, and a second one at 1306,996. Neither is drawn, while the six clefts at cave edges are pits: at true size these two touch the walls on both sides and the tunnel reads as closed. Whether people get past is not certain from the data. Finding F002 leaves the choice to the editors."
    if e['id']=='cave-clefts': e.update({"for":["decorator","reviewer"],"text":"Six clefts at the edges of caves are pits now, wall-2 to wall-7, 4 to 5 yalms deep with no way on. The game map does not draw them. They need no arrow and no label."})
    o.append(e)
json.dump(o,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("cartographer, r0","cartographer, r1").replace("There were no remarks or findings. This is the first drawing.","""## This round

- **F003, fixed:** the six clefts at cave edges are pits, wall-2 to wall-7.
- **F004, partly:** the same six are drawn. The two in the tunnels are not: in a trial at true size they touched the walls and closed the tunnels. F002 leaves that choice to the editors.
- **F005, fixed:** all walls follow the measured edge without rounding, so the small bends and corners of the rock show.""")
r=r.replace("simplified, with softened corners","simplified, with its bends and corners kept").replace("- The clefts in the ground, two in tunnels and six at cave edges, as on the game map.","- The two clefts in tunnels, until the editors decide (F002).")
open('out/report.md','w').write(r)
