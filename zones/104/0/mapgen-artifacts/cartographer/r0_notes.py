import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('plateau-rims','crystal-ridges','west-terrace-step')]
def a(i,box,text,who=('decorator','reviewer'),**k): h.append(dict(applies_to={'box':box},**{'for':list(who)},id=i,text=text,**k))
a('outpost-plateau-closed',[938,1030,1140,1172],"By the remark outpost-plateau-ledge, ledge-2 now closes the plateau south-west of the Outpost all round. It stays floor at full strength, as the remark asks. Nobody gets up there in the data, so it needs no red arrow.",meant=True)
a('west-terrace-closed',[752,998,797,1072],"By the remark west-terrace-ledge, ledge-301 now closes this terrace. It stays floor, as the remark asks. Nobody gets up there in the data.",meant=True)
a('plateau-ramps',[780,1160,1045,1245],"Four small gaps in the ledges are ramps and meant: (784,1172), (948,1168), (1012,1200) and (1040,1235). Keep them clear of trees and labels. The remarks west-shelf-ledge and south-plateau-ledge name them; the simulated walker of the data does not get up them.")
a('crystal-chain',[1287,1165,1361,1239],"The remark crystal-chain-walls asks for the id chain-wall-1. compose accepts only ids of a kind and a number, so this line is wall-302, from (1345,1181) to (1303,1223). The chain of crystals goes over it. Its open end in the north-east is meant: people walk round it there.")
a('crystal-ridges-rock',[1268,840,1550,1305],"Two more ridges of pale crystal: ledge-6 at (1515,875), and the spike on the hill's south edge at (1277,1285). The strip behind ledge-6 is out of reach, so its outer wall, wall-300, is pale.")
a('ridge-strip',[1482,842,1552,912],"Nobody reaches the strip between ledge-6 and wall-300; it is closed on purpose (ridge-strip-unreached).",meant=True)
a('southeast-bank',[1228,1406,1268,1436],"ledge-300 is a drop of about 4 yalms, the high ground south of it. The other bank has no line, as the remark southeast-bank-ledge asks.")
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Jugner Forest, 104/0, round r0

A run for a regeneration ticket. No findings were open; nine remarks were new, all by Bev. I changed only what they name.

## The remarks
- spring-cave-covered: done. floor-10 is marked as covered. Its sides are dashes going on from the cave's, and no line crosses the mouth.
- la-theine-road-open: done. floor-2 is marked as open, and its sides are solid. Shape and open end are as they were. The first preview, before the mark, had them solid already, so the mark only makes it certain.
- outpost-plateau-ledge: done. ledge-2 runs from hill to hill with no gap.
- west-shelf-ledge: done. ledge-ta08ec and ledge-3 reach the outer wall; the ramp between them is open.
- south-plateau-ledge: done. ledge-t8a06a and ledge-1 reach the hill; the three ramps are open.
- west-terrace-ledge: done, as ledge-301.
- ridge-strip-unreached: done. The outer wall of the strip is wall-300 and pale. The rest of wall-tefd77 past the strip had to become a line of its own, wall-301, at full strength.
- southeast-bank-ledge: done, as ledge-300.
- crystal-chain-walls: done, but for the id. compose refuses chain-wall-1, so the line is wall-302. wall-22 and wall-23 are gone.

## Left as it was, on purpose
- Crossings are drawn wider than they are; two logs side by side at 1176,1200 are drawn as one crossing.
- The straight end of the terrain at x 672, y 1057 to 1150, is an uneven natural edge.
- The banks of the sunken trails, the wooden posts before Davoi and small round things in Spore Hollow have no lines.

## Unsure
- The plateau by the Outpost and the terrace at F-8 are now closed all round, and nobody reaches them in the data. The remarks keep them as floor, and I kept their lines at full strength. The style guide would have bare paper inside (F-05): an editor may want to settle it.
- The simulated walker does not get up the four ramps. The height map shows gentle ground there, as the remarks say. Nobody has tried it in the game, as far as I know.
- The north bank of the sunken trail at F-7, about (757,886) to (777,878), drops about 2.7 yalms with rock in it, and people get back up only by going round. It has no line, as before, and no remark names it. By W-05 it may need one.
- The ground south of ledge-300 is out of reach in the data; in the drawing the crossings to the south lead to it.
- The north edge of the ground beyond the lake is partly placed by eye.
- The valley to King Ranperre's Tomb is closed by rocks in the data and open on the game map. I followed the data, so `reach` calls that exit cut off.
- The direction of the exit to La Theine Plateau in exits.json looks wrong (0, should be 180).
''')
