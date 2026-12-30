import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All open findings are settled and nothing new is raised. Thirteen red arrows now show where people can drop down the long ledges round the gorges, and the ways through at D-6, J-6 and H-9 lie on the slopes. The three map numbers of Ordelle's Caves still stand clear, each right under its own name."
d['new']=[]; d['remarks']={}
d['changes']=[
{"id":"F001","status":"fixed","why":"Both ends named here no longer lie open: ledge-t3a3d2 runs to the outer wall at C-6 and ledge-t322de to the wall at (715,1257), as the remarks ledge-c6-to-wall and ledge-e10-close ask. Both keep their width where they meet the wall."},
{"id":"F006","status":"fixed","why":"All thirteen arrows looked at: each crosses its ledge with the tail on the high side and the head on the low side, clear of trees, water, names and dashed ways. The three spots that moved, D-5, F-6 and L-10, are on the same ledges and read well."},
{"id":"F007","status":"fixed","why":"D-6: the ledge runs to (495,771) and about 7 px stay open on the slope. H-9: I accept the end at (1042,1213) in place of (1046,1218), as the main face turns west there; my own measure has 58 degrees at x 1040 to 1043 and 44 or less west of it. About 8 px stay open at the cave mouth."},
{"id":"F008","status":"fixed","why":"The gap is about 10 px wide and reads as a way through. The upper end stays blunt beside the tunnel's dashed side, which I accept."},
{"id":"F009","status":"fixed","why":"tree-31, tree-46 and tree-51 are clear of the lines, and tree-54, moved with them, is clear of the road."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
print(len(r), r[:80])
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert a in r,a; r=r.replace(a,b)
sub("# Review r0 of","# Review r1 of")
sub("All 76 cells looked at. One medium finding (red arrows on the one-way ledges) and three low ones. All nine changed remarks are on the map.","All 70 cells of this review looked at. F001, F006, F007, F008 and F009 are fixed, and there is no new finding. All nine changed remarks are on the map (checked in r0; none of them was lost since).")
sub("the way is real; its west ledge stops short, raised low.","the way is real, about 7 px wide; its west ledge now runs up to the slope (F007).")
sub("by the gap at J-6: hard to see, raised low.","by the gap at J-6: now about 10 px wide, clear (F008).")
sub("nothing shows that people can drop down there, raised medium.","thirteen red arrows show where people can drop down (F006); clear.")
sub("I raised them because E-09 and the reviewer's guide do. If the editors do not want them on ledges people can walk round, the finding falls.","They are there because E-09 and the reviewer's guide ask for them. If the editors do not want them on ledges people can walk round, they can go again.")
open('out/report.md','w').write(r)
