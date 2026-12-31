import json
def dump(p,o): json.dump(o,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
west=("The rock face itself goes on a little past the end of the drawn ledge: from 882,815 to about 878,814 and north to about 877,807, 1 to 2.5 yalms high.")
dump('out/replies.json',[
{"id":"F005","reply":"fixed","text":"Right: height lines across the gap at y 772 to 780 show the face going down in two steps, with no smooth slope. ledge-1 now runs from the north wall through 913,771, 910,773 and 910,778 to 916,781, where it meets ledge-ta1ab9. The west end at 882,815 stays open as asked, and the handoff terrace-ledge names it as the only way. For you to judge: "+west+" I did not lengthen the line, as the finding does not ask for it; the way would stay open west of it.","changed":["ledge-1"]},
{"id":"F006","reply":"fixed","text":"wall-ted7e6 now runs along the foot of the shelf, through 783,934, 783,941, 791,946 and 798,950 to 809,959, and floor-1 ends on it, so the shelf is bare paper. The line lies 1 to 2 px further out than your points, and one point of wall-tc1885 moved 1 px west (776,941 to 775,941), so that about 8 px stay between the middles of the two walls and the path shows its floor.","changed":["wall-ted7e6","wall-tc1885","floor-1"]}])
p='out/handoff.json'
h=json.load(open(p,encoding='utf-8'))
e={x['id']:x for x in h}
e['terrace-ledge']['text']=("ledge-1 and ledge-ta1ab9 meet at 916,781 and are one ledge, the edge of a terrace 2 to 7 yalms high on the northern path (F005). The game map does not draw it. "
"The way round its west end, at 882,815, is the only one up and down, and has to stay open. "+west+" "
"For the decorator: stops.geojson has the east side, x 909 to 918, as a drop people can get down, to the east, with a way back round the west end; see E-09 for its arrow.")
e['shelf-f7']['for']=["decorator","reviewer"]
e['shelf-f7']['text']=("The rock shelf north-east of the western path, 7 yalms or more above it, is bare paper behind the wall (F006, F-05). The data has floor on it, but nobody reaches it. "
"The path beside it is about 5 px wide in the data and is drawn about 8 px wide from wall to wall, so keep it clear.")
dump(p,h)
p='out/report.md'
s=open(p,encoding='utf-8').read()
head='# Bibiki Bay, map 4/1\n'
assert s.startswith(head)
s=s[len(head):]
a=[l for l in s.splitlines(True) if l.startswith('- Unsure: the rock shelf at F-7')]
assert len(a)==1
s=s.replace(a[0],a[0].rstrip('\n')+' (Settled in round r1, F006.)\n')
new=head+'''
## Regeneration, 2026-12-31, round r1
- F005, fixed: the terrace on the northern path has one ledge from the north wall to its west end. ledge-1 now goes on through 910,773 and 910,778 to 916,781. The gap there was no way: the heights fall in two steps. This takes back what F001 and the first run said about it.
- F006, fixed: the rock shelf at F-7 is bare paper. wall-ted7e6 runs along its foot, and the path is about 8 px wide from wall to wall, against 5 px in the data. One point of wall-tc1885 moved 1 px west for that.
- The handoff entries terrace-ledge and shelf-f7 say so. The first also tells the decorator of the drop to the east (E-09).
- `svgq.py finish`: the exit is reachable and the door is open. 7 loose ends and 3 short drops, the tallest 1.4 yalms, are as before.
- Unsure: '''+west+''' I left the line as it was, as F005 wants the west end open at 882,815.
- Unsure, as in r0: the low tunnel at the south end has no line across its blind end.
'''
open(p,'w',encoding='utf-8').write(new+s)
