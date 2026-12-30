import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='new-things-left-out':
        e['applies_to']={"box":[1230,1090,1290,1140]}
        e['text']="Left out on purpose: the watchtower at J-9 (1258, 1118), whose symbol would hide the road to Bastok Markets [S]. On the whole map barricades, lanterns and loose palisade pieces are left out, all too small. The other listed places with only plants or rocks gone stay as in the original."
    if e['id']=='closings-clear':
        e['applies_to']={"box":[532,350,1480,1572]}
        e['text']="Behind the closings at E-7, E-11, H-11, J-3 and the two at K-6 (E-11 of the style guide, #350) the decor and the labels have nothing: no stairs, landmark, road, name or arrow. That holds for the beastmen's huts at (576, 809) and (1335, 409) too. The label Grauberg [S] stands on the plain paper north-east of the palisade at E-7 and names the exit at F-7, not the land left out. No building has a name on this map (N-15); the house at E-9 and the fort at D-10 are shapes only."
    if e['id']=='oldton-arrow-gone':
        e['text']="The brown arrow at K-6, (1392, 714) to (1460, 689), came over with the changes of the original and is taken out: the exit there is gone in this zone (rows 79 and 81 of the brief), the cartographer has closed both caves at their mouths, and E-11 allows no arrow. The original keeps its arrow."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("round r0\n\n","round r1\n\n## Round r1\n\nThe floorplan now ends at the palisade at J-3, and the two caves at K-6 are gone. Nothing of the decor or the labels lay there, so `decor.svg` and `labels.json` are unchanged. I looked at the new preview of the whole map: the banner still stands free, and the closed walls have plain paper behind them. In `handoff.json` I brought three notes up to date with these closings. There was no open finding and no new remark.\n\n## Round r0\n\n",1)
s=s.replace("That exit is gone in this zone and the cave is closed at its end (E-11).","That exit is gone in this zone, and since r1 the cave is too (E-11).")
s=s.replace("\n## The remark","\n### The remark").replace("\n## Also changed","\n### Also changed")
open(p,'w').write(s)
