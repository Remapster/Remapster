import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Both findings for the cartographer are fixed: the two openings at E-10 are brown pits with paler side caves, and the bank at J-11 has its ledge. Nothing else in the drawing changed and I found no new fault. Only the specks in the floor's tone are left, which are for compose."
d['remarks']={};d['new']=[]
d['changes']=[
{"id":"F005","status":"fixed","why":"ledge-tef67f and ledge-t071fd have data-pit and the brown fill up to their lines; wall-ta8abe and wall-t5b794 are paler. The chamber walls, the bridge and its dashes are as they were."},
{"id":"F006","status":"fixed","why":"ledge-916 follows the edge of the bank, meets the east wall and has its shadow on the low side. Its west end is open on purpose, where the step falls under a yalm; lint lists it as a loose end for that reason only."},
{"id":"F007","status":"open","why":"The specks at H-3 are still there. D-12 and H-13 did not change since the last review. It is for compose, so it goes to the editors and does not hold up the map."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
i=s.index('## What I am unsure of')
s="""# Review of 205/16, Ifrit's Cauldron, r1 of the regeneration

The 12 cells of this review looked at. F005 (the pits at E-10) and F006 (the ledge at J-11) are fixed. F007 (specks in the floor's tone at H-3, D-12, H-13) stays open for compose. No new finding. The first review, r0, looked at all 48 cells.

"""+s[i:]
r("- **The holes at E-10, for the editors.**","- **The pits at E-10, for the editors.**")
r("If people can drop in, the holes were right.","If people can drop in, they are holes again and their side caves get full lines.")
r("Raised: the two holes beside the bridge, and specks at D-12.","The two pits beside the bridge now read as no way (F005, fixed). Raised: specks at D-12.")
r("Raised: the bank at J-11.","The bank at J-11 has its ledge, and the way passes it on the west (F006, fixed).")
s=s.rstrip()+"\n- The loose end of ledge-916 at (1274,1408) is meant: the step falls under a yalm there.\n"
open(p,'w').write(s)
