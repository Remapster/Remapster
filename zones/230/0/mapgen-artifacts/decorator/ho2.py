import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='tanners-gold-strip':
        e['applies_to']={'box':[518,964,601,1047]}
        e['text']=("Remark tanners-gold-strip: the gold strip is drawn as tanners.strip-nw, tanners.strip-mid and tanners.strip-se, laid on the guild's wall as the floorplan has it, which is 2 to 5 px nearer the street than on the game map. "
        "The doorway, from (547,1001) to (563,1017) on that wall, is left open over the whole depth. It takes nearly all of the middle piece's north-west half, so that piece starts at the doorway's south-east side and the north-west piece stands apart. "
        "The strip ends at (591,1045), not at about (603,1054): the walkway itself ends at (597,1051). The pieces are about 11, 14 and 11 px deep, so that 8 to 13 px of walkway stay free in front. People can walk on these planks in the game; the gold is meant.")
json.dump(h,open(p,'w'),indent=2,sort_keys=True,ensure_ascii=False);open(p,'a').write('\n')
