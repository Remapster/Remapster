import json
r=json.load(open('out/replies.json'))
for x in r:
    if x['id']=='F005': x['text']=x['text'].replace('(576, 1167)','(564, 1167)').replace('(577, 1197)','(562, 1195)'); x['changed']=['floor-65','floor-69','wall-97','wall-99']
json.dump(r,open('out/replies.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace("# Mount Zhayolm, 61/0, round r0\n\nThere were no remarks and no findings. This is the first drawing.","""# Mount Zhayolm, 61/0, round r1

There were no remarks. All six findings of this round are fixed:

- F002: the terrace in Vozold's south-west canyon has its ledge.
- F005: the way past z1pe bends south inside the coast; nothing lies on the sea.
- F006, F008: the ledges in the south and south-east canyons follow their whole rock faces. The ledge in the north-east canyon had the same fault and is mended too.
- F009: the ledge on flat ground is gone.
- F011: the south islet's open ground has the paler lines for land nobody reaches.

Every canyon's texture was looked over again for rock faces of this kind. No more were found.""")
s=s.replace("- The ways past z1p4, z1p8 and z1pc bend","- The ways past z1p4, z1p8, z1pc and z1pe bend")
i=s.index("- Many short, steep banks"); j=s.index("\n",i); s=s[:i]+"- Gentler banks inside the canyons have no line. Four rock faces have one: in the south, south-east and north-east canyons, and on Vozold."+s[j:]
i=s.index("- The canyon banks without a line"); j=s.index("\n",i)
s=s[:i]+"- The south islet: _1p7 there and _1p6 at the south tip of the main island are the same small stone object, facing each other across the water. If they are a way over, its lines go back to full strength.\n- The canyon banks without a line: `svgq.py finish` still lists several hundred drops beside walked floor. The faces the texture shows are drawn; the rest was not measured one by one."+s[j:]
s=s.replace("Normal lines, as players do get there.","Normal lines on Vozold and the west islet, as players do get there.")
open('out/report.md','w').write(s)
