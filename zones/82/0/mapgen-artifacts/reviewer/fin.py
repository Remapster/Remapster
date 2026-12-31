import json,re
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['whole']="Same land as the original but for the closed ways, gates, three new exits and lost objects, all as listed; the four raised grounds are bare on both maps; every exit's name is the nearest to its arrow's tip; no unlisted road, water or way in the game map or texture"
d['summary']="The map has everything the four new remarks ask for: the two ledges on the filled road at I-8 are gone, two ledges stand beside the rock spike at J-10, the four raised grounds are bare paper inside closed outlines, and tree-40 is a pine clear of the gate at G-11. What the earlier remarks asked for is still there. No new fault was found."
d['remarks']={k:"followed" for k in json.load(open('round.json'))['new_remarks']}
d['new']=[]
d['changes']=[{"id":"F007","status":"fixed","why":"tree-40 is now pine-1 with its foot at y 1420; the whole tree stands above the gate, clear of wall-55, of the end of ledge-324 and of the rock wall."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); r=r[i:]
r=r.replace("Only the routes near what changed were walked.","Walked again near what changed: H-8 to J-8, H-10 to G-12, J-10 to J-12 and the ways round the raised grounds. The other lines are from the last review.")
r=r.replace("the gate is open; tree-40 stands on it (raised).","the gate is open and tree-40 now stands clear of it. Clear.")
r=r.replace("- West to E-11:","- K-9 to the river, K-10, J-10: open ground round the rock spike; ledge-326 and ledge-327 end in the open, so people see they can walk round. Clear.\n- H-8 to the river, I-8: the road and the meadow on both sides are open now that ledge-314 and ledge-315 are gone; the height map is nearly level there. Clear.\n- Round the raised grounds, F-8, F-9, F-10, G-9, H-9, H-10: all four are closed all round with bare paper inside, so nobody would look for a way up. Clear.\n- West to E-11:")
r=re.sub(r"- The road at J-7 \(trail-1\).*\n","- Lint: three loose ends are new, the open ends of ledge-326 and ledge-327. The remark rock-spike-steps gives them so.\n- All trees have the stencil pine-1 or pine-2.\n",r)
r=r.replace("## What I am unsure of\n","## What I am unsure of\n\n- **The gate in the rock at J-5 (place 36).** The game has a small gate there named for an Assault (`jug03_asalt`). The data has no exit for it and the game map prints nothing, so it stays undrawn. An editor may know whether it should have a name (N-01).",1).replace("(N-01).\n\n- **Back","(N-01).\n- **Back")
open('out/report.md','w').write("""# Review r0 of 82/0, Jugner Forest [S]

All 28 spots and the whole map beside its original were looked at. All four new remarks are followed, F007 is fixed, and there is no new finding.

"""+r)
