import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='machine-discs':
        e['text']="ticket-2026-12-31: each machine is now one paper-filled ring, 12 px in radius round 894,960 and 894,1088, in front of the pointed shell of the floorplan. The old wider base with its open arc is gone, as it ran over the shell. The real plate is about 13.5 px in radius; at 14 px the ring touches the inner line of the shell, so it is a little smaller. Seen in 3D from above, 14/1 and 14/3 have the same machine. Their finished drawings are not in this sandbox: please compare the ring's size and its single line with theirs. The plate is half a yalm over the floor, and people may be able to step on it; the paper fill marks a landmark, not a closed place. The ring high above each and the fins at the sides are left out."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
