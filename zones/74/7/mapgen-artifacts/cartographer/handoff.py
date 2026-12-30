import json
p='out/handoff.json'
h=json.load(open(p))
e={x['id']:x for x in h}
e['hall-drop']['text']="The line across the hall is a drop of 4.5 to 5 yalms that the game map does not draw. The raised kerb on the edge stops people: nobody gets down to the south part, and nobody gets up (tried in the game client on 2026-12-29, south-part-unreached). People stand at the edge, so ledge-tff724 and ledge-1 are dark walls. No one-way arrow belongs here."
e['machine']['text']="The broken machine, which the game map does not draw: a ring about 6 yalms high round a shaft, reached from the north part of the hall by a ramp that ends over the shaft. People do reach the ramp and the ring, so they are floor with dark lines (south-part-unreached). The outer circle is the drop from the ring to the south part, which nobody reaches. The low plinth round it is a step and has no line. The four posts on the ring and the hanging parts are left out."
s=e['south-part']
s.pop('meant',None)
s['for']=['decorator','reviewer']
s['text']="Nobody reaches the south part of the hall, below the drop. By the remark south-part-unreached it has no floor, and its outlines wall-tc656e, wall-t0442f and wall-1 are pale (data-unreached). The bare paper between them and the ring is meant, although the walkable data has floor there. Put nothing on it that makes it look like a way."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
