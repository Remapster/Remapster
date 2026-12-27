import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='decor-pits':
        e['text']="The two dry pits at the east end have no fill, edge or red arrow in decor.svg any more (ticket #350, W-12, E-09). compose fills them from the cartographer's closed lines wall-5 and wall-t3089e; the preview shows both filled. They stay pits, not water, as finding F005 asked, though the brief's water table lists them."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open(p,'a').write('\n')
