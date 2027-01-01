import json
p='out/review-delta.json';d=json.load(open(p))
d["coverage"].update({
"J-11":"stubs gone, the upper way runs past as plain full lines and is closed at y 1363; rocks clear before the line; pale way beyond kept",
"K-11":"pale end of the unreached low way, open at the data edge, meant"})
d["summary"]="The map has what the ticket asks for: each of the four ways that rubble fills has a full wall line across it, the ways behind stay pale, and the fallen slab in the north way has no line. The stubs at the south crossing are gone, and the low platform in the great hall is plain floor. Nothing is left open."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"At zoom 14 both edges of the upper way run past the low way as plain full lines to y 1363, with no stub at (1264, 1357) or (1296, 1357). The blob at (1139, 1325) is gone too: the line turns there into the one across the way."},
{"id":"F002","status":"fixed","why":"Full lines now lie across all four ways: y 819 in J-6, y 1325 in I-10, x 1293 in J-5 and y 1363 in J-11. Each meets both side walls, the floor and paler lines behind are kept, both chests stay on the open side, and the slab at (815, 832) has no line."},
{"id":"F003","status":"fixed","why":"ledge-1, ledge-2 and ledge-3 are gone and the platform is plain floor; the short stairs still show the step. The cartographer's reading of W-05, any platform up to about 1.5 yalms, fits its picture."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
a=r.index("## Routes")
head="""# Review r1 of map 28/2, Sacrarium (ticket on rubble)

The 27 cells this review needs were looked at. The map has what the ticket asks for. F001, F002 and F003 are fixed, and nothing new was raised.

## The ticket, place by place

- (1280, 700) J-5: full line at the far side of the heap, x 1293.
- (1280, 812) J-6: full line at y 819.
- (1152, 1330) I-10: full line at y 1325.
- (1280, 1345) J-11: full line at y 1363, behind the heap.
- (815, 832) F-6 and F-7, the fallen slab: no line, rightly. The way stays open.
- F001, the two dark stubs in J-11: gone.

"""
r=head+r[a:]
for x,y in [
("looks open under the crossing, but the heap closes it. Raised.","closed at the far side of the heap by a full line on the edge of the upper way. Walked again in r1, clear."),
("looks open at the rocks, but is closed. Raised.\n- North junction to the great hall","closed by a full line before the rocks. Walked again in r1, clear.\n- North junction to the great hall"),
("clear; the platform's front reads as a wall. Raised as low.","clear; the platform is plain floor with its two short stairs. Walked again in r1."),
("South junction I-9 and I-10 to the low way: looks open at the rocks, but is closed. Raised.","South junction I-9 and I-10 to the low way: closed by a full line at the foot of the stairs. Walked again in r1, clear."),
("looks open at the crossing, but the heap closes it. Raised.","runs over the low way and is closed by a full line behind the heap. Walked again in r1, clear."),
]:
    assert r.count(x)==1,x
    r=r.replace(x,y)
i=r.index("- **Line at the north crossing"); j=r.index("- **Ends of the unreached")
r=r[:i]+"""- **Line at the north crossing (J-5).** It lies on the far edge of the upper way, 13 px east of the ticket's point, so that the chest at (1273, 700) stays before it. It closes the low way, not the upper one; a player has to read that from the darker line.
- **Platform in the great hall.** It is of stone, and W-05 begins with a wooden stage. The cartographer and I read the rule as holding for any low platform. Without its line the two short stairs stand on plain floor. An editor may see it otherwise.
"""+r[j:]
open('out/report.md','w').write(r)
