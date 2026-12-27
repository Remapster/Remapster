import json
p='out/labels.json'; d=json.load(open(p)); open(p,'w').write(json.dumps(d,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
p='out/handoff.json'; h=[x for x in json.load(open(p)) if x['id'] not in('raimbroy-leader-crossings','auction-leader')]
def a(i,box,t): h.append({"id":i,"for":["reviewer"],"text":t,"applies_to":{"box":box}})
a('raimbroy-leader-crossings',[607,581,773,1007],"Remarks labels-balanced and raimbroy-on-room-333: the dot is inside room 333 and the leader goes straight up, as given. It crosses the room's outline and six walls, which the remark means. Between y 885 and 906 it also runs about 1 px beside a pale tread of the garden stairs.")
a('tavern-leader',[1435,607,1960,711],"Remark labels-balanced: the leader of Lion Springs Tavern crosses the room's outline and both walls of the way to the Residential Area. That is meant.")
a('auction-leader',[775,1204,1272,1552],"Remarks labels-balanced and no-auction-block: no filled block. The dot is at (1064,1255) inside the hall, which is plain paper, so svgq reports no drawn floor under it. The leader crosses the hall's outline and the ramp's outer wall, which is meant.")
a('turned-street-names',[772,998,1528,1289],"Remark labels-balanced: Pikeman's Way, Cavalry Way, Westgate and Eastgate are turned along their streets and squares at the given positions. Each crosses a horizontal grid line, which is meant, and lies over pale treads. Westgate is 2.5 px from the lawn's edge (under 3); it crosses no wall.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 230/0, round r0 (regeneration)

## The remarks
- **labels-balanced**: done. The 13 labels have the positions, line breaks, types and leaders the remark gives, with their old ids. The other 8 labels are where they were. I looked at every dot in the preview: each stands clear inside its room or hall, so none had to move from the given point.
- **no-auction-block**: kept. No filled block; the hall is the floorplan's outline, with its label and leader.
- **raimbroy-on-room-333**: kept. The dot is inside room 333.

## The decor
Not changed. No findings were open. F004, F034 and F035 stay fixed.

## What the checks still report
- Pikeman's Way, Cavalry Way, Westgate and Eastgate cross a grid line; the leaders of Raimbroy's Grocery, Lion Springs Tavern and South Auction House cross several lines. The remark means both.
- Westgate is 2.5 px from the edge of the lawn, just under the 3 px of N-06. I kept the given position.
- Victory Square, which the remark leaves alone, is 1.2 px from the ledge ends and lies over the top treads, as before.

## Unsure of
- Raimbroy's leader runs about 1 px beside one pale tread of the garden stairs for 21 px. Moving the dot about 2 px west or the treads a little would part them; I kept the given point.
- Two things of the game map are left out, as before: the tinted strip at the Tanners' Guild and the thin line at the way to the Residential Area.
""")
