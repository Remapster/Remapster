import json
p='out/handoff.json'; d=json.load(open(p))
e=next(x for x in d if x['id']=='ore-street-stairwell')
e['for']=['reviewer']
e['text']="The gold row north of Ore Street leaves out the whole stairwell, x 1179 to 1214 and y 742 to 794, though the game map fills it with gold (R-06, the ticket). A public way runs through it: from the walkway through an arch at y 794, over a plank deck to the landing, down the stair in the west half, and out under the walkway by the dashed passage. The 3D views show one roof over all of it and no separate part that bridges the stair, so no gold is left inside. The line at the foot of the stair, y 794, is the edge of the walkway above it."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
s=s[:s.index('\n## r1')]
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("No open findings and no remarks this round.","""No open findings. Two remarks and the ticket; the rest of the decor and all other labels are as they were.

**Changed**
- auction-gold-to-wall: the gold of the South Auction House now lies on the terrace wall in the north, west and east, point for point, down to y 1002. From there it goes back to its old south front, so the terrace and its three stairs stay open. The two inner lines end on the new north edge, at 1048,920 and 1128,920.
- auction-dot-inside: the leader's dot is at 1064,988. The slanted line, the bend and the name are where they were.
- Ticket (R-06, I-6): the gold north of Ore Street leaves out the stairwell, x 1179 to 1214 and y 742 to 794, its edge on the walls there. Six treads on the stair in its west half. The deck and landing are left open too: people reach the stair over them.""")
r("- The stairwell off the Ore Street walkway is hidden under the gold (R-06), so that way down does not show.\n","- The notch in the gold covers the whole stairwell, not the stair alone. R-06 speaks only of the stair, but without the deck its top would have no way to it. In the game one roof covers it all.\n")
r("Stairs at the auction house,","Stairs at the auction house, the Ore Street stairwell,")
open(p,'w').write(s)
