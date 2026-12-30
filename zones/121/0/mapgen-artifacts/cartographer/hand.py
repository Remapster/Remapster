import json
P='out/handoff.json'; h=json.load(open(P)); DR=["decorator","reviewer"]
new=[]
for e in h:
    if e['id']=='crystal-pits':
        e['text']="crystal-pits-filled: the four round pits at (656, 1040), (912, 1040), (912, 1264) and (1200, 1232) are now closed lines with data-pit, wall-4 to wall-7, and compose fills them brown. The walls beside them end on these lines. The lines pit-1 to pit-4 in the decorations are no longer needed: please take them out, or each pit gets a second outline. Keep the brown and the way past each pit clear of anything placed there."
    elif e['id']=='pit-1':
        e['text']="The eastern part of this pit, under the fallen trunk, is floor on purpose, as the way runs over the trunk there. So the brown shape wall-4 is smaller than the pit in the pictures."
    elif e['id']=='open-stubs':
        e={"for":DR,"id":"covered-dead-ends","text":"close-dead-ends: three narrow ways end in a short tunnel under the bank, closed at its far end: floor-7 with wall-8 (mouth at y 921, H-7), floor-8 with wall-9 (mouth at y 1048, J-8) and floor-9 with wall-10 (mouth at y 1256, F-10). The dashed line runs across the far end on purpose, as nothing lies beyond. No exit, label or arrow belongs there, and nothing should cover the dashes."}
    elif e['id']=='trunk-rings':
        e['text']="The closed rings at (1010, 1043), (850, 1325) and (882, 1363) are thick tree trunks standing in the floor, no pits, so they have no fill. A trunk belongs on each; your feedback says which stencil."
    new.append(e)
json.dump(new,open(P,'w'),indent=2,ensure_ascii=False)
