import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is right in all its ways, outlines and landmarks. The ruin has its missing pillars, and the exit to the Hall of Transferrence has its name. What is left is that this name stands between two islands and does not show which one it belongs to."
d['remarks']={}
d['changes']=[
{"id":"F005","status":"fixed","why":"The name is there, type door, spelled as in the brief, without an arrow and clear of every line. That it can be read as the name of another place is a new fault, raised on its own."},
{"id":"F006","status":"fixed","why":"The row at x 627 is drawn. The decorator's further pillars are right: the 3D view shows those at y 937 and 947 and the worn one at 665,950 standing on the floor, and the texture shows the one at 646,918."}]
d['new']=[{"role":"decorator","cell":"F-6/c1","box":[588,704,846,742],"ids":["teleport-hall-of-transferrence"],"severity":"medium","category":"readability",
"title":"The name Hall of Transferrence does not show which island it belongs to",
"text":"The name stands in the gap between two islands. Its last letters lie about 4 px above the top of the west island's bay at 767,741, and the platform it names, at 832,704 on the northwest island, has no mark of its own. On the whole map it reads as the name of that bay just as well, and people cannot walk from one island to the other. The place keeps the distance of N-10, and I named it myself in F005, but the check of N-10 fails: it is not clear without guessing what the name belongs to. Right is a short leader from the right end of the name to the platform, its dot in the middle at about 832,704. It crosses only the island's outline, which N-11 allows. The name itself can stay where it is. No arrow."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']))
r=open('out/report.md').read()
r=r[r.index('## Routes'):]
r=r.replace("The platform at 832,704 leads to the Hall of Transferrence and has no name: raised.","The platform at 832,704 leads to the Hall of Transferrence. Its name is there since r1, but can be read as that of the west island's bay: raised.")
r=r.replace("Pillars are missing at x 627: raised.","The pillars missing in r0 are drawn, and the strip between them and wall-8 still reads as floor. Clear.")
r=r.replace(" The first review did not raise it."," The first review did not raise it. If it is only that, the name goes, and the finding on it too.")
r="""# Review r1, Promyvion - Mea (20/0), regeneration ticket #762

The 14 cells of this review were looked at; the other 72 have not changed since r0. F005 and F006 are fixed. There is one new finding for the decorator, medium: the name Hall of Transferrence stands between two islands and does not show which one it belongs to. I had named that place in F005 myself; seen on the wider map it is not clear enough without a leader.

"""+r
r=r.replace("- `labels`: the name is 175 px","- `labels`: Spire of Mea is 175 px")
open('out/report.md','w').write(r)
