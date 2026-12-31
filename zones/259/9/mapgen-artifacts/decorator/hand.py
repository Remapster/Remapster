import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='wall-necks']
for e in h:
    if e['id']=='waterway-by-game-map':
        e['text']="The 15 basins of the waterway are filled as one body of water, water-channel, up to the outer walls, with the eight openings in the halls of I-6 and F-8. It runs through the strips on both sides of the way at all 15 crossings between two basins, as the remark channels-run-on-beside-the-ways asks. The game map draws walls across these strips and leaves them without green; the ground texture shows the channel going on, and the remark goes before the game map. The data flags hardly any water; the game map fills the basins green. The colour is the one of rivers (S-03), not the greener one of ponds."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
