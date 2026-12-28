import json
h=json.load(open('out/handoff.json'))
def g(i): return next(x for x in h if x['id']==i)
g('coast')['text']="The coast is the edge of the land seen from above, with the grassy cliff tops, as on the game map and on map 44/1, and has the same points as there. The island trim has those tops cut away, so its texture shows sea and dark rock on land up to about 20 px behind the line. Sea lies between the outer and the inner coast line; nobody walks there. The beaches have a wall line at the water as the shore; the shallows in front of the north, east and west beaches are water."
g('coast-closed-by-hand')['text']="The data cuts the sea off square at the south ends of the west and east bays and of the two southern bays. There the coast runs as on the game map and map 44/1, not along the edges of the data."
g('sea-open-ends')['text']=g('sea-open-ends')['text'].replace('960,744 and 1092,744','960,745 and 1087,745').replace('662,1152 and 662,1210','648,1154 and 647,1207')
g('isles')['text']="Eight small isles are drawn as closed coast lines; they are land in the sea, not holes. Two more, at 1329,1092 and 904,1318, touch the land and are part of the coast. A tiny rock at 904,949 and one at 1062,764 have no line of their own, as the game map does not show them. Nobody reaches the isles, so their lines are lighter."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F007","reply":"fixed","text":"The seven coast lines have the points of map 44/1 now, and the isles wall-69 and wall-70 are part of the coast. I checked the view from above and the game map: both show the land reaching further out than my line did, because the trim has the cliff tops cut away. The coast still joins every beach at the same points and runs over no floor. The other eight isles are as they were.","changed":["wall-54","wall-55","wall-56","wall-57","wall-58","wall-59","wall-60","wall-69","wall-70"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
a=r.index('**This round**');b=r.index('**Drawn**')
r=r[:a].replace('round r1','round r2')+"""**This round**
- F007, fixed: the coast follows the edge of the land seen from above, with the same points as on map 44/1. The old line followed the back of the rock, as the trim has the cliff tops cut away. Two isles that touch the land are part of the coast now.
- Nothing else in the drawing changed.

"""+r[b:]
r=r.replace('ten isles and the jetty','eight isles and the jetty').replace('- The coast is closed by hand in four places where the data stops (see the handoff).\n','- The isle at 1140,930 lies about 3 px from the coast, so the two lines nearly touch there, as on the game map.\n')
open('out/report.md','w').write(r)
