import json
p='out/handoff.json'; h=json.load(open(p))
drop={'decor-kept','f6-new-rocks-decor','f6-tunnel-not-walkable','k6-cave-not-walkable'}
new=[
{"id":"decor-kept","for":["reviewer"],"text":"decor.svg and labels.json are the original's as it is now, unchanged. None of the nine places in the table of differences needs other water, landmarks, decorations or labels: places 1 to 4 are changes of floor and rock, which are the drawing's; places 5 to 9 are gone exits, and labels.json has no exit label. No decor and no label lies behind the closings at D-7, F-6, I-9 and K-6."},
{"id":"f6-shut-decor","for":["reviewer"],"applies_to":{"box":[700,664,790,752]},"text":"Places 3 and 6, remark f6-tunnel-shut: the tunnel is gone from the drawing and the cliff runs on across its mouth. Nothing of mine stood in it, so nothing was taken out. rock.15, the fill of the loose rock wall-62, stays in front of the line, as the remark asks; about 3 px lie between the rock and the line. This replaces f6-new-rocks-decor and f6-tunnel-not-walkable."},
{"id":"k6-shut-decor","for":["reviewer"],"applies_to":{"box":[1364,768,1404,828]},"text":"Places 2 and 9, remark k6-cave-shut: the cave is gone from the drawing and the cliff runs on to the coast line. No decor or label stood there. The sea begins under the land and shows only east of the coast line, so no water shows in the small corner of beach. This replaces k6-cave-not-walkable."}]
h=[new[0]]+[e for e in h if e['id'] not in drop]+new[1:]
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
