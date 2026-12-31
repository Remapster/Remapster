import json
R=[{"id":"F002","reply":"fixed","text":"teleport.maw_present_right:95 is out of labels.json, with its leader. The Cavernous Maw has one name, West Sarutabaruta, and nothing lies on Windurst Waters [S] any more.","changed":["teleport.maw_present_right:95"]},
{"id":"F003","reply":"fixed","text":"The label now has its own place in labels.json: directly under the Maw, on the field between the two mountains, box (894, 1220) to (1090, 1248), with a straight leader of 25 px that crosses no wall and no mountain. The east was tried first: beside and under Windurst Waters [S] no box of this size is free of the walls, that name, its arrow and the sea. The cost: the name lies on the road for about 190 px, so svgq labels reports it as touching road. The dot moved 8 px east, to (1032, 1190), to stand clear of hill.p6 and wall-19 (N-11).","changed":["teleport.maw_past_right:115"]},
{"id":"F001","reply":"fixed","text":"The arrow stands at x 1272, in line with the end of the tunnel. The name moved the same 8 px west and stays centred and clear below it.","changed":["exit.zone_line:z2n0"]}]
json.dump(R,open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
h.append({"id":"maw-name-on-road","for":["reviewer"],"text":"West Sarutabaruta, the name at the Cavernous Maw, stands on the field and over a stretch of the road, and svgq labels reports that. It is meant: the east has no free place beside Windurst Waters [S], and here the leader is short and crosses no wall or mountain. Its dot is 8 px east of the place in exits.json, which the brief calls not exact, to stay clear of the mountain.","applies_to":{"box":[890,1184,1094,1252]}})
json.dump(h,open('out/handoff.json','w'),indent=2)
s=open('out/report.md').read()
a=s.index('## Remarks')
s='''# Report, West Sarutabaruta [S], round r0

Three findings were open and are answered. Only labels changed; decor.svg is as it came.

## Findings

- **F002**: the name West Sarutabaruta [S], which came along from the original, is gone with its leader. The Cavernous Maw has one name, West Sarutabaruta.
- **F003**: that name now stands directly under the Maw, between the two mountains, with a leader of 25 px that crosses no wall and no mountain. The dot is 8 px farther east, clear of the mountain.
- **F001**: the arrow to Windurst Waters [S] is at x 1272, in line with its tunnel. The name moved with it.

'''+s[a:]
s=s.replace('the banner was there at 80 % of its size. The full size fits here, so it now has that, in L-9 to O-12','unchanged from the last run: full size, in L-9 to O-12')
s=s.replace('all four arrows stay. Each was measured in the height map of this map, along a line across the ledge, and compared with the drops the simulated walker found:','all four arrows stay. The heights across each ledge were measured again in this round and bear them out. The last column, the drops the simulated walker found, is from the last run:')
s=s.replace("People reach the ground above and below each on foot.","By the last run's check, people reach the ground above and below each on foot.")
s=s.replace('## Unsure\n\n','## Unsure\n\n- The name West Sarutabaruta lies over a stretch of the road, and `svgq labels` reports it. The east had no free place: the walls, Windurst Waters [S], its arrow and the sea leave no room. If the road should stay clear, the name of the exit or the banner would have to move.\n')
open('out/report.md','w').write(s)
