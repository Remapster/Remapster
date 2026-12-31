import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in ('stair-top-line','stair-top-line-south')]
def e(i,box,rim,foot,turn,extra=''):
    return {"id":i,"for":["decorator","reviewer"],"applies_to":{"box":box},
    "text":f"The upper end of this spiral, at u 704, is open on purpose, by the remark spirals-open and the dungeon page of the style guide: the stairs go on to map 2 there. No line crosses it, and the inner rim ends free at {rim}. This replaces the line that F001 asked for. The end still lies 12 yalms above the hall floor, so nobody walks in there from the hall; the way in is the open foot at {foot}. For the decorator: with the line gone, the dashes along the inner rim ({turn}) are what shows that the steps go on and which end is the top.{extra}"}
h[:0]=[e('stair-top-open',[696,813,762,892],'(704, 851)','v 832, east side','E-03: about 60 degrees on from (704, 851), by the south-east towards (723, 832)'),
 e('stair-top-open-south',[696,1156,762,1235],'(704, 1197)','v 1216, east side','E-03: about 60 degrees on from (704, 1197), by the north-east towards (723, 1216)',' The way out of the west corridor passes below this end on the hall floor.')]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
a=s.index('## This round'); b=s.index('## Drawn')
s=s[:a]+'''## This round
- spirals-open: done. The straight line across the upper end of both spiral stairs is gone, in E-7 from (704, 851) to (704, 889) and in E-9 from (704, 1197) to (704, 1159). The inner rims end at (704, 851) and (704, 1197). The rings, the open feet and the dashed line of the west corridor are as they were.
- This takes back what the finding F001 had asked for. The remark and the dungeon page of the style guide go before it. The handoffs stair-top-open and stair-top-open-south replace the two about the line.
- behind-door-545: done in the last run, and still so. The niche ends at the wall from (1009, 686) to (1039, 686), with nothing behind it.
- Nothing else changed.
- `lint` names a loose end at (704, 1197), `drops` the edges at u 704, and `doors` the door _545. All three follow from the two remarks. The other drops it lists are along the spirals and the south exit stairs; I left those parts as they were.

'''+s[b:]
x='## Unsure\n'; assert s.count(x)==1
s=s.replace(x,x+'- Until the decorator\'s dashes are there, foot and top of each spiral look alike, which was the worry of F001. The upper end is a drop of 12 yalms to the hall floor.\n')
open(p,'w').write(s)
