import json
p='out/decor.svg'; s=open(p).read()
for a,b in [('L606,1146 Q584,1143 574,1133 Q565,1124 567,1112','L606,1146 L582,1141 Q568,1132 567,1112'),
 ('L567,988 Q565,976 574,967 Q584,957 606,954','L567,988 Q568,968 582,958 L606,954'),
 ('M1039.7,759.7 L1072.3,759.7 M1041.3,764.3 L1070.7,764.3','M1040,759.7 L1073,759.7 M1040,764.3 L1073,764.3'),
 ('M1041.3,899.7 L1070.7,899.7 M1039.7,904.3 L1072.3,904.3','M1040,899.7 L1073,899.7 M1040,904.3 L1073,904.3')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
g=next(x for x in h if x['id']=='auction-gold')
g['text']="Remark auction-house-gold: the whole house is one gold building with two wings, its front on the edge of the porch floor, and no counter. This takes the place of remark auction-counter of 2026-12-16, on the newer word of Akaden (2026-12-29) that Bev quotes in it. The name and the bend of its leader stand where labels-balanced puts them; only the dot moved, from (588,1049) to (620,1050), the middle of the gold."
l=next(x for x in h if x['id']=='labels-by-editor')
l['text']=l['text'].replace('and they stand exactly there.','and they stand exactly there, but for the dot of the West Auction House (see auction-gold).')
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, map 235/0, round r0

Changed in this run: the West Auction House, the dot of its leader, and the ends of four stair lines. The rest is as it was.

## Remarks
- auction-house-gold: done. The house is one gold building: a middle block with a round front that reaches x 668, and a rounded wing at each end. The counter and the open hall are gone. The porch, its pillars and its steps stay. The leader's dot stands at (620, 1050), in the middle of the gold.
- auction-counter: no longer followed. auction-house-gold takes its place, on the newer word of Akaden (2026-12-29) that Bev quotes in it.
- labels-balanced: kept. Only the dot of the West Auction House moved, by 32 px, as auction-house-gold asks; the name and the bend of the leader stand where they were.

## Also changed
- The stair lines at both ends of the crossing in front of Metalworks now reach the new gate walls (x 1040 to 1073).

## Findings
None were open for this role.

## Unsure
- The counter was asked for by Akaden, and its removal rests on Akaden's words as Bev quotes them. If that is not what Akaden meant, the counter has to come back, and the cartographer's hall floor with it.
- The two wings reach the wall at y 954 and y 1146, up to about 11 px past the numbers in the remark, so that no empty strip is left between the gold, the wall and the porch floor.
- The label and leader checks still list places that labels-balanced asks for: names on water, Firewater Circle on the fountain's lines, Kulatz Bridge on the grid line, the leaders of Goldsmiths' Guild and Sororo. They also list the auction house's leader as ending on no floor, which is right for a gold building without floor.
- The sea ends in the east near x 1240 with no coast, as on the game map.
''')
