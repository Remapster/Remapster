import json
p='out/handoff.json'; j=json.load(open(p))
j.append({"id":"fountain-names","for":["reviewer"],"applies_to":{"box":[210,1000,600,1400]},"text":"Fountain of Promises and Fountain of Partings stand at the places of water-names.json, with its type water_name. Partings is 19 px lower, as the grid line at y 1216 would run through it. Both keep the leader of the game map, though names of ponds usually have none: they stand about 200 px from their pond. The leaders end in the pond, so svgq.py leaders reports no floor there."})
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
a=s.index('## This round'); b=s.index('## Drawn')
s=s[:a].replace('round r1','round r0, regeneration')+'''## This round
- The ticket: the names of waters stand at the places of water-names.json. Bastore Sea and Fountain of Promises are exactly there. Fountain of Partings is 19 px lower, clear of the grid line at y 1216.
- The two fountains now have the type for ponds, which is smaller than before. They keep the leaders of the game map.
- The sea is drawn anew along the present coast, wall-9 to wall-12, which had changed at both ends. It runs on without a gap under Bastore Sea to the edge of the map; compose fades it.
- The rest of the decor and the labels is as before. There were no open findings and no remarks.

'''+s[b:]
s=s.replace('## Unsure\n','## Unsure\n- The leaders of the two fountains: the style guide gives names of ponds none, but without one it is not clear which pond is meant.\n- The sea fades to paper in the south-east and north-west, where the game map has it coloured. That is the fade of compose (S-05).\n')
open(p,'w').write(s)
