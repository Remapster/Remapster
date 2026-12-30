import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean and readable, and both findings for the cartographer are fixed: the three raised shelves in the great chamber are closed off by ledges, and the hollow in the southwest is a pit. One low finding stays open for compose, the blunt ends of the canal's four bank lines."
d['new']=[]
d['coverage'].update({"H-10":"unchanged to the eye: west way of the small loop closed at y 1332 and y 1340, the rest open","H-11":"the hollow is a closed brown pit filled up to its line, the pond is gone; the walls join it, the tunnel is open up to it","I-11":"unchanged: way back of the loop and dead end whole"})
d['changes']=[
{"id":"F001","status":"open","why":"Nothing changed here since the last review: at y 512 and y 1152 the four lighter bank lines still stop at full width with a round cap while the water fades. The outer walls taper."},
{"id":"F003","status":"fixed","why":"Looked at zoom 7 with the heights: ledge-7, ledge-8 and ledge-9 follow the sharp edges in the height map, both ends of each meet the outer wall, and the ground behind them is bare paper. The ways out of the chamber are open."},
{"id":"F004","status":"fixed","why":"The hollow is one closed outline with the brown fill of a pit right up to its line, and the pond with its edge is gone. The data's list of water has only the canal, so W-12 applies. Nobody could check water.webp, as the decorator has none either; if an editor knows of water there, it goes back to a pond."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## Routes')
r="""# Review r1, Zeruhn Mines (172/0), regeneration ticket #230

The 12 cells of this review looked at; the other ten did not change since r0. F003 (shelves in the great chamber) and F004 (hollow in H-11) are fixed. No new finding. F001 (`low`, `compose`) stays open: the four bank lines of the canal end blunt. Nothing goes back to a role. The remark canal-bank-ledges was found followed in r0, and its ledges have not changed.

"""+r[i:]
for a,b in [("In the chamber the shelves look like floor: raised.","In the chamber the three shelves are now closed off and read as rock (walked again in r1)."),
("Great chamber to the southwest pool:","Great chamber to the southwest pit:"),
("The pool: raised.","The way ends at the pit, which reads as a drop (walked again in r1)."),
("- **The shelves**: the last two reviews let them pass as low steps. I measured them this time. That","- **The shelves**: that"),
("- **The pool**: `water.webp` is not in the reviewer's folder, so I could not check the water there myself. The 3D view shows no water surface in the canal either.","- **The pit in H-11**: the game map tints it green, and nobody could check `water.webp`: neither the reviewer nor the decorator had it. It is a pit because the data lists only the canal as water. The 3D view is no proof, as it shows no water surface in the canal either. An editor who knows the place can settle it.")]:
    assert a in r,a
    r=r.replace(a,b)
open('out/report.md','w').write(r)
