import json,re
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both findings of the last review are put right: the two tunnel mouths on the canal's south bank are closed, and the shelf in the south-west cave has a full ledge with bare paper behind it. The four changes this run is for are still there. Only the blunt ends of the canal's lines are left, a low one for compose."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F011","status":"fixed","why":"ledge-41 and ledge-42 cross the two mouths from side to side and end on the bank's rear wall. The floor stays on both sides, the tunnels keep their other ways in, and the bridge mouths stay open."},
{"id":"F012","status":"fixed","why":"ledge-tba459 runs from wall to wall along the lower step without a gap, and the shelf behind it is bare paper."},
{"id":"F005","status":"open","why":"Unchanged: the four lines at x 640 still end blunt, and nothing changed at x 1536. It is for compose, so for the editors."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert r.count(a)==1,a
    r=r.replace(a,b)
sub("# Review r0 for","# Review r1 for")
i=r.index("Two new findings for the cartographer."); j=r.index("I-11 and J-11")
r=r[:i]+"""The two findings of review r0 are fixed, and there are no new ones:

- F011: the tunnel mouths at (1184, 1076) and (928, 1076) on the canal's south bank are closed by ledge-42 and ledge-41.
- F012: the shelf in the south-west cave (G-10) has a full ledge, with bare paper behind it.

F005, the blunt ends of the canal's lines, stays open: low, for compose.

"""+r[j:]
sub("The mouth at (928, 1080) looks like a way from the bank and is none: raised. In the cave the gap in the shelf's ledge looks like a way up: raised.","The mouth at (928, 1076) reads as closed (F011), and so does the shelf in the cave (F012).")
sub("The mouth at (1184, 1080) looks like a second way and is none: raised.","The mouth at (1184, 1076) reads as closed (F011).")
sub("Earlier reviews let the gap pass.\n\n- **The canal","It is drawn as closed now.\n- **The two mouths on the south bank.** The game map draws both open, and no remark names them. They are closed by the heights, the 3D view and the unseen walls.\n- **The canal")
sub("those round (849, 1237) and (854, 1246) are the shelf in G-10, raised.","the one at (849, 1237) is the higher step on the closed shelf in G-10, left out on purpose.")
open('out/report.md','w').write(r)
