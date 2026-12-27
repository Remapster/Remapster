import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='small-nooks': e['text']=e['text'].replace('Bone beds, slabs','Bone beds without a hole, slabs')
for n,b in dict(north=[904,776,952,805],west=[731,968,760,1016],south=[904,1160,933,1189],middle=[923,987,933,997]).items():
    h.append({"id":f"holes-{n}","for":["decorator","reviewer"],"text":"Holes in the bone pits (F001): people fall through the bones to 195/16. The top view shows bones there, not an opening. Each is drawn 8 px wide, the data has 6 to 7, so that its fill shows inside the line. Leave them free; no red arrow. The other pits, and all in the east hall, are plain floor.","applies_to":{"box":b}})
json.dump(h,open('out/handoff.json','w'),indent=1)
ids=["floor-1"]+[f"wall-{i}" for i in range(101,111)]
json.dump([{"id":"F001","reply":"fixed","text":"All ten holes are drawn at the places named: a closed built wall line with data-hole=\"1\" round each, the floor taken out inside. They are 8 px wide where the data has 6 to 7, so that the fill shows inside the 3 px line. Seen from below in 3D, a shaft opens at (928,781) and at (928,992), and none at (928,800) or (1120,992). The other pits stay floor; no red arrow.","changed":ids}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Cartographer, map 195/15, round r0\n\nNo remarks and no findings were open.\n','''# Cartographer, map 195/15, round r1

## This round
- F001, fixed: ten holes that drop to 195/16 are drawn in the bone pits, three each in the north, west and south halls and one in the middle chamber. They are 8 px wide, a little over the 6 to 7 px of the data, so that the fill shows. I looked at two of the ten from below in 3D and saw the shafts; the other eight rest on the walkable data and the finding.
- Nothing else changed.
''').replace('bone beds, slabs','bone beds without a hole, slabs')
open('out/report.md','w').write(r)
