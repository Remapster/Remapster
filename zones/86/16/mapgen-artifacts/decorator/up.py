import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='lake-pillar-shown':
        e['text']="The large rock pillar in the south lake is drawn, as an uneven rock, though the game map leaves it out: it can be seen from the shore. The two small ones (about 7 px) are left out, as they would be only a blot."
    if e['id']=='dips-no-water':
        e['text']+=" The same goes for the two short side caves the cartographer now draws there."
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The pillar keeps its place and size and is now an uneven, rounded rock outline of a few points, with the paper colour inside. The two small ones stay out.","changed":["lake-pillar"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
r=r.replace("decorator, round r0\n\nNo remarks and no findings to answer.","decorator, round r1\n\nNo remarks.\n\n- F002, fixed: the pillar in the south lake has an uneven rock outline and the paper colour inside, at the same place and size.\n- The floorplan now has two short side caves at the dips. They need no water and touch nothing of the decor.\n\nThe whole decor:")
r=r.replace("- Whether the pillar should stay, as the game map does not have it.\n","")
open(p,'w').write(r)
