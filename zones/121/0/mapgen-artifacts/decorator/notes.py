import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('pits-as-rings','trees-moved','boyahda-one-label','ticket-trunks','trees-over-south-way','small-crystals')]
def e(i,b,t): h.append({'id':i,'for':['reviewer'],'text':t,'applies_to':{'box':b}})
e('boyahda-one-label',[1270,1385,1865,1585],"The two exits to The Boyahda Tree share one label, beside the eastern exit. The northern exit now has its own arrow, drawn as two shapes on decorations, boyahda-north-line and boyahda-north-head, as boyahda-north-arrow asks. This also settles what F012 describes.")
e('trees-moved',[970,1110,1380,1425],"giant-trees: five trees moved from where they stood, so that they hide less of the ways: tree-11 by 6 px, tree-12 by 20, tree-15 by 18, tree-16 by 13, tree-17 by 5. The other 15 feet have not moved.")
e('trees-over-south-way',[985,1300,1160,1415],"tree-15, tree-16 and tree-17 still cross the narrow way behind them. It runs about 50 to 75 px north of their feet and the trees are about 100 px high, so no place within the 20 px of giant-trees clears it. They stand where the least of it is hidden: floor and both walls show between the boughs and on both sides of each tree. Clearing the way needs smaller trees or a longer move, which is for the editors.")
e('ticket-trunks',[570,900,1410,1630],"The ticket wants crystal-cluster in place of the bare trunks. The remark giant-trees says the 40 bare trunks stay as they are, and crystals-in-the-ways gives 16 places for crystals. Feedback ranks before the ticket, so all 40 trunks stay and the crystals are added. The editors may want to settle this.")
e('small-crystals',[750,625,1275,1210],"crystal-1, crystal-11 and crystal-12 are about 7, 10 and 12 px high, below the 14 to 18 px of crystals-in-the-ways, because each may take only a third of the narrow way there. crystal-1 is hard to see at normal size.")
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F013","reply":"fixed","text":"The top of trunk-2 now ends at y 975 to 976, on the land side of wall-t9bc7b; its foot has not moved. The narrow way beside it is free over its full width.","changed":["trunk-2"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 121/0, round r0

What I did with each remark and finding:

- giant-trees: all 20 conifers are tree-giant, about 100 to 107 px high. 15 feet have not moved; tree-11, tree-12, tree-15, tree-16 and tree-17 moved 5 to 20 px to hide less of the ways. The 40 bare trunks stay.
- crystals-in-the-ways: 16 crystals, each within 10 px of its given place, clear of walls, pits, trees and trunks. 13 are 14 to 17 px high. crystal-1, crystal-11 and crystal-12 are about 7, 10 and 12 px, as their ways are narrow.
- trunk-2-shorter, F013: the top of trunk-2 ends on the land side of the wall; its foot has not moved.
- boyahda-north-arrow: the northern exit has its own arrow, from (1294, 1448) to (1294, 1392).
- From the cartographer's crystal-pits: the lines pit-1 to pit-4 are out, as the floorplan now draws the pits.
- The label Outpost moved 52 px west and 31 px down, clear of tree-10.

Not changed: the other labels, one-way-1, and no water. The label and leader checks are clear. decor-check still lists trunks that stand on a wall line; they are the old ones, kept as asked.

Unsure:

- The ticket wants crystals in place of the bare trunks; giant-trees keeps the trunks. I followed the feedback.
- tree-15, tree-16 and tree-17 still cross the narrow way behind them. No place within 20 px avoids it. Floor shows between the boughs and beside each tree.
- crystal-1 is so small that it hardly shows at normal size.
- I looked at the crystals in 3D at one place only, (976, 1045); the other places come from the remark.
- one-way-1 is 36 % of the stencil's own size, for lack of room, and I have not seen in the game that players drop down there.
- The arrow to Dragon's Aery is short, for lack of room.
""")
