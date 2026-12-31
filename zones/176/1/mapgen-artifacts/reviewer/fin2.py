import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All four open findings are fixed: the three dry hollows are brown pits, and the line at the low plank stage and the outlines of the six low mounds are gone. The ledges and red arrows of the two climbing tunnels are as the remarks ask, every way is open, and no new fault turned up."
d['new']=[]; d['remarks']={}
d['changes']=[
{"id":"F007","status":"fixed","why":"each hollow is one closed line filled brown right up to it; the walkway stays floor and its ledges join the pits with no gap; in H-7 the pit begins at the inner rim where the unseen wall runs, and the gravel shelf is plain floor"},
{"id":"F008","status":"fixed","why":"water.central, water.south-west and water.south-east are gone, and no green shows in any of the three hollows"},
{"id":"F009","status":"fixed","why":"ledge-41 and ledge-42 are gone and the stage is plain laid floor. No duplicate of F001: that one asked for this line, this one asks to take it out by the W-05 rule of 2026-12-30, so F001 stays closed"},
{"id":"F010","status":"fixed","why":"all six circles are gone and the floor is plain there. No duplicate of F004: that one asked for the mounds, this one asks to take them out by the W-08 rule of 2026-12-30, so F004 stays closed"}]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
r=open('out/report.md').read()
def sub(a,b):
    global r
    i=r.index(a); j=r.index('\n',i); r=r[:i]+b+r[j:]
sub('# Review r0','# Review r1 of the regeneration run, map 176/1, Sea Serpent Grotto')
sub('All 82 cells',"The 44 cells of this review are looked at; r0 covered all 82. The four findings of r0 (F007 to F010) are fixed, and nothing is open. The four changed remarks are followed: eight ledges in the two climbing tunnels, one red arrow in each, no stair lines left.")
r=r.replace("Open; the stage's line is raised.","Open; the stage is plain floor now.")
sub('- Game map beside',"- Game map beside the map: every way and rock of it is there. Its three green hollows are brown pits here; see below.")
sub('- **Hollows.**',"- **Hollows.** They are pits by the rule on dry hollows of 2026-12-29, though the game map tints them green. No picture shows water, but the data flags some gravel beside the deep parts as water. An editor who knows the place could settle it.")
sub('- **Gravel shelf',"- **Gravel shelf in H-7.** The ground west of the central pit is now floor. This is read from the unseen wall along the pit's inner rim, not tried in the game. The bank down to the shelf has no ledge; nobody could measure its height, so if it is well over 1 yalm it would need one.")
sub('- **Other maps',"- **Other maps of the zone.** The stage, the mounds and dry hollows may still be drawn the old way on 176/3 and 176/4; I see only this map.")
sub('- **Drops listed',"- **Drops listed by the tool.** 29 edges of 1.0 to 1.6 yalm beside walked floor have no line. The five along y 652 are the plank stage and are meant; the others are short and lie on rough rock or gravel. I did not measure each one.")
sub('- **Loose ends',"- **Loose end listed by lint.** ledge-45 ends free, as the remark asks.")
open('out/report.md','w').write(r)
