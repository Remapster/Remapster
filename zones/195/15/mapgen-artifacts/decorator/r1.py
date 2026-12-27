import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='bone-beds-left-out':
        e['text']="The rims of the shallow beds of bones, nine in each large hall and one in the centre chamber, are left out on purpose: the game map draws none, and 37 small squares would crowd the halls and hide which ones are holes. The ten where people fall through to 195/16 are the cartographer's holes (F001) and stay free of decor. The slabs and coffins are left out too, as on the game map."
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
t=t.replace("round r0\n","rounds r0 and r1\n",1)
a=t.index("- The beds of bones"); b=t.index("- The short flights")
t=t[:a]+"- The rims of the beds of bones are left out, as on the game map. Ten of the beds are holes down to 195/16 and are now in the floorplan (F001). Rims on the others would make the holes harder to tell apart.\n"+t[b:]
t+="""
## Round r1

The floorplan gained ten holes in the beds of bones (F001). None touches the stairs, the red arrow or the label, so the decor and the label are unchanged. The holes have no arrow and no label (W-11, W-12). Only the notes on the beds of bones are put right: in r0 they called all of them floor.
"""
open(p,'w').write(t)
