import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='lava-pits':
        e['text']="The game map fills the nine pits with red. Here compose fills them as pits, and I add no lava colour (M-04, W-11). The four large ones now take in the lobe behind the wall, as the game map draws it (F002)."
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md';s=open(p).read()
s=s.replace("decorator, r0\n\nNo remarks and no findings this round.","decorator, r1\n\nNo remarks and no findings for me in r0 or r1. In r1 the cartographer gave the four large pits their lobes behind the wall (F002). Nothing of mine touches them, so water, vines and labels are as in r0.")
open(p,'w').write(s)
