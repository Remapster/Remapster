import json
p='out/handoff.json'
h=json.load(open(p,encoding='utf-8'))
e=[x for x in h if x['id']=='coast-ends'][0]
e['text']=("The coast ends in the open at 1296,930 and 1076,1440, and the hill line at 1270,896: the data ends there, and so does the coast on the game map, where the sea fades out. "
"The regeneration ticket wants the drawn sea to go on to the edge of the map. No shore is drawn past these two ends, because neither the data nor the game map has one. "
"Where the sea's outline goes from there to the edge is the decorator's choice, and it is no shore: it needs no line. "
"The land north of the first end and south-west of the second stays land.")
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
p='out/report.md'
s=open(p,encoding='utf-8').read()
new='''# Bibiki Bay, map 4/1

## Regeneration, round r0
- The ticket asks for the names of waters at the places of water-names.json, and for the sea to go on under them to the edge of the map. Both are the decorator's: water and labels are not in this drawing.
- The drawing did not change. I compared the coast with the game map, the texture map and the height map: it follows them, and ends where they end, at 1296,930 and 1076,1440.
- No shore was added past these ends. Neither the data nor the game map has one, so it would be invented.
- The handoff entry coast-ends now says this to the decorator.
- `svgq.py finish`: the exit is reachable and the door is open. It still lists 13 loose ends and 225 drops without a line beside walked floor, the tallest 5.6 yalms. I did not look at these drops one by one in this round.
- Unsure: how the sea should meet the bare paper beyond the two ends, once it reaches the edge of the map. water-names.json is not in my folder, so I did not check its places.

# Earlier run, 2026-12-24
'''
assert s.startswith('# Bibiki Bay, map 4/1\n')
open(p,'w',encoding='utf-8').write(new+s.split('\n',1)[1])
