import json
p='out/review-delta.json'; d=json.load(open(p))
for f in d['new']:
    if f['ids'][0]=='wall-t5b9c7':
        f['ids']+=['wall-t98b17']
        f['text']+=" Also in: F-9/d4, where wall-t98b17 runs north from the round hut and stops at (812,1185) beside the same kind of spur; the game map bends wall-t2b7f8 out round that one to about (818,1194). At the spur in G-10/c1 the wall already follows the rock, which is how both should look."
json.dump(d,open(p,'w'),indent=1)
