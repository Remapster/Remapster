import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='ponds':
        e['applies_to']={"box":[640,960,1210,1370]}
        e['text']="hollows-with-water: the four hollows inside wall-4, wall-5, wall-6 and wall-7 are filled as ponds, pond-1 to pond-4. F016: the three small pools are filled from shore to shore and wall to wall, pool-1 at (712, 975), pool-2 at (882, 1167) and pool-3 at (1007, 1357). All have the class rm-f-pond and no second outline: the cartographer's lines are the edges. tree-15 covers a good part of pool-3, as small-pools allows."
    if e['id']=='small-crystals':
        e['applies_to']={"box":[1210,950,1270,1210]}
        e['text']="crystal-11 and crystal-12 are about 11 and 12 px high, below the 14 to 18 px of crystals-in-the-ways, because each may take only a third of the narrow way there. crystal-1 is 16 px high now, as the way there is broad without ledge-1; it stands about 8 px east of its given place, clear of the wall."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
s=open('out/report.md').read()
a,b=s.split('- The three small pools at',1)
s=a+b.split('\n',1)[1]
s=s.replace("- crystal-1 hardly shows at normal size.\n","")
s=s.replace("crystal-1, crystal-11 and crystal-12 are about 7, 11 and 12 px high","crystal-11 and crystal-12 are about 11 and 12 px high")
s+="""
# Round r1

- F016, the cartographer's small-pools: the three small pools at F-8, G-9 and H-11 are filled with the pond colour (pool-1 to pool-3), from shore to shore and wall to wall.
- F017, north-arm-shelves: ledge-1 is gone, so the way beside crystal-1 is broad. The crystal is now 16 px high in place of 7, and stands about 8 px east of its given place, clear of the wall.
- Nothing else changed. The label and leader checks are clear.

Unsure:

- tree-15 covers a good part of the pool at H-11. The cartographer's handoff allows it, and the water shows between the boughs.
"""
open('out/report.md','w').write(s)
